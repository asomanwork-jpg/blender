"""Shared mesh + material helpers for the witch asset pipeline.

Coordinate convention: Z up, character faces -Y, character's right side is -X.
One Blender unit == one Roblox stud.
"""
import math

import bmesh
import bpy
from mathutils import Vector

PALETTE = {
    "black": "#100D18",
    "charcoal": "#211B2B",
    "dark_purple": "#35105B",
    "magic_purple": "#8735DB",
    "light_purple": "#B78BEA",
    "shadow": "#07060C",
}


def srgb_to_linear(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hexcol(h, a=1.0):
    h = h.lstrip("#")
    return tuple(srgb_to_linear(int(h[i:i + 2], 16)) for i in (0, 2, 4)) + (a,)


def make_material(name, color, rough=0.85, metal=0.0, emit=None, emit_strength=0.0):
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    col = hexcol(color)
    bsdf.inputs["Base Color"].default_value = col
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    bsdf.inputs["Specular IOR Level"].default_value = 0.28
    if emit:
        bsdf.inputs["Emission Color"].default_value = hexcol(emit)
        bsdf.inputs["Emission Strength"].default_value = emit_strength
    mat.diffuse_color = col
    return mat


# ---------------------------------------------------------------- mesh helpers

def _finalize(ob, smooth=False, merge=0.0):
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    if merge > 0:
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.update()
    for poly in me.polygons:
        poly.use_smooth = smooth
    return ob


def new_obj(name, verts, faces, mat=None, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.validate(verbose=False)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if mat is not None:
        ob.data.materials.append(mat)
    return _finalize(ob, smooth=smooth)


def ring_superellipse(z, w, d, n=16, p=0.62, cx=0.0, cy=0.0, phase=0.0):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n + phase
        ct, st = math.cos(t), math.sin(t)
        x = math.copysign(abs(ct) ** p, ct) * w / 2
        y = math.copysign(abs(st) ** p, st) * d / 2
        pts.append(Vector((cx + x, cy + y, z)))
    return pts


def loft(name, rings, mat=None, cap_start=True, cap_end=True, smooth=False, **kw):
    """Skin a list of equal-length vertex rings into a tube."""
    n = len(rings[0])
    verts = [v for r in rings for v in r]
    faces = []
    for k in range(len(rings) - 1):
        a, b = k * n, (k + 1) * n
        for i in range(n):
            j = (i + 1) % n
            faces.append((a + i, a + j, b + j, b + i))
    if cap_start:
        faces.append(tuple(range(n - 1, -1, -1)))
    if cap_end:
        last = (len(rings) - 1) * n
        faces.append(tuple(range(last, last + n)))
    return new_obj(name, verts, faces, mat, smooth=smooth, **kw)


def path_loft(name, samples, mat, n=8, p=0.62, phase=math.pi / 8, smooth=False):
    """samples: list of (center Vector, width, depth). Rings face along the path."""
    rings = []
    for idx, (c, w, d) in enumerate(samples):
        if idx == 0:
            axis = (Vector(samples[1][0]) - Vector(c))
        elif idx == len(samples) - 1:
            axis = (Vector(c) - Vector(samples[idx - 1][0]))
        else:
            axis = (Vector(samples[idx + 1][0]) - Vector(samples[idx - 1][0]))
        axis.normalize()
        q = Vector((0, 0, 1)).rotation_difference(axis)
        ring = []
        for i in range(n):
            t = 2 * math.pi * i / n + phase
            ct, st = math.cos(t), math.sin(t)
            x = math.copysign(abs(ct) ** p, ct) * w / 2
            y = math.copysign(abs(st) ** p, st) * d / 2
            ring.append(Vector((x, y, 0)) + Vector(c))
        rings.append([q @ (v - Vector(c)) + Vector(c) for v in ring])
    return loft(name, rings, mat, smooth=smooth)


def bevel_box(name, center, size, mat=None, bevel=0.05, segments=1, rot=None):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    if bevel > 0:
        bmesh.ops.bevel(
            bm,
            geom=list(bm.verts) + list(bm.edges) + list(bm.faces),
            offset=bevel,
            segments=segments,
            profile=0.5,
            affect="EDGES",
            clamp_overlap=True,
        )
    if rot is not None:
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=rot.to_matrix(), verts=bm.verts)
    bmesh.ops.translate(bm, vec=Vector(center), verts=bm.verts)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if mat is not None:
        ob.data.materials.append(mat)
    return _finalize(ob)


def taper_prism(name, base_center, base_w, base_d, tip, mat, n=4, phase=math.pi / 4,
                tip_w=0.0, tip_d=0.0):
    """A faceted spike/frustum: base ring at base_center, ring (or point) at tip."""
    ring_a = ring_superellipse(0, base_w, base_d, n=n, p=0.5, phase=phase)
    ring_a = [Vector((v.x, v.y, base_center[2])) + Vector((base_center[0], base_center[1], 0))
              for v in ring_a]
    verts = list(ring_a)
    faces = [tuple(range(n - 1, -1, -1))]
    tip = Vector(tip)
    if tip_w > 0:
        ring_b = ring_superellipse(0, tip_w, tip_d, n=n, p=0.5, phase=phase)
        ring_b = [Vector((v.x + tip.x, v.y + tip.y, tip.z)) for v in ring_b]
        verts.extend(ring_b)
        for i in range(n):
            j = (i + 1) % n
            faces.append((i, j, n + j, n + i))
        faces.append(tuple(range(n, 2 * n)))
    else:
        verts.append(tip)
        for i in range(n):
            j = (i + 1) % n
            faces.append((i, j, n))
    return new_obj(name, verts, faces, mat)


def bupyramid(name, center, radius_x, radius_y, z_bottom, z_mid, z_top, mat, n=6,
              phase=0.0, mid_material_index=None, mid_mat=None):
    """Faceted crystal: bottom apex, mid ring, top apex."""
    cx, cy = center[0], center[1]
    rings = []
    mids = []
    for i in range(n):
        t = 2 * math.pi * i / n + phase
        mids.append(Vector((cx + math.cos(t) * radius_x, cy + math.sin(t) * radius_y, z_mid)))
    verts = [Vector((cx, cy, z_bottom))] + mids + [Vector((cx, cy, z_top))]
    bottom_idx, mid0, top_idx = 0, 1, 1 + n
    faces = []
    for i in range(n):
        j = (i + 1) % n
        faces.append((bottom_idx, mid0 + j, mid0 + i))
        faces.append((mid0 + i, mid0 + j, top_idx))
    ob = new_obj(name, verts, faces, mat)
    if mid_mat is not None:
        ob.data.materials.append(mid_mat)
        upper = mid_material_index if mid_material_index is not None else 1
        for poly in ob.data.polygons:
            if all(v >= mid0 for v in poly.vertices):
                poly.material_index = upper
    return ob


def mirror_x(ob, name=None):
    """Duplicate an object mirrored across X."""
    new = ob.copy()
    new.data = ob.data.copy()
    new.name = name or ob.name.replace(".R", ".L")
    bpy.context.scene.collection.objects.link(new)
    for v in new.data.vertices:
        v.co.x = -v.co.x
    _finalize(new)
    return new


# ---------------------------------------------------------------- weights

def assign_rigid(ob, bone):
    vg = ob.vertex_groups.new(name=bone)
    vg.add(list(range(len(ob.data.vertices))), 1.0, "REPLACE")


def assign_fn(ob, fn):
    groups = {}
    for v in ob.data.vertices:
        for bone, w in fn(v.co).items():
            if w <= 1e-4:
                continue
            vg = groups.get(bone)
            if vg is None:
                vg = groups[bone] = ob.vertex_groups.new(name=bone)
            vg.add([v.index], w, "REPLACE")


def smoothstep(a, b, x):
    if a == b:
        return 0.0 if x < a else 1.0
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def join(objects, name):
    for ob in bpy.context.scene.objects:
        ob.select_set(False)
    for ob in objects:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.object.join()
    joined = bpy.context.view_layer.objects.active
    joined.name = name
    joined.data.name = name
    return joined


def tri_count(objects):
    total = 0
    for ob in objects:
        for poly in ob.data.polygons:
            total += max(0, len(poly.vertices) - 2)
    return total


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps = 30
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    return scene
