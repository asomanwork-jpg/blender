"""Apply the witch animation clips to work/witch.blend and save work/witch_anim.blend.

blender -b --factory-startup -P scripts/animate_witch.py -- [--in work/witch.blend] [--out work/witch_anim.blend]
"""
import os
import sys

import bpy

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from clips_witch import CLIPS
from wanim import build_clip, push_to_nla

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def arg(name, default=None):
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    return argv[argv.index(name) + 1] if name in argv else default


def main():
    src = os.path.join(ROOT, arg("--in", "work/witch.blend"))
    dst = os.path.join(ROOT, arg("--out", "work/witch_anim.blend"))
    bpy.ops.wm.open_mainfile(filepath=src)
    scene = bpy.context.scene
    scene.render.fps = 30
    scene.render.fps_base = 1.0

    rig = bpy.data.objects["Witch_Rig"]
    bpy.context.view_layer.objects.active = rig
    if rig.animation_data is None:
        rig.animation_data_create()
    rig.animation_data.action = None

    for name, spec in CLIPS.items():
        act = build_clip(rig, name, spec["keys"], loop=spec.get("loop", False),
                         staff_lock=spec.get("staff_lock", False))
        push_to_nla(rig, act)
        start, end = act.frame_range
        print("CLIP %-16s frames %3d-%3d  (%.2fs)  loop=%s"
              % (name, start, end, (end - start) / 30.0, spec.get("loop", False)))

    scene.frame_start = 1
    scene.frame_end = 61
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=dst)
    print("SAVED " + dst)


if __name__ == "__main__":
    main()
