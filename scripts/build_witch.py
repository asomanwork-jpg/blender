"""Build the Witch Enemy character: low-poly mesh, materials, rig, staff binding.

Run:  blender -b --factory-startup -P scripts/build_witch.py -- [--out work/witch.blend]
Coordinates: Z up, character faces -Y, character right = -X, 1 unit = 1 Roblox stud.
Reference-derived landmarks (studs): ground 0, boot top .48, robe hem .8-1.6,
waist 3.0-3.4, shoulder 4.0, chin 4.28, brim 5.10, hat tip 6.2.
"""
import math
import os
import sys

import bpy
from mathutils import Euler, Vector

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from wcommon import (PALETTE, assign_fn, assign_rigid, bevel_box, bupyramid, clear_scene,
                     join, loft, make_material, path_loft, ring_superellipse, smoothstep,
                     taper_prism, tri_count)

D = math.radians

# ------------------------------------------------------------------ proportions
HIP_Z = 2.28
KNEE_Z = 1.32
ANKLE_Z = 0.50
WAIST_Z = 3.05
CHEST_Z = 3.72
NECK_Z = 4.30
HEAD_BOT = 4.24
HEAD_TOP = 5.14
BRIM_Z = 5.10

R_SH = Vector((-0.70, 0.00, 3.78))
R_EL = Vector((-1.02, -0.12, 3.26))
R_WR = Vector((-1.36, -0.24, 2.80))
L_SH = Vector((0.70, 0.00, 3.78))
L_EL = Vector((0.94, 0.00, 3.22))
L_WR = Vector((1.06, 0.00, 2.72))

STAFF_X = -1.44
STAFF_Y = -0.27
STAFF_GRIP_Z = 2.66


def jitter(i, k=0):
    x = math.sin((i + 1) * 12.9898 + k * 78.233) * 43758.5453
    return (x - math.floor(x)) * 2.0 - 1.0


def build_materials():
    m = {}
    m["black"] = make_material("M_Black", PALETTE["black"], rough=0.80)
    m["charcoal"] = make_material("M_Charcoal", PALETTE["charcoal"], rough=0.88)
    m["dark_purple"] = make_material("M_DarkPurple", PALETTE["dark_purple"], rough=0.60)
    m["magic_purple"] = make_material("M_MagicPurple", PALETTE["magic_purple"], rough=0.42,
                                      emit=PALETTE["magic_purple"], emit_strength=0.7)
    m["light_purple"] = make_material("M_LightPurple", PALETTE["light_purple"], rough=0.35,
                                      emit=PALETTE["light_purple"], emit_strength=0.55)
    m["eye"] = make_material("M_EyeGlow", PALETTE["magic_purple"], rough=0.3,
                             emit=PALETTE["magic_purple"], emit_strength=4.0)
    m["shadow"] = make_material("M_Shadow", PALETTE["shadow"], rough=0.95)
    return m


# ------------------------------------------------------------------ legs

def leg_weight(co, side):
    """Smooth knee / ankle / hip blends so the leg deforms without hard creases."""
    z = co.z
    below_knee = smoothstep(KNEE_Z + 0.16, KNEE_Z - 0.16, z)
    below_ankle = smoothstep(ANKLE_Z + 0.10, ANKLE_Z - 0.05, z)
    into_hip = smoothstep(HIP_Z - 0.16, HIP_Z + 0.02, z)
    up = (1.0 - below_knee) * (1.0 - into_hip * 0.85)
    lo = below_knee * (1.0 - below_ankle)
    ft = below_knee * below_ankle
    out = {}
    if up > 1e-3:
        out["UpperLeg." + side] = up
    if lo > 1e-3:
        out["LowerLeg." + side] = lo
    if ft > 1e-3:
        out["Foot." + side] = ft
    if into_hip > 1e-3:
        out["Hips"] = into_hip * 0.85
    return out


def build_legs(mat):
    parts = []
    for side, sx in (("R", -1.0), ("L", 1.0)):
        hip = Vector((sx * 0.33, 0.0, HIP_Z))
        knee = Vector((sx * 0.35, -0.01, KNEE_Z))
        ankle = Vector((sx * 0.37, -0.02, ANKLE_Z))
        upper = path_loft("UpperLeg." + side,
                          [(hip, 0.43, 0.45), (hip.lerp(knee, 0.45), 0.39, 0.41),
                           (hip.lerp(knee, 0.82), 0.34, 0.36), (knee, 0.33, 0.35)],
                          mat["black"], n=8, p=0.55)
        assign_fn(upper, lambda co, sd=side: leg_weight(co, sd))
        lower = path_loft("LowerLeg." + side,
                          [(knee, 0.33, 0.35), (knee.lerp(ankle, 0.34), 0.35, 0.37),
                           (knee.lerp(ankle, 0.78), 0.28, 0.30), (ankle, 0.25, 0.27)],
                          mat["black"], n=8, p=0.55)
        assign_fn(lower, lambda co, sd=side: leg_weight(co, sd))
        boots = [
            bevel_box("BootSole." + side, (sx * 0.37, -0.14, 0.07), (0.60, 0.94, 0.14),
                      mat["charcoal"], bevel=0.03),
            bevel_box("BootBody." + side, (sx * 0.37, -0.09, 0.27), (0.56, 0.80, 0.30),
                      mat["black"], bevel=0.05),
            bevel_box("BootCuff." + side, (sx * 0.37, -0.02, 0.42), (0.50, 0.62, 0.14),
                      mat["black"], bevel=0.04),
            bevel_box("BootHeel." + side, (sx * 0.37, 0.26, 0.10), (0.50, 0.26, 0.20),
                      mat["black"], bevel=0.03),
        ]
        for bp in boots:
            assign_fn(bp, lambda co, sd=side: leg_weight(co, sd))
        parts += [upper, lower] + boots
    return parts

# ------------------------------------------------------------------ robe

def robe_weight(co):
    z = co.z
    if z >= 3.60:
        return {"Chest": 1.0}
    if z >= 3.05:
        t = smoothstep(3.05, 3.60, z)
        return {"Chest": t, "Spine": 1.0 - t}
    if z >= 2.60:
        t = smoothstep(2.60, 3.05, z)
        return {"Spine": t, "Hips": 1.0 - t}
    s = smoothstep(2.60, 1.75, z)
    w = skirt_weight(co)
    out = {"Hips": 1.0 - s}
    for k, v in w.items():
        out[k] = out.get(k, 0.0) + s * v
    return out


SKIRT_DIRS = {"Robe.F": Vector((0, -1)), "Robe.B": Vector((0, 1)),
              "Robe.L": Vector((1, 0)), "Robe.R": Vector((-1, 0))}


def skirt_weight(co):
    d = Vector((co.x, co.y))
    if d.length < 1e-5:
        return {"Robe.F": 0.25, "Robe.B": 0.25, "Robe.L": 0.25, "Robe.R": 0.25}
    d.normalize()
    raw, total = {}, 0.0
    for name, dirv in SKIRT_DIRS.items():
        w = max(0.0, d.dot(dirv)) ** 1.6
        raw[name] = w
        total += w
    if total <= 1e-6:
        return {"Robe.F": 0.25, "Robe.B": 0.25, "Robe.L": 0.25, "Robe.R": 0.25}
    return {k: v / total for k, v in raw.items() if v > 0}


def build_robe(mat):
    n = 16
    ring_specs = [
        (3.98, 1.40, 0.76),
        (3.66, 1.46, 0.80),
        (3.34, 1.30, 0.72),
        (3.06, 1.24, 0.68),
        (2.72, 1.34, 0.76),
        (2.22, 1.70, 1.04),
        (1.70, 2.00, 1.24),
    ]
    rings = [ring_superellipse(z, w, d, n=n, p=0.68) for z, w, d in ring_specs]
    hem = rings[-1]
    for i, v in enumerate(hem):
        depth = 0.70 if i % 2 == 0 else 1.52
        depth += 0.06 * jitter(i, 3)
        v.z = depth
    front_i = min(range(n), key=lambda i: abs(math.atan2(hem[i].y, hem[i].x) + math.pi / 2))
    hem[front_i].z = 1.34
    robe = loft("Robe", rings, mat["black"])
    assign_fn(robe, robe_weight)

    # charcoal mantle over shoulders, jagged V hem, sits above the belt
    m_specs = [(4.00, 1.44, 0.78), (3.76, 1.54, 0.84), (3.50, 1.50, 0.82)]
    m_rings = [ring_superellipse(z, w, d, n=n, p=0.68) for z, w, d in m_specs]
    bottom = [Vector(v) for v in m_rings[-1]]
    for i, v in enumerate(bottom):
        d = Vector((v.x, v.y))
        d.normalize()
        front = max(0.0, d.dot(Vector((0, -1))))
        base = 3.50 - 0.40 * front ** 2.0
        v.z = base + (0.045 if i % 2 else -0.045)
    m_rings.append(bottom)
    mantle = loft("Mantle", m_rings, mat["charcoal"], cap_end=False)
    assign_fn(mantle, robe_weight)

    # belt band, slightly proud of the waist
    belt_rings = [ring_superellipse(z, w, d, n=n, p=0.68)
                  for z, w, d in [(3.40, 1.30, 0.72), (3.36, 1.38, 0.78),
                                  (3.02, 1.38, 0.78), (2.98, 1.30, 0.72)]]
    belt = loft("Belt", belt_rings, mat["black"], cap_start=False, cap_end=False)
    assign_fn(belt, robe_weight)

    panel_pts = [(Vector((0.0, -0.39, 3.04)), 0.30, 0.07),
                 (Vector((0.0, -0.46, 2.62)), 0.34, 0.08),
                 (Vector((0.0, -0.55, 2.10)), 0.38, 0.08),
                 (Vector((0.0, -0.63, 1.62)), 0.36, 0.07)]
    panel = path_loft("RobePanel", panel_pts, mat["charcoal"], n=6, p=0.6)
    assign_fn(panel, robe_weight)
    tip = taper_prism("RobePanelTip", Vector((0.0, -0.63, 1.63)), 0.34, 0.07,
                      Vector((0.0, -0.65, 1.24)), mat["charcoal"], n=4)
    assign_fn(tip, robe_weight)

    by = -0.40
    parts = []
    for cx, cz, w, h in [(0.0, 0.15, 0.34, 0.06), (0.0, -0.15, 0.34, 0.06),
                         (0.14, 0.0, 0.06, 0.24), (-0.14, 0.0, 0.06, 0.24)]:
        bar = bevel_box("BuckleBar", (cx, by, 3.19 + cz), (w, 0.10, h),
                        mat["dark_purple"], bevel=0.012)
        assign_fn(bar, robe_weight)
        parts.append(bar)
    inner = bevel_box("BuckleCentre", (0.0, by + 0.03, 3.19), (0.22, 0.07, 0.18),
                      mat["black"], bevel=0.012)
    assign_fn(inner, robe_weight)
    return [robe, mantle, belt, inner, panel, tip] + parts


def build_collar_neck(mat):
    c_rings = [ring_superellipse(3.84, 0.62, 0.62, n=12, p=0.72),
               ring_superellipse(4.06, 0.76, 0.76, n=12, p=0.72)]
    top = ring_superellipse(4.44, 0.84, 0.84, n=12, p=0.72)
    for i, v in enumerate(top):
        v.z = 4.44 if i % 2 == 0 else 4.26
    c_rings.append(top)
    collar = loft("Collar", c_rings, mat["black"], cap_start=False, cap_end=False)

    def collar_w(co):
        t = smoothstep(3.84, 4.30, co.z)
        return {"Neck": t, "Chest": 1.0 - t}
    assign_fn(collar, collar_w)

    neck = loft("Neck", [ring_superellipse(3.78, 0.44, 0.44, n=8, p=0.8),
                         ring_superellipse(4.30, 0.42, 0.42, n=8, p=0.8)],
                mat["black"], cap_start=False, cap_end=False)
    assign_fn(neck, collar_w)
    return [collar, neck]


# ------------------------------------------------------------------ head + hair

def build_head(mat):
    parts = []
    head = bevel_box("Head", (0.0, 0.0, (HEAD_BOT + HEAD_TOP) / 2),
                     (0.98, 0.92, HEAD_TOP - HEAD_BOT), mat["black"], bevel=0.115)
    assign_rigid(head, "Head")
    parts.append(head)

    face = bevel_box("FacePlate", (0.0, -0.436, 4.74), (0.74, 0.10, 0.60),
                     mat["shadow"], bevel=0.02)
    assign_rigid(face, "Head")
    parts.append(face)

    mask = bevel_box("FaceMask", (0.0, -0.42, 4.42), (0.82, 0.13, 0.36),
                     mat["black"], bevel=0.03)
    assign_rigid(mask, "Head")
    parts.append(mask)

    for sx in (-1, 1):
        eye = bevel_box("Eye" + ("R" if sx < 0 else "L"), (sx * 0.20, -0.487, 4.83),
                        (0.185, 0.05, 0.135), mat["eye"], bevel=0.012)
        assign_rigid(eye, "Head")
        parts.append(eye)
    return parts


def build_hair(mat):
    n = 14
    specs = [(5.10, 0.98, 0.96), (4.86, 1.16, 1.10), (4.40, 1.12, 1.06)]
    rings = []
    for idx, (z, w, d) in enumerate(specs):
        ring = ring_superellipse(z, w, d, n=n, p=0.74, phase=math.pi / n)
        for i, v in enumerate(ring):
            ang = math.atan2(v.y, v.x)
            front = max(0.0, math.cos(ang + math.pi / 2))
            pull = 1.0 - 0.24 * front ** 2
            v.x *= pull
            v.y *= pull
            if idx == 2:
                base = 4.50 + 0.44 * front ** 1.6
                v.z = base + (0.10 if i % 2 else -0.09)
        rings.append(ring)
    shell = loft("HairShell", rings, mat["black"], cap_start=False, cap_end=False)
    assign_rigid(shell, "Head")
    parts = [shell]

    for k, ang_deg in enumerate([-176, -152, -128, -110, -92, -74, -56, -34, -10, 16,
                                 50, 86, 122, 158]):
        ang = D(ang_deg)
        d = Vector((math.cos(ang), math.sin(ang)))
        front = max(0.0, d.dot(Vector((0, -1))))
        base_r = 0.50
        tip_r = 0.64 + 0.06 * front
        z_tip = 4.86 - 0.72 * (1 - front ** 1.2)
        base = Vector((d.x * base_r, d.y * base_r, 5.02))
        tip = Vector((d.x * tip_r, d.y * tip_r, z_tip))
        spike = taper_prism("Hair%02d" % k, base, 0.34, 0.30, tip, mat["black"], n=4)
        assign_rigid(spike, "Head")
        parts.append(spike)

    # fringe locks hanging over the forehead, framing the glowing eyes
    for k, x in enumerate([-0.40, -0.20, 0.0, 0.20, 0.40]):
        base = Vector((x, -0.30, 5.02))
        tip = Vector((x * 1.14, -0.56, 4.86 - 0.05 * (1 - abs(x) / 0.4)))
        lock = taper_prism("Fringe%d" % k, base, 0.26, 0.34, tip, mat["black"], n=4)
        assign_rigid(lock, "Head")
        parts.append(lock)
    return parts


# ------------------------------------------------------------------ hat

def build_hat(mat):
    parts = []
    n = 16
    phase = math.pi / n
    inner = ring_superellipse(BRIM_Z, 1.20, 1.18, n=n, p=1.0, phase=phase)
    mid = ring_superellipse(BRIM_Z - 0.02, 2.26, 2.20, n=n, p=1.0, phase=phase)
    outer = ring_superellipse(BRIM_Z - 0.11, 3.02, 2.94, n=n, p=1.0, phase=phase)
    for i, v in enumerate(outer):
        s = 1.0 + 0.022 * jitter(i, 1)
        v.x *= s
        v.y *= s
        v.z += 0.035 * jitter(i, 2)
    top_rings = [inner, mid, outer]
    thickness = 0.10
    bottom_rings = [[Vector((v.x, v.y, v.z - thickness)) for v in r] for r in reversed(top_rings)]
    brim = loft("HatBrim", top_rings + bottom_rings, mat["black"], cap_start=False, cap_end=False)
    assign_rigid(brim, "Hat")
    parts.append(brim)

    crown_specs = [
        ((0.00, 0.00, 5.02), 0.98, 0.95),
        ((0.00, 0.01, 5.34), 0.84, 0.82),
        ((0.01, 0.02, 5.66), 0.69, 0.68),
        ((0.02, 0.03, 5.94), 0.53, 0.52),
        ((0.05, 0.05, 6.16), 0.38, 0.37),
        ((0.17, 0.13, 6.34), 0.26, 0.25),
        ((0.39, 0.27, 6.38), 0.17, 0.16),
        ((0.61, 0.41, 6.28), 0.08, 0.08),
        ((0.77, 0.51, 6.14), 0.02, 0.02),
    ]
    crown = path_loft("HatCrown", [(Vector(c), w, d) for c, w, d in crown_specs],
                      mat["black"], n=12, p=0.78)
    assign_rigid(crown, "Hat")
    parts.append(crown)

    band = loft("HatBand",
                [ring_superellipse(z, w, d, n=12, p=0.78)
                 for z, w, d in [(5.10, 1.00, 0.97), (5.12, 1.02, 0.99),
                                 (5.40, 0.86, 0.84), (5.42, 0.82, 0.80)]],
                mat["charcoal"], cap_start=False, cap_end=False)
    assign_rigid(band, "Hat")
    parts.append(band)

    by = -0.80
    for cx, cz, w, h in [(0.0, 0.14, 0.31, 0.055), (0.0, -0.14, 0.31, 0.055),
                         (0.128, 0.0, 0.055, 0.225), (-0.128, 0.0, 0.055, 0.225)]:
        bar = bevel_box("HatBuckleBar", (cx, by, 5.26 + cz), (w, 0.09, h),
                        mat["dark_purple"], bevel=0.012)
        assign_rigid(bar, "Hat")
        parts.append(bar)
    return parts


# ------------------------------------------------------------------ arms

def arm_weight(co, sh, el, wr, up_bone, lo_bone):
    """Smooth elbow blend plus a soft shoulder blend into the chest."""
    axis = (wr - el).normalized()
    s = (co - el).dot(axis)
    t = smoothstep(-0.20, 0.20, s)
    shoulder = 0.30 * smoothstep(sh.z - 0.16, sh.z + 0.14, co.z)
    out = {}
    if t > 1e-3:
        out[lo_bone] = t * (1.0 - shoulder)
    if 1.0 - t > 1e-3:
        out[up_bone] = (1.0 - t) * (1.0 - shoulder)
    if shoulder > 1e-3:
        out["Chest"] = shoulder
    return out


def build_pauldron(mat, side, sx):
    """Faceted armour plate domed over the shoulder, tapering outward."""
    specs = [(0.40, 3.94, 0.33, 0.15), (0.56, 3.95, 0.40, 0.18), (0.72, 3.90, 0.41, 0.18),
             (0.86, 3.79, 0.36, 0.15), (0.97, 3.63, 0.25, 0.11), (1.02, 3.49, 0.12, 0.06)]
    rings = []
    for x, z, yh, zh in specs:
        ring = []
        for i in range(8):
            t = 2 * math.pi * i / 8 + math.pi / 8
            ring.append(Vector((sx * x, math.cos(t) * yh, z + math.sin(t) * zh)))
        rings.append(ring)
    return loft("Pauldron." + side, rings, mat["charcoal"])


def build_hand(mat, side, wrist, dirv, staff_grip):
    """Chunky stylised hand: palm block, three two-segment fingers and a thumb."""
    parts = []
    bone = "Hand." + side
    sx = -1.0 if side == "R" else 1.0
    if staff_grip:
        palm_c = Vector((STAFF_X + sx * 0.02, STAFF_Y + 0.16, 2.66))
        parts.append(bevel_box("Palm." + side, tuple(palm_c), (0.26, 0.24, 0.34),
                               mat["black"], bevel=0.035))
        for k in range(3):
            z = 2.79 - k * 0.115
            parts.append(bevel_box("Finger%s%d" % (side, k),
                                   (STAFF_X - sx * 0.01, STAFF_Y - 0.06, z),
                                   (0.235, 0.115, 0.085), mat["black"], bevel=0.022))
            parts.append(bevel_box("FingerTip%s%d" % (side, k),
                                   (STAFF_X + sx * 0.11, STAFF_Y + 0.02, z),
                                   (0.075, 0.17, 0.08), mat["black"], bevel=0.02))
        parts.append(bevel_box("Thumb." + side, (STAFF_X + sx * 0.02, STAFF_Y + 0.21, 2.86),
                               (0.13, 0.15, 0.12), mat["black"], bevel=0.03))
    else:
        palm_c = wrist + dirv * 0.11
        parts.append(bevel_box("Palm." + side, tuple(palm_c), (0.28, 0.30, 0.24),
                               mat["black"], bevel=0.04))
        for k, dx in enumerate((-0.092, 0.0, 0.092)):
            parts.append(bevel_box("Finger%s%d" % (side, k),
                                   (palm_c.x + dx, palm_c.y - 0.05, palm_c.z - 0.19),
                                   (0.085, 0.17, 0.14), mat["black"], bevel=0.022))
            parts.append(bevel_box("FingerTip%s%d" % (side, k),
                                   (palm_c.x + dx, palm_c.y - 0.10, palm_c.z - 0.31),
                                   (0.082, 0.14, 0.11), mat["black"], bevel=0.02))
        parts.append(bevel_box("Thumb." + side, (palm_c.x + sx * 0.13, palm_c.y - 0.10,
                                                 palm_c.z - 0.10),
                               (0.10, 0.14, 0.19), mat["black"], bevel=0.025))
    for ob in parts:
        assign_rigid(ob, bone)
    return parts


def scarf_weight(co):
    t = smoothstep(3.70, 4.10, co.z)
    return {"Neck": t, "Chest": 1.0 - t}


def build_scarf(mat):
    """Cowl wrapped around the neck plus two pointed ends hanging on the chest."""
    parts = []
    rings = [ring_superellipse(z, w, d, n=12, p=0.66)
             for z, w, d in [(4.10, 0.78, 0.76), (3.99, 0.86, 0.84), (3.86, 0.82, 0.80)]]
    bottom = [Vector(v) for v in rings[-1]]
    for i, v in enumerate(bottom):
        v.z = 3.86 - (0.10 if i % 2 else 0.03)
    rings[-1] = bottom
    cowl = loft("ScarfCowl", rings, mat["charcoal"], cap_start=False, cap_end=False)
    assign_fn(cowl, scarf_weight)
    parts.append(cowl)

    for k, (x0, drift) in enumerate(((-0.21, -0.04), (0.18, 0.05))):
        pts = [(Vector((x0, -0.46, 3.96)), 0.18, 0.08),
               (Vector((x0 + drift, -0.50, 3.70)), 0.19, 0.08),
               (Vector((x0 + drift * 2, -0.52, 3.44)), 0.16, 0.07)]
        strip = path_loft("ScarfEnd%d" % k, pts, mat["charcoal"], n=6, p=0.6)
        assign_fn(strip, scarf_weight)
        parts.append(strip)
        tip = taper_prism("ScarfTip%d" % k,
                          Vector((x0 + drift * 2, -0.52, 3.45)), 0.16, 0.07,
                          Vector((x0 + drift * 2.4, -0.53, 3.24)), mat["charcoal"], n=4)
        assign_fn(tip, scarf_weight)
        parts.append(tip)
    return parts

def build_arm(mat, side, sh, el, wr):
    parts = []
    up_bone, lo_bone = "UpperArm." + side, "LowerArm." + side
    sx = -1.0 if side == "R" else 1.0
    wfn = lambda co: arm_weight(co, sh, el, wr, up_bone, lo_bone)

    pad = build_pauldron(mat, side, sx)
    assign_rigid(pad, up_bone)
    parts.append(pad)

    d_dir = (wr - el).normalized()
    cuff_start = el + (wr - el) * 0.72
    sleeve = path_loft("Sleeve." + side,
                       [(sh, 0.48, 0.50), (el, 0.55, 0.57), (cuff_start, 0.74, 0.70)],
                       mat["black"], n=8, p=0.58)
    assign_fn(sleeve, wfn)
    parts.append(sleeve)

    cuff_end = wr + d_dir * 0.02
    cuff = path_loft("Cuff." + side, [(cuff_start, 0.77, 0.73), (cuff_end, 0.75, 0.71)],
                     mat["dark_purple"], n=8, p=0.58)
    assign_rigid(cuff, lo_bone)
    parts.append(cuff)

    parts += build_hand(mat, side, wr, d_dir, staff_grip=(side == "R"))
    return parts

# ------------------------------------------------------------------ staff

def build_staff(mat):
    parts = []
    x, y = STAFF_X, STAFF_Y
    shaft_specs = [
        ((x + 0.00, y + 0.05, 0.26), 0.045, 0.045),
        ((x - 0.02, y + 0.04, 0.62), 0.125, 0.120),
        ((x + 0.02, y + 0.00, 1.10), 0.118, 0.114),
        ((x - 0.01, y + 0.03, 1.58), 0.136, 0.131),
        ((x + 0.02, y - 0.01, 2.06), 0.120, 0.116),
        ((x - 0.02, y + 0.03, 2.56), 0.134, 0.129),
        ((x + 0.02, y - 0.01, 3.06), 0.122, 0.118),
        ((x - 0.02, y + 0.02, 3.56), 0.136, 0.131),
        ((x + 0.02, y - 0.01, 4.06), 0.120, 0.116),
        ((x + 0.00, y + 0.02, 4.56), 0.132, 0.127),
        ((x + 0.01, y + 0.00, 5.02), 0.126, 0.122),
        ((x + 0.00, y + 0.00, 5.34), 0.140, 0.135),
    ]
    shaft = path_loft("StaffShaft", [(Vector(c), w, d) for c, w, d in shaft_specs],
                      mat["black"], n=6, p=0.78)
    assign_rigid(shaft, "Staff")
    parts.append(shaft)

    cup = loft("StaffCup",
               [ring_superellipse(z, w, d, n=6, p=0.78, cx=x, cy=y)
                for z, w, d in [(5.26, 0.26, 0.26), (5.38, 0.40, 0.36), (5.48, 0.36, 0.32)]],
               mat["dark_purple"], cap_start=False)
    assign_rigid(cup, "Staff")
    parts.append(cup)

    for sx in (-1, 1):
        prong = path_loft("StaffProng",
                          [(Vector((x + sx * 0.14, y, 5.32)), 0.15, 0.140),
                           (Vector((x + sx * 0.26, y, 5.58)), 0.15, 0.135),
                           (Vector((x + sx * 0.25, y, 5.88)), 0.12, 0.115),
                           (Vector((x + sx * 0.13, y, 6.14)), 0.08, 0.075)],
                          mat["dark_purple"], n=4, p=0.75)
        assign_rigid(prong, "Staff")
        parts.append(prong)

    gem = bupyramid("StaffCrystal", (x, y), 0.225, 0.165, 5.42, 5.76, 6.14,
                    mat["magic_purple"], n=6, phase=math.pi / 6,
                    mid_material_index=1, mid_mat=mat["light_purple"])
    assign_rigid(gem, "Staff")
    parts.append(gem)
    return parts


# ------------------------------------------------------------------ rig

def bone_defs():
    hand_r_tail = R_WR + (R_WR - R_EL).normalized() * 0.28
    hand_l_tail = L_WR + (L_WR - L_EL).normalized() * 0.28
    return [
        ("Root", (0, 0, 0.0), (0, 0, 0.35), None, False),
        ("Hips", (0, 0, HIP_Z), (0, 0, 2.62), "Root", False),
        ("Spine", (0, 0, 2.62), (0, 0, WAIST_Z), "Hips", True),
        ("Chest", (0, 0, WAIST_Z), (0, 0, CHEST_Z), "Spine", True),
        ("Neck", (0, 0, CHEST_Z), (0, 0, NECK_Z), "Chest", True),
        ("Head", (0, 0, NECK_Z), (0, 0, HEAD_TOP), "Neck", True),
        ("Hat", (0, 0, BRIM_Z), (0.10, 0.07, 6.02), "Head", False),
        ("UpperArm.R", tuple(R_SH), tuple(R_EL), "Chest", False),
        ("LowerArm.R", tuple(R_EL), tuple(R_WR), "UpperArm.R", True),
        ("Hand.R", tuple(R_WR), tuple(hand_r_tail), "LowerArm.R", True),
        ("Staff", (STAFF_X, STAFF_Y, STAFF_GRIP_Z), (STAFF_X, STAFF_Y, STAFF_GRIP_Z + 0.7),
         "Hand.R", False),
        ("UpperArm.L", tuple(L_SH), tuple(L_EL), "Chest", False),
        ("LowerArm.L", tuple(L_EL), tuple(L_WR), "UpperArm.L", True),
        ("Hand.L", tuple(L_WR), tuple(hand_l_tail), "LowerArm.L", True),
        ("UpperLeg.R", (-0.33, 0, HIP_Z), (-0.35, 0, KNEE_Z), "Hips", False),
        ("LowerLeg.R", (-0.35, 0, KNEE_Z), (-0.37, 0, ANKLE_Z), "UpperLeg.R", True),
        ("Foot.R", (-0.37, 0, ANKLE_Z), (-0.37, -0.44, 0.22), "LowerLeg.R", True),
        ("UpperLeg.L", (0.33, 0, HIP_Z), (0.35, 0, KNEE_Z), "Hips", False),
        ("LowerLeg.L", (0.35, 0, KNEE_Z), (0.37, 0, ANKLE_Z), "UpperLeg.L", True),
        ("Foot.L", (0.37, 0, ANKLE_Z), (0.37, -0.44, 0.22), "LowerLeg.L", True),
        ("Robe.F", (0, -0.18, 2.60), (0, -0.46, 1.05), "Hips", False),
        ("Robe.B", (0, 0.18, 2.60), (0, 0.46, 1.05), "Hips", False),
        ("Robe.L", (0.18, 0, 2.60), (0.46, 0, 1.05), "Hips", False),
        ("Robe.R", (-0.18, 0, 2.60), (-0.46, 0, 1.05), "Hips", False),
    ]


def build_rig():
    arm_data = bpy.data.armatures.new("WitchArmature")
    rig = bpy.data.objects.new("Witch_Rig", arm_data)
    bpy.context.scene.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    created = {}
    for name, head, tail, parent, connected in bone_defs():
        eb = arm_data.edit_bones.new(name)
        eb.head = Vector(head)
        eb.tail = Vector(tail)
        eb.roll = 0.0
        if parent:
            eb.parent = created[parent]
            eb.use_connect = connected
        created[name] = eb
    bpy.ops.object.mode_set(mode="OBJECT")
    for pb in rig.pose.bones:
        pb.rotation_mode = "XYZ"
    return rig


def bind(mesh_obj, rig):
    mesh_obj.parent = rig
    mod = mesh_obj.modifiers.new("Armature", "ARMATURE")
    mod.object = rig
    mod.use_deform_preserve_volume = False


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    out = "work/witch.blend"
    if "--out" in argv:
        out = argv[argv.index("--out") + 1]

    clear_scene()
    mats = build_materials()
    body_parts = []
    body_parts += build_legs(mats)
    body_parts += build_robe(mats)
    body_parts += build_collar_neck(mats)
    body_parts += build_scarf(mats)
    body_parts += build_head(mats)
    body_parts += build_hair(mats)
    body_parts += build_hat(mats)
    body_parts += build_arm(mats, "R", R_SH, R_EL, R_WR)
    body_parts += build_arm(mats, "L", L_SH, L_EL, L_WR)

    staff_parts = build_staff(mats)
    body_tris = tri_count(body_parts)
    staff_tris = tri_count(staff_parts)

    staff = join(staff_parts, "Witch_Staff")
    body = join(body_parts, "Witch_Body")

    rig = build_rig()
    bind(body, rig)
    bind(staff, rig)

    for ob in (body, staff):
        for poly in ob.data.polygons:
            poly.use_smooth = False
        if not ob.data.uv_layers:
            ob.data.uv_layers.new(name="UVMap")

    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    path = os.path.join(root, out)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=path)

    print("WITCH_STATS " + repr({
        "body_tris": body_tris,
        "staff_tris": staff_tris,
        "total_tris": body_tris + staff_tris,
        "body_verts": len(body.data.vertices),
        "staff_verts": len(staff.data.vertices),
        "materials": len(bpy.data.materials),
        "bones": len(rig.data.bones),
        "body_groups": len(body.vertex_groups),
        "saved": path,
    }))


if __name__ == "__main__":
    main()
