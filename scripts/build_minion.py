"""Build the Shadow Minion (summoned enemy): low-poly mesh + rig.

blender -b --factory-startup -P scripts/build_minion.py -- [--out work/minion.blend]
Z up, faces -Y, 1 unit = 1 Roblox stud. Height ~1.55 studs.
"""
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from wcommon import (PALETTE, assign_fn, assign_rigid, bevel_box, clear_scene, join, loft,
                     make_material, path_loft, ring_superellipse, smoothstep, taper_prism,
                     tri_count)

D = math.radians

HIP_Z = 0.44
KNEE_Z = 0.24
ANKLE_Z = 0.10
CHEST_Z = 0.92
NECK_Z = 1.02
HEAD_BOT = 0.98
HEAD_TOP = 1.44

SH = {s: Vector((sx * 0.27, 0.0, 0.88)) for s, sx in (("R", -1), ("L", 1))}
EL = {s: Vector((sx * 0.38, -0.02, 0.68)) for s, sx in (("R", -1), ("L", 1))}
WR = {s: Vector((sx * 0.44, -0.04, 0.48)) for s, sx in (("R", -1), ("L", 1))}


def build_materials():
    m = {
        "black": make_material("M_MinionBlack", PALETTE["black"], rough=0.78),
        "charcoal": make_material("M_MinionCharcoal", PALETTE["charcoal"], rough=0.86),
        "eye": make_material("M_MinionEye", PALETTE["magic_purple"], rough=0.3,
                             emit=PALETTE["magic_purple"], emit_strength=5.0),
    }
    return m


def body_weight(co):
    z = co.z
    if z >= CHEST_Z:
        return {"Chest": 1.0}
    if z >= 0.62:
        t = smoothstep(0.62, CHEST_Z, z)
        return {"Chest": t, "Hips": 1.0 - t}
    return {"Hips": 1.0}


def build_mat_minion():
    parts = []
    mats = build_materials()

    for side, sx in (("R", -1.0), ("L", 1.0)):
        hip = Vector((sx * 0.15, 0, HIP_Z))
        knee = Vector((sx * 0.16, -0.01, KNEE_Z))
        ankle = Vector((sx * 0.17, -0.02, ANKLE_Z))
        upper = path_loft("M_UpperLeg." + side, [(hip, 0.19, 0.20), (knee, 0.17, 0.18)],
                          mats["black"], n=8, p=0.55)
        assign_rigid(upper, "UpperLeg." + side)
        lower = path_loft("M_LowerLeg." + side, [(knee, 0.17, 0.18), (ankle, 0.16, 0.17)],
                          mats["black"], n=8, p=0.55)
        assign_rigid(lower, "LowerLeg." + side)
        foot = bevel_box("M_Foot." + side, (sx * 0.17, -0.05, 0.09), (0.24, 0.34, 0.18),
                         mats["black"], bevel=0.04)
        assign_rigid(foot, "Foot." + side)
        parts += [upper, lower, foot]

    body = loft("M_Body",
                [ring_superellipse(z, w, d, n=10, p=0.62)
                 for z, w, d in [(0.34, 0.44, 0.38), (0.62, 0.52, 0.44),
                                 (0.86, 0.56, 0.46), (0.98, 0.50, 0.42)]],
                mats["black"])
    assign_fn(body, body_weight)
    parts.append(body)

    head = bevel_box("M_Head", (0.0, -0.01, (HEAD_BOT + HEAD_TOP) / 2),
                     (0.64, 0.60, HEAD_TOP - HEAD_BOT), mats["black"], bevel=0.10)
    assign_rigid(head, "Head")
    parts.append(head)

    for sx in (-1, 1):
        eye = bevel_box("M_Eye" + ("R" if sx < 0 else "L"), (sx * 0.132, -0.305, 1.17),
                        (0.135, 0.05, 0.115), mats["eye"], bevel=0.01)
        assign_rigid(eye, "Head")
        parts.append(eye)

    for sx in (-1, 1):
        horn = path_loft("M_Horn" + ("R" if sx < 0 else "L"),
                         [(Vector((sx * 0.19, 0.02, 1.30)), 0.19, 0.19),
                          (Vector((sx * 0.26, 0.06, 1.44)), 0.15, 0.15),
                          (Vector((sx * 0.33, 0.11, 1.57)), 0.10, 0.10),
                          (Vector((sx * 0.35, 0.15, 1.68)), 0.02, 0.02)],
                         mats["charcoal"], n=5, p=0.6)
        assign_rigid(horn, "Head")
        parts.append(horn)

    # jagged shadow skirt around the waist
    skirt = loft("M_Skirt",
                 [ring_superellipse(0.44, 0.62, 0.56, n=10, p=0.62),
                  ring_superellipse(0.20, 0.74, 0.66, n=10, p=0.62)],
                 mats["charcoal"], cap_start=False, cap_end=False)
    hem = [v for v in skirt.data.vertices]
    for idx, v in enumerate(hem):
        if v.co.z < 0.3:
            v.co.z += 0.11 if idx % 2 else 0.0
    assign_rigid(skirt, "Hips")
    parts.append(skirt)

    for side in ("R", "L"):
        sh, el, wr = SH[side], EL[side], WR[side]
        arm = path_loft("M_Arm." + side, [(sh, 0.20, 0.20), (el, 0.18, 0.18), (wr, 0.16, 0.16)],
                        mats["black"], n=6, p=0.6)
        assign_rigid(arm, "UpperArm." + side)
        parts.append(arm)
        hand = bevel_box("M_Hand." + side, (wr.x, wr.y, wr.z - 0.07), (0.20, 0.20, 0.18),
                         mats["black"], bevel=0.03)
        assign_rigid(hand, "Hand." + side)
        parts.append(hand)
        sxh = -1.0 if side == "R" else 1.0
        for c in range(3):
            claw = taper_prism("M_Claw%s%d" % (side, c),
                               Vector((wr.x + (c - 1) * 0.062, wr.y - 0.02, wr.z - 0.15)),
                               0.055, 0.055,
                               Vector((wr.x + (c - 1) * 0.075, wr.y - 0.07, wr.z - 0.26)),
                               mats["charcoal"], n=4)
            assign_rigid(claw, "Hand." + side)
            parts.append(claw)
    return parts, mats


def bone_defs():
    return [
        ("Root", (0, 0, 0.0), (0, 0, 0.22), None, False),
        ("Hips", (0, 0, HIP_Z), (0, 0, 0.64), "Root", False),
        ("Chest", (0, 0, 0.64), (0, 0, CHEST_Z), "Hips", True),
        ("Neck", (0, 0, CHEST_Z), (0, 0, NECK_Z), "Chest", True),
        ("Head", (0, 0, NECK_Z), (0, 0, HEAD_TOP), "Neck", True),
        ("UpperArm.R", tuple(SH["R"]), tuple(EL["R"]), "Chest", False),
        ("LowerArm.R", tuple(EL["R"]), tuple(WR["R"]), "UpperArm.R", True),
        ("Hand.R", tuple(WR["R"]), tuple(WR["R"] + Vector((-0.07, -0.03, -0.18))), "LowerArm.R", True),
        ("UpperArm.L", tuple(SH["L"]), tuple(EL["L"]), "Chest", False),
        ("LowerArm.L", tuple(EL["L"]), tuple(WR["L"]), "UpperArm.L", True),
        ("Hand.L", tuple(WR["L"]), tuple(WR["L"] + Vector((0.07, -0.03, -0.18))), "LowerArm.L", True),
        ("UpperLeg.R", (-0.15, 0, HIP_Z), (-0.16, 0, KNEE_Z), "Hips", False),
        ("LowerLeg.R", (-0.16, 0, KNEE_Z), (-0.17, 0, ANKLE_Z), "UpperLeg.R", True),
        ("Foot.R", (-0.17, 0, ANKLE_Z), (-0.17, -0.30, 0.08), "LowerLeg.R", True),
        ("UpperLeg.L", (0.15, 0, HIP_Z), (0.16, 0, KNEE_Z), "Hips", False),
        ("LowerLeg.L", (0.16, 0, KNEE_Z), (0.17, 0, ANKLE_Z), "UpperLeg.L", True),
        ("Foot.L", (0.17, 0, ANKLE_Z), (0.17, -0.30, 0.08), "LowerLeg.L", True),
    ]


def build_rig():
    arm_data = bpy.data.armatures.new("MinionArmature")
    rig = bpy.data.objects.new("Minion_Rig", arm_data)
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


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    out = "work/minion.blend"
    if "--out" in argv:
        out = argv[argv.index("--out") + 1]

    clear_scene()
    bpy.context.scene.render.fps = 30
    parts, mats = build_mat_minion()
    tris = tri_count(parts)
    body = join(parts, "Shadow_Minion")

    rig = build_rig()
    body.parent = rig
    mod = body.modifiers.new("Armature", "ARMATURE")
    mod.object = rig

    for poly in body.data.polygons:
        poly.use_smooth = False
    if not body.data.uv_layers:
        body.data.uv_layers.new(name="UVMap")

    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    path = os.path.join(root, out)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=path)
    print("MINION_STATS " + repr({
        "tris": tris, "verts": len(body.data.vertices),
        "bones": len(rig.data.bones), "materials": len(bpy.data.materials),
        "saved": path}))


if __name__ == "__main__":
    main()
