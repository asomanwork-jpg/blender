"""Verify an exported file by re-importing it into a clean session.

blender -b --python scripts/verify_export.py -- model.fbx
Prints a JSON report and exits non-zero when a check fails.
"""
import json
import os
import sys

import bmesh
import bpy


def argv_files():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    return [a for a in args if not a.startswith("-")]


MAGIC = {
    ".fbx": (b"Kaydara FBX Binary", b"Kaydara"),
    ".glb": (b"glTF",),
    ".gltf": (b"{",),
    ".blend": (b"BLENDER",),
}


def magic_ok(path):
    with open(path, "rb") as fh:
        head = fh.read(16)
    return any(head.startswith(sig) for sig in MAGIC.get(os.path.splitext(path)[1].lower(), ()))


def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    ext = os.path.splitext(path)[1].lower()
    if ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=path)
    elif ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=path)
    elif ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=path)
    else:
        raise SystemExit("unsupported format: " + ext)


def mesh_stats(obj):
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold)
    loose = sum(1 for v in bm.verts if not v.link_edges)
    bm.free()
    tris = sum(max(0, len(p.vertices) - 2) for p in me.polygons)
    return {
        "name": obj.name,
        "verts": len(me.vertices),
        "polys": len(me.polygons),
        "tris": tris,
        "uv_layers": len(me.uv_layers),
        "materials": [s.material.name for s in obj.material_slots if s.material],
        "non_manifold_edges": non_manifold,
        "loose_verts": loose,
        "has_armature_modifier": any(m.type == "ARMATURE" for m in obj.modifiers),
        "unweighted_verts": (sum(1 for v in me.vertices if not v.groups)
                             if any(m.type == "ARMATURE" for m in obj.modifiers) else None),
        "max_influences": max((len(v.groups) for v in me.vertices), default=0),
    }


def world_verts(meshes):
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for m in meshes:
        ev = m.evaluated_get(dg)
        me = ev.to_mesh()
        out.extend(tuple(ev.matrix_world @ v.co) for v in me.vertices)
        ev.to_mesh_clear()
    return out


def max_move(a, b):
    if not a or len(a) != len(b):
        return None
    return round(max(sum((p - q) ** 2 for p, q in zip(va, vb)) ** 0.5 for va, vb in zip(a, b)), 6)


def bind(rig, act):
    rig.animation_data_create()
    rig.animation_data.action = act
    if hasattr(act, "slots") and act.slots:
        rig.animation_data.action_slot = act.slots[0]


def main():
    files = argv_files()
    if not files:
        raise SystemExit("usage: blender -b --python verify_export.py -- <file>")
    path = os.path.abspath(files[0])
    report = {"file": os.path.basename(path), "problems": []}
    if not os.path.isfile(path):
        print(json.dumps({"file": path, "problems": ["missing"]}))
        return 1
    report["size_bytes"] = os.path.getsize(path)
    report["magic_ok"] = magic_ok(path)
    if not report["magic_ok"]:
        report["problems"].append("magic bytes do not match the extension")

    load(path)
    meshes = [o for o in bpy.data.objects if o.type == "MESH"]
    rigs = [o for o in bpy.data.objects if o.type == "ARMATURE"]
    report["mesh_count"] = len(meshes)
    report["armature_count"] = len(rigs)
    report["meshes"] = [mesh_stats(m) for m in meshes]
    if rigs:
        rig = rigs[0]
        report["bone_count"] = len(rig.data.bones)
        report["bones"] = [{"name": b.name, "parent": b.parent.name if b.parent else None}
                           for b in rig.data.bones]
    report["actions"] = [{"name": a.name,
                          "frame_range": [round(v, 1) for v in a.frame_range]}
                         for a in bpy.data.actions]
    report["fps"] = bpy.context.scene.render.fps

    if meshes and rigs and bpy.data.actions:
        rig = rigs[0]
        for act in bpy.data.actions:
            bind(rig, act)
            start, end = (int(round(v)) for v in act.frame_range)
            bpy.context.scene.frame_set(start)
            bpy.context.view_layer.update()
            first = world_verts(meshes)
            bpy.context.scene.frame_set((start + end) // 2)
            bpy.context.view_layer.update()
            mid = world_verts(meshes)
            delta = max_move(first, mid)
            moved = delta is not None and delta > 1e-4
            report.setdefault("deformation", {})[act.name] = {
                "frame_start": start, "frame_end": end,
                "max_vertex_move_m": delta, "moves": bool(moved)}
            if not moved:
                report["problems"].append("action %s does not deform the mesh" % act.name)

    if not meshes:
        report["problems"].append("no mesh objects")
    if any(m["unweighted_verts"] not in (None, 0) for m in report["meshes"]):
        report["problems"].append("a skinned mesh has unweighted vertices")
    if any(m["uv_layers"] == 0 for m in report["meshes"]):
        report["problems"].append("a mesh has no UV layer")
    report["ok"] = not report["problems"]
    print("VERIFY_JSON " + json.dumps(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
