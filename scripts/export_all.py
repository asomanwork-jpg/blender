"""Export the witch + minion deliverables (blend, FBX per model and per clip).

blender -b --factory-startup -P scripts/export_all.py
"""
import os
import shutil
import sys

import bpy

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
WITCH_DIR = os.path.join(ROOT, "assets", "witch_enemy")
MINION_DIR = os.path.join(ROOT, "assets", "shadow_minion")

WITCH_CLIPS = ["Witch_Idle", "Witch_Walk", "Witch_Run", "Witch_Jump", "Witch_Fall",
               "Witch_Summon", "Witch_ThrowOrb", "Witch_Pounce", "Witch_Hit", "Witch_Death"]
MINION_CLIPS = ["Minion_Idle", "Minion_Walk", "Minion_Run", "Minion_Attack", "Minion_Death"]

FPS = 30


def select_only(objs):
    for ob in bpy.context.scene.objects:
        ob.select_set(False)
    for ob in objs:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]


def export_fbx(path, use_nla, objs=None):
    if objs is not None:
        select_only(objs)
        use_sel = True
    else:
        use_sel = False
    bpy.ops.export_scene.fbx(
        filepath=path,
        use_selection=use_sel,
        object_types={"ARMATURE", "MESH"},
        apply_scale_options="FBX_SCALE_NONE",
        axis_forward="-Z",
        axis_up="Y",
        mesh_smooth_type="FACE",
        use_triangles=False,
        add_leaf_bones=False,
        use_armature_deform_only=False,
        primary_bone_axis="Y",
        secondary_bone_axis="X",
        bake_anim=True,
        bake_anim_use_all_actions=False,
        bake_anim_use_nla_strips=use_nla,
        bake_anim_force_startend_keying=True,
        bake_anim_step=1.0,
        bake_anim_simplify_factor=0.0,
        path_mode="COPY",
        embed_textures=False,
    )
    print("EXPORT %-52s %8d bytes" % (os.path.basename(path), os.path.getsize(path)))


def export_witch():
    os.makedirs(WITCH_DIR, exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=os.path.join(ROOT, "work", "witch_anim.blend"))
    scene = bpy.context.scene
    scene.render.fps = FPS
    rig = bpy.data.objects["Witch_Rig"]
    body = bpy.data.objects["Witch_Body"]
    staff = bpy.data.objects["Witch_Staff"]

    shutil.copyfile(os.path.join(ROOT, "work", "witch_anim.blend"),
                    os.path.join(WITCH_DIR, "Witch_Enemy.blend"))

    # whole character with every clip baked from its NLA track
    tracks = list(rig.animation_data.nla_tracks)
    for tr in tracks:
        tr.mute = False
    export_fbx(os.path.join(WITCH_DIR, "Witch_Enemy.fbx"), use_nla=True)
    for tr in tracks:
        tr.mute = True

    # per-clip FBX (Roblox animation import path)
    for clip in WITCH_CLIPS:
        act = bpy.data.actions[clip]
        rig.animation_data.action = act
        start, end = (int(round(v)) for v in act.frame_range)
        scene.frame_start, scene.frame_end = start, end
        export_fbx(os.path.join(WITCH_DIR, clip + ".fbx"), use_nla=False,
                   objs=[rig, body, staff])
    rig.animation_data.action = None

    # stand-alone staff prop
    staff_copy = staff.copy()
    staff_copy.data = staff.data.copy()
    staff_copy.name = "Witch_Staff_Prop"
    scene.collection.objects.link(staff_copy)
    staff_copy.modifiers.clear()
    staff_copy.parent = None
    staff_copy.animation_data_clear()
    staff_copy.matrix_world.identity()
    export_fbx(os.path.join(WITCH_DIR, "Witch_Staff.fbx"), use_nla=False, objs=[staff_copy])


def export_minion():
    os.makedirs(MINION_DIR, exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=os.path.join(ROOT, "work", "minion_anim.blend"))
    scene = bpy.context.scene
    scene.render.fps = FPS
    rig = bpy.data.objects["Minion_Rig"]
    body = bpy.data.objects["Shadow_Minion"]

    shutil.copyfile(os.path.join(ROOT, "work", "minion_anim.blend"),
                    os.path.join(MINION_DIR, "Shadow_Minion.blend"))

    tracks = list(rig.animation_data.nla_tracks)
    for tr in tracks:
        tr.mute = False
    export_fbx(os.path.join(MINION_DIR, "Shadow_Minion.fbx"), use_nla=True)
    for tr in tracks:
        tr.mute = True
    for clip in MINION_CLIPS:
        act = bpy.data.actions[clip]
        rig.animation_data.action = act
        start, end = (int(round(v)) for v in act.frame_range)
        scene.frame_start, scene.frame_end = start, end
        export_fbx(os.path.join(MINION_DIR, clip + ".fbx"), use_nla=False, objs=[rig, body])
    rig.animation_data.action = None


def main():
    export_witch()
    export_minion()
    print("EXPORT_DONE")


if __name__ == "__main__":
    main()
