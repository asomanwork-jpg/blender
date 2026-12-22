"""Shadow Minion animation clips + runner.

blender -b --factory-startup -P scripts/animate_minion.py -- [--in work/minion.blend]
                                                         [--out work/minion_anim.blend]
"""
import os
import sys

import bpy

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from wanim import build_clip, merge, mirror_pose, push_to_nla

BASE = {}

I_A = {}
I_B = {
    "Hips.loc": (0, 0, -0.03), "Spine": (2, 0, 0), "Head": (-3, 0, 3),
    "UpperArm.R": (2, -6, 0), "UpperArm.L": (2, 6, 0),
    "UpperArm.R": (2, -6, 0), "UpperArm.L": (2, 6, 0),
    "LowerArm.R": (-8, 0, 0), "LowerArm.L": (-8, 0, 0),
}
I_C = {
    "Hips.loc": (0, 0, -0.01), "Spine": (1, 0, 0), "Head": (-1, 0, -3),
    "UpperArm.R": (-1, -3, 0), "UpperArm.L": (-1, 3, 0),
    "LowerArm.R": (-4, 0, 0), "LowerArm.L": (-4, 0, 0),
}
I_D = {
    "Hips.loc": (0, 0, -0.02), "Spine": (1.5, 0, 0), "Head": (-2, 0, 1),
    "UpperArm.R": (1, -5, 0), "UpperArm.L": (1, 5, 0),
    "LowerArm.R": (-6, 0, 0), "LowerArm.L": (-6, 0, 0),
}

W_CONTACT = {
    "Hips": (2, 0, -6), "Hips.loc": (0, 0, -0.04),
    "Spine": (3, 0, 3), "Chest": (2, 0, 3), "Head": (-3, 0, -4),
    "UpperLeg.R": (-22, 0, 3), "LowerLeg.R": (14, 0, 0), "Foot.R": (8, 0, 0),
    "UpperLeg.L": (18, 0, -3), "LowerLeg.L": (20, 0, 0), "Foot.L": (-10, 0, 0),
    "UpperArm.R": (-14, -8, 0), "LowerArm.R": (-10, 0, 0),
    "UpperArm.L": (16, 8, 0), "LowerArm.L": (-14, 0, 0),
}
W_PASS = {
    "Hips": (1, 0, 0), "Hips.loc": (0, 0, -0.01),
    "Spine": (3, 0, 0), "Head": (-3, 0, 0),
    "UpperLeg.R": (-4, 0, 2), "LowerLeg.R": (6, 0, 0), "Foot.R": (2, 0, 0),
    "UpperLeg.L": (2, 0, -2), "LowerLeg.L": (30, 0, 0), "Foot.L": (-4, 0, 0),
    "UpperArm.R": (-2, -6, 0), "LowerArm.R": (-8, 0, 0),
    "UpperArm.L": (2, 6, 0), "LowerArm.L": (-8, 0, 0),
}
W_UP = {
    "Hips": (2, 0, 4), "Hips.loc": (0, 0, -0.05),
    "Spine": (3, 0, -2), "Head": (-3, 0, 3),
    "UpperLeg.R": (10, 0, 2), "LowerLeg.R": (8, 0, 0), "Foot.R": (-12, 0, 0),
    "UpperLeg.L": (-14, 0, -2), "LowerLeg.L": (24, 0, 0), "Foot.L": (4, 0, 0),
    "UpperArm.R": (8, -6, 0), "LowerArm.R": (-6, 0, 0),
    "UpperArm.L": (-10, 6, 0), "LowerArm.L": (-12, 0, 0),
}

R_CONTACT = {
    "Hips": (4, 0, -8), "Hips.loc": (0, 0, -0.08),
    "Spine": (12, 0, 4), "Chest": (6, 0, 4), "Head": (-10, 0, -4),
    "UpperLeg.R": (-30, 0, 3), "LowerLeg.R": (22, 0, 0), "Foot.R": (10, 0, 0),
    "UpperLeg.L": (24, 0, -3), "LowerLeg.L": (40, 0, 0), "Foot.L": (-12, 0, 0),
    "UpperArm.R": (-26, -10, 0), "LowerArm.R": (-26, 0, 0),
    "UpperArm.L": (28, 10, 0), "LowerArm.L": (-30, 0, 0),
}
R_PUSH = {
    "Hips": (5, 0, -2), "Hips.loc": (0, 0, -0.10),
    "Spine": (14, 0, 0), "Chest": (7, 0, 0), "Head": (-11, 0, 0),
    "UpperLeg.R": (16, 0, 3), "LowerLeg.R": (12, 0, 0), "Foot.R": (-16, 0, 0),
    "UpperLeg.L": (-20, 0, -3), "LowerLeg.L": (46, 0, 0), "Foot.L": (6, 0, 0),
    "UpperArm.R": (-10, -10, 0), "LowerArm.R": (-20, 0, 0),
    "UpperArm.L": (12, 10, 0), "LowerArm.L": (-24, 0, 0),
}
R_AIR = {
    "Hips": (3, 0, 4), "Hips.loc": (0, 0, 0.06),
    "Spine": (11, 0, 0), "Chest": (6, 0, 0), "Head": (-9, 0, 0),
    "UpperLeg.R": (26, 0, 3), "LowerLeg.R": (28, 0, 0), "Foot.R": (-8, 0, 0),
    "UpperLeg.L": (-24, 0, -3), "LowerLeg.L": (44, 0, 0), "Foot.L": (6, 0, 0),
    "UpperArm.R": (6, -12, 0), "LowerArm.R": (-18, 0, 0),
    "UpperArm.L": (-8, 12, 0), "LowerArm.L": (-22, 0, 0),
}

A_CROUCH = {
    "Hips": (6, 0, 0), "Hips.loc": (0, 0, -0.14),
    "Spine": (16, 0, 0), "Chest": (8, 0, 0), "Head": (-12, 0, 0),
    "UpperLeg.R": (-26, 0, 4), "UpperLeg.L": (-26, 0, -4),
    "LowerLeg.R": (40, 0, 0), "LowerLeg.L": (40, 0, 0),
    "Foot.R": (-16, 0, 0), "Foot.L": (-16, 0, 0),
    "UpperArm.R": (18, -10, 0), "LowerArm.R": (-18, 0, 0),
    "UpperArm.L": (18, 10, 0), "LowerArm.L": (-18, 0, 0),
}
A_LUNGE = {
    "Hips": (8, 0, 0), "Hips.loc": (0, -0.06, -0.06),
    "Spine": (6, 0, 0), "Chest": (4, 0, 0), "Head": (-2, 0, 0),
    "UpperLeg.R": (-34, 0, 4), "UpperLeg.L": (18, 0, -4),
    "LowerLeg.R": (26, 0, 0), "LowerLeg.L": (18, 0, 0),
    "Foot.R": (10, 0, 0), "Foot.L": (-14, 0, 0),
    "UpperArm.R": (-56, -14, 0), "LowerArm.R": (-24, 0, 0), "Hand.R": (0, 0, 8),
    "UpperArm.L": (-50, 14, 0), "LowerArm.L": (-26, 0, 0), "Hand.L": (0, 0, -8),
}
A_SWIPE = {
    "Hips": (6, 0, 6), "Hips.loc": (0, -0.04, -0.05),
    "Spine": (4, 0, -6), "Chest": (3, 0, -6), "Head": (-2, 0, 8),
    "UpperLeg.R": (-28, 0, 4), "UpperLeg.L": (14, 0, -4),
    "LowerLeg.R": (22, 0, 0), "LowerLeg.L": (16, 0, 0),
    "UpperArm.R": (-30, -26, 0), "LowerArm.R": (-10, 0, 0), "Hand.R": (0, 0, 16),
    "UpperArm.L": (-24, 26, 0), "LowerArm.L": (-12, 0, 0), "Hand.L": (0, 0, -16),
}
A_RECOVER = {
    "Hips": (3, 0, 2), "Hips.loc": (0, 0, -0.04),
    "Spine": (8, 0, 0), "Chest": (4, 0, 0), "Head": (-6, 0, 0),
    "UpperLeg.R": (-12, 0, 2), "UpperLeg.L": (-8, 0, -2),
    "LowerLeg.R": (16, 0, 0), "LowerLeg.L": (12, 0, 0),
    "UpperArm.R": (-6, -6, 0), "LowerArm.R": (-10, 0, 0),
    "UpperArm.L": (-6, 6, 0), "LowerArm.L": (-10, 0, 0),
}

D_HIT = {
    "Hips.loc": (0, 0.04, -0.03), "Hips": (-3, 0, 0),
    "Spine": (-14, 0, 5), "Chest": (-8, 0, 4), "Head": (-10, 0, 8),
    "UpperArm.R": (-14, -20, 0), "UpperArm.L": (-14, 20, 0),
    "LowerArm.R": (-16, 0, 0), "LowerArm.L": (-16, 0, 0),
}
D_BUCKLE = {
    "Hips.loc": (0, 0.02, -0.22), "Hips": (4, 0, 0),
    "Spine": (-6, 0, 2), "Chest": (-4, 0, 2), "Head": (-6, 0, 4),
    "UpperLeg.R": (-24, 0, 5), "UpperLeg.L": (-24, 0, -5),
    "LowerLeg.R": (46, 0, 0), "LowerLeg.L": (46, 0, 0),
    "Foot.R": (-16, 0, 0), "Foot.L": (-16, 0, 0),
    "UpperArm.R": (-8, -16, 0), "UpperArm.L": (-8, 16, 0),
}
D_FALL = {
    "Hips": (-40, 0, 0), "Hips.loc": (0, 0.10, -0.42),
    "Spine": (-4, 0, 2), "Chest": (-2, 0, 0), "Head": (0, 0, 2),
    "UpperLeg.R": (-16, 0, 6), "UpperLeg.L": (-16, 0, -6),
    "LowerLeg.R": (36, 0, 0), "LowerLeg.L": (36, 0, 0),
    "UpperArm.R": (-6, -24, 0), "UpperArm.L": (-6, 24, 0),
}
D_GROUND = {
    "Hips": (-82, 0, 0), "Hips.loc": (0, 0.16, -0.68),
    "Spine": (2, 0, 0), "Chest": (1, 0, 0), "Head": (6, 0, 6),
    "UpperLeg.R": (-8, 0, 8), "UpperLeg.L": (-4, 0, -6),
    "LowerLeg.R": (20, 0, 0), "LowerLeg.L": (12, 0, 0),
    "UpperArm.R": (-2, -30, 0), "UpperArm.L": (-2, 30, 0),
}
D_SETTLE = merge(D_GROUND, {
    "Hips": (-86, 0, 0), "Hips.loc": (0, 0.18, -0.72),
    "Head": (4, 0, 8), "UpperArm.R": (0, -34, 0), "UpperArm.L": (0, 34, 0),
})

CLIPS = {
    "Minion_Idle": dict(loop=True, keys=[(1, I_A), (13, I_B), (25, I_C), (37, I_D), (49, I_A)]),
    "Minion_Walk": dict(loop=True, keys=[
        (1, W_CONTACT), (6, W_PASS), (11, W_UP),
        (16, mirror_pose(W_CONTACT)), (21, mirror_pose(W_PASS)),
        (26, mirror_pose(W_UP)), (31, W_CONTACT)]),
    "Minion_Run": dict(loop=True, keys=[
        (1, R_CONTACT), (4, R_PUSH), (7, R_AIR),
        (10, mirror_pose(R_CONTACT)), (13, mirror_pose(R_PUSH)),
        (16, mirror_pose(R_AIR)), (19, R_CONTACT)]),
    "Minion_Attack": dict(loop=False, keys=[(1, BASE), (6, A_CROUCH), (12, A_LUNGE),
                                           (17, A_SWIPE), (24, A_RECOVER), (30, BASE)]),
    "Minion_Death": dict(loop=False, keys=[(1, BASE), (5, D_HIT), (12, D_BUCKLE), (20, D_FALL),
                                          (28, D_GROUND), (36, D_SETTLE), (44, D_SETTLE)]),
}


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    src = os.path.join(root, argv[argv.index("--in") + 1] if "--in" in argv else "work/minion.blend")
    dst = os.path.join(root, argv[argv.index("--out") + 1] if "--out" in argv else "work/minion_anim.blend")

    bpy.ops.wm.open_mainfile(filepath=src)
    scene = bpy.context.scene
    scene.render.fps = 30
    rig = bpy.data.objects["Minion_Rig"]
    if rig.animation_data is None:
        rig.animation_data_create()
    rig.animation_data.action = None

    def fold_spine(pose):
        """The minion rig has no Spine bone: fold that bend into Chest."""
        p = dict(pose)
        if "Spine" in p:
            sv = p.pop("Spine")
            cv = p.get("Chest", (0.0, 0.0, 0.0))
            p["Chest"] = tuple(a + b for a, b in zip(sv, cv))
        return p

    for name, spec in CLIPS.items():
        keys = [(f, fold_spine(pose)) for f, pose in spec["keys"]]
        act = build_clip(rig, name, keys, loop=spec.get("loop", False))
        push_to_nla(rig, act)
        print("CLIP %-16s frames %s loop=%s" % (name, act.frame_range[:], spec.get("loop", False)))
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=dst)
    print("SAVED " + dst)


if __name__ == "__main__":
    main()
