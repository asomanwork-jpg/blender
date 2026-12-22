"""Key-pose data for the Witch Enemy animation set (30 fps, limited animation style).

Rotations are degrees in world-ish axes; '<bone>.loc' entries are stud offsets.
"""
from wanim import merge, mirror_pose

BASE = {}

# --------------------------------------------------------------------- IDLE (5 poses)
IDLE_A = {}
IDLE_B = {
    "Hips.loc": (0, 0, -0.020),
    "Spine": (1.0, 0, 0), "Chest": (1.3, 0, 0), "Neck": (-0.9, 0, 0),
    "Head": (0, 0, 1.6), "Hat": (1.8, 0, 0.8),
    "UpperArm.L": (-1.6, 1.2, 0), "LowerArm.L": (-2.2, 0, 0),
    "UpperArm.R": (0.8, -0.8, 0), "LowerArm.R": (-1.0, 0, 0),
    "Robe.F": (1.4, 0, 0), "Robe.B": (-1.1, 0, 0),
    "Robe.L": (0, 0, -1.2), "Robe.R": (0, 0, 1.2),
    "Staff": (1.6, 0, 0.6),
}
IDLE_C = {
    "Hips.loc": (0, 0, -0.006),
    "Spine": (0.4, 0, 0), "Chest": (0.5, 0, 0),
    "Head": (0, 0, -1.1), "Hat": (-0.8, 0, -0.6),
    "UpperArm.L": (0.4, 0, 0), "LowerArm.L": (-0.8, 0, 0),
    "UpperArm.R": (-0.4, 0, 0), "LowerArm.R": (0.4, 0, 0),
    "Robe.F": (0.3, 0, 0), "Robe.B": (-0.2, 0, 0),
    "Staff": (-0.8, 0, -0.4),
}
IDLE_D = {
    "Hips.loc": (0, 0, -0.014),
    "Spine": (0.8, 0, 0), "Chest": (1.0, 0, 0), "Neck": (-0.5, 0, 0),
    "Head": (0, 0, 0.5), "Hat": (1.1, 0, 0.3),
    "UpperArm.L": (-0.9, 0.6, 0), "LowerArm.L": (-1.4, 0, 0),
    "UpperArm.R": (0.4, -0.4, 0),
    "Robe.F": (0.9, 0, 0), "Robe.B": (-0.6, 0, 0),
    "Staff": (0.9, 0, 0.3),
}

# --------------------------------------------------------------------- WALK (6 poses)
W_CONTACT = {
    "Hips": (2, 0, -4), "Hips.loc": (0, 0, -0.06),
    "Spine": (1, 0, 2), "Chest": (1, 0, 2), "Neck": (0, 0, -2), "Head": (-1, 0, -2),
    "UpperLeg.R": (-19, 0, 2), "LowerLeg.R": (9, 0, 0), "Foot.R": (4, 0, 0),
    "UpperLeg.L": (15, 0, -2), "LowerLeg.L": (22, 0, 0), "Foot.L": (-13, 0, 0),
    "UpperArm.L": (-15, 4, 0), "LowerArm.L": (-10, 0, 0),
    "UpperArm.R": (3, -2, 0), "LowerArm.R": (-3, 0, 0),
    "Robe.F": (10, 0, 0), "Robe.B": (-7, 0, 0), "Robe.L": (0, 0, -5), "Robe.R": (0, 0, 5),
    "Hat": (1.5, 0, 1),
}
W_PASS = {
    "Hips": (0, 0, 0), "Hips.loc": (0, 0, -0.02),
    "Spine": (2, 0, 0), "Chest": (1, 0, 0), "Head": (-1, 0, 0),
    "UpperLeg.R": (-6, 0, 1), "LowerLeg.R": (6, 0, 0), "Foot.R": (0, 0, 0),
    "UpperLeg.L": (4, 0, -1), "LowerLeg.L": (32, 0, 0), "Foot.L": (-6, 0, 0),
    "UpperArm.L": (-4, 2, 0), "LowerArm.L": (-6, 0, 0),
    "UpperArm.R": (1, -1, 0), "LowerArm.R": (-3, 0, 0),
    "Robe.F": (4, 0, 0), "Robe.B": (-3, 0, 0), "Robe.L": (0, 0, -3), "Robe.R": (0, 0, 3),
    "Hat": (0.5, 0, 0),
}
W_UP = {
    "Hips": (1, 0, 2), "Hips.loc": (0, 0, -0.05),
    "Spine": (2, 0, -1), "Chest": (1, 0, -1), "Head": (-1, 0, 1),
    "UpperLeg.R": (10, 0, 2), "LowerLeg.R": (8, 0, 0), "Foot.R": (-15, 0, 0),
    "UpperLeg.L": (-13, 0, -1), "LowerLeg.L": (24, 0, 0), "Foot.L": (5, 0, 0),
    "UpperArm.L": (6, 2, 0), "LowerArm.L": (-4, 0, 0),
    "UpperArm.R": (-2, -2, 0), "LowerArm.R": (-3, 0, 0),
    "Robe.F": (7, 0, 0), "Robe.B": (-5, 0, 0), "Hat": (2, 0, -1),
}

W_DOWN = {
    "Hips": (3, 0, -3), "Hips.loc": (0, 0, -0.10),
    "Spine": (2, 0, 2), "Chest": (2, 0, 2), "Neck": (-1, 0, -1), "Head": (-2, 0, -2),
    "UpperLeg.R": (-13, 0, 2), "LowerLeg.R": (16, 0, 0), "Foot.R": (-2, 0, 0),
    "UpperLeg.L": (17, 0, -2), "LowerLeg.L": (16, 0, 0), "Foot.L": (-10, 0, 0),
    "UpperArm.L": (-11, 4, 0), "LowerArm.L": (-9, 0, 0),
    "UpperArm.R": (2, -2, 0), "LowerArm.R": (-3, 0, 0),
    "Robe.F": (6, 0, 0), "Robe.B": (-5, 0, 0), "Robe.L": (0, 0, -3), "Robe.R": (0, 0, 3),
    "Hat": (3.0, 0, 0.5),
}
W_LIFT = {
    "Hips": (1, 0, 1), "Hips.loc": (0, 0, -0.01),
    "Spine": (2, 0, -1), "Chest": (1, 0, -1), "Head": (-1, 0, 1),
    "UpperLeg.R": (2, 0, 2), "LowerLeg.R": (4, 0, 0), "Foot.R": (-8, 0, 0),
    "UpperLeg.L": (-8, 0, -1), "LowerLeg.L": (30, 0, 0), "Foot.L": (2, 0, 0),
    "UpperArm.L": (1, 3, 0), "LowerArm.L": (-5, 0, 0),
    "UpperArm.R": (0, -1, 0), "LowerArm.R": (-3, 0, 0),
    "Robe.F": (3, 0, 0), "Robe.B": (-2, 0, 0), "Hat": (-1.0, 0, 0),
}

# --------------------------------------------------------------------- RUN (8 poses)
R_CONTACT = {
    "Hips": (6, 0, -6), "Hips.loc": (0, 0, -0.12),
    "Spine": (10, 0, 3), "Chest": (7, 0, 3), "Neck": (-8, 0, -3), "Head": (-8, 0, -3),
    "UpperLeg.R": (-32, 0, 2), "LowerLeg.R": (18, 0, 0), "Foot.R": (8, 0, 0),
    "UpperLeg.L": (24, 0, -2), "LowerLeg.L": (50, 0, 0), "Foot.L": (-12, 0, 0),
    "UpperArm.L": (-38, 6, 0), "LowerArm.L": (-46, 0, 0),
    "UpperArm.R": (12, -4, 0), "LowerArm.R": (-14, 0, 0),
    "Robe.F": (20, 0, 0), "Robe.B": (-12, 0, 0), "Robe.L": (0, 0, -6), "Robe.R": (0, 0, 6),
    "Hat": (4, 0, 2),
}
R_DOWN = {
    "Hips": (7, 0, -3), "Hips.loc": (0, 0, -0.22),
    "Spine": (11, 0, 1), "Chest": (8, 0, 1), "Neck": (-9, 0, 0), "Head": (-9, 0, 0),
    "UpperLeg.R": (-24, 0, 2), "LowerLeg.R": (34, 0, 0), "Foot.R": (2, 0, 0),
    "UpperLeg.L": (16, 0, -2), "LowerLeg.L": (66, 0, 0), "Foot.L": (-8, 0, 0),
    "UpperArm.L": (-24, 6, 0), "LowerArm.L": (-40, 0, 0),
    "UpperArm.R": (7, -4, 0), "LowerArm.R": (-12, 0, 0),
    "Robe.F": (15, 0, 0), "Robe.B": (-10, 0, 0), "Robe.L": (0, 0, -5), "Robe.R": (0, 0, 5),
    "Hat": (10, 0, 1),
}
R_PUSH = {
    "Hips": (5, 0, -1), "Hips.loc": (0, 0, -0.04),
    "Spine": (12, 0, 0), "Chest": (8, 0, 0), "Neck": (-9, 0, 0), "Head": (-8, 0, 0),
    "UpperLeg.R": (18, 0, 2), "LowerLeg.R": (10, 0, 0), "Foot.R": (-22, 0, 0),
    "UpperLeg.L": (-26, 0, -1), "LowerLeg.L": (48, 0, 0), "Foot.L": (4, 0, 0),
    "UpperArm.L": (-12, 6, 0), "LowerArm.L": (-34, 0, 0),
    "UpperArm.R": (3, -4, 0), "LowerArm.R": (-10, 0, 0),
    "Robe.F": (16, 0, 0), "Robe.B": (-10, 0, 0), "Hat": (2, 0, -1),
}
R_FLIGHT = {
    "Hips": (4, 0, 3), "Hips.loc": (0, 0, 0.10),
    "Spine": (9, 0, 0), "Chest": (6, 0, 0), "Neck": (-7, 0, 0), "Head": (-7, 0, 0),
    "UpperLeg.R": (28, 0, 2), "LowerLeg.R": (28, 0, 0), "Foot.R": (-8, 0, 0),
    "UpperLeg.L": (-28, 0, -1), "LowerLeg.L": (54, 0, 0), "Foot.L": (6, 0, 0),
    "UpperArm.L": (10, 8, 0), "LowerArm.L": (-30, 0, 0),
    "UpperArm.R": (-8, -6, 0), "LowerArm.R": (-18, 0, 0),
    "Robe.F": (12, 0, 0), "Robe.B": (-9, 0, 0), "Robe.L": (0, 0, -6), "Robe.R": (0, 0, 6),
    "Hat": (-2, 0, 0),
}

# --------------------------------------------------------------------- JUMP
J_CROUCH = {
    "Hips": (8, 0, 0), "Hips.loc": (0, 0, -0.34),
    "Spine": (14, 0, 0), "Chest": (8, 0, 0), "Neck": (-10, 0, 0), "Head": (-8, 0, 0),
    "UpperLeg.R": (-40, 0, 2), "UpperLeg.L": (-40, 0, -2),
    "LowerLeg.R": (62, 0, 0), "LowerLeg.L": (62, 0, 0),
    "Foot.R": (-26, 0, 0), "Foot.L": (-26, 0, 0),
    "UpperArm.R": (12, -6, 0), "LowerArm.R": (-10, 0, 0),
    "UpperArm.L": (22, 8, 0), "LowerArm.L": (-16, 0, 0),
    "Robe.F": (-6, 0, 0), "Robe.B": (4, 0, 0), "Hat": (-4, 0, 0),
}
J_LAUNCH = {
    "Hips": (-2, 0, 0), "Hips.loc": (0, 0, 0.16),
    "Spine": (-2, 0, 0), "Chest": (-2, 0, 0), "Neck": (2, 0, 0), "Head": (2, 0, 0),
    "UpperLeg.R": (6, 0, 2), "UpperLeg.L": (6, 0, -2),
    "LowerLeg.R": (6, 0, 0), "LowerLeg.L": (6, 0, 0),
    "Foot.R": (26, 0, 0), "Foot.L": (26, 0, 0),
    "UpperArm.R": (-14, -8, 0), "LowerArm.R": (-8, 0, 0),
    "UpperArm.L": (-36, 10, 0), "LowerArm.L": (-10, 0, 0),
    "Robe.F": (10, 0, 0), "Robe.B": (-8, 0, 0), "Hat": (6, 0, 0),
}
J_RISE = {
    "Hips": (0, 0, 0), "Hips.loc": (0, 0, 0.44),
    "Spine": (2, 0, 0), "Chest": (1, 0, 0), "Neck": (0, 0, 0), "Head": (0, 0, 0),
    "UpperLeg.R": (-14, 0, 3), "UpperLeg.L": (-14, 0, -3),
    "LowerLeg.R": (34, 0, 0), "LowerLeg.L": (34, 0, 0),
    "Foot.R": (14, 0, 0), "Foot.L": (14, 0, 0),
    "UpperArm.R": (-10, -14, 0), "LowerArm.R": (-14, 0, 0),
    "UpperArm.L": (-20, 16, 0), "LowerArm.L": (-18, 0, 0),
    "Robe.F": (14, 0, 0), "Robe.B": (-10, 0, 0), "Hat": (8, 0, 0),
}
J_APEX = {
    "Hips": (2, 0, 0), "Hips.loc": (0, 0, 0.52),
    "Spine": (4, 0, 0), "Chest": (2, 0, 0),
    "UpperLeg.R": (-20, 0, 4), "UpperLeg.L": (-4, 0, -4),
    "LowerLeg.R": (40, 0, 0), "LowerLeg.L": (20, 0, 0),
    "Foot.R": (10, 0, 0), "Foot.L": (6, 0, 0),
    "UpperArm.R": (-4, -20, 0), "LowerArm.R": (-12, 0, 0),
    "UpperArm.L": (-6, 24, 0), "LowerArm.L": (-14, 0, 0),
    "Robe.F": (12, 0, 0), "Robe.B": (-9, 0, 0), "Hat": (5, 0, 0),
}
J_FALL = {
    "Hips": (4, 0, 0), "Hips.loc": (0, 0, 0.30),
    "Spine": (6, 0, 0), "Chest": (3, 0, 0), "Neck": (-2, 0, 0), "Head": (-2, 0, 0),
    "UpperLeg.R": (-6, 0, 5), "UpperLeg.L": (-6, 0, -5),
    "LowerLeg.R": (16, 0, 0), "LowerLeg.L": (16, 0, 0),
    "Foot.R": (-8, 0, 0), "Foot.L": (-8, 0, 0),
    "UpperArm.R": (2, -14, 0), "LowerArm.R": (-8, 0, 0),
    "UpperArm.L": (4, 18, 0), "LowerArm.L": (-10, 0, 0),
    "Robe.F": (-8, 0, 0), "Robe.B": (6, 0, 0), "Hat": (-4, 0, 0),
}
J_LAND = {
    "Hips": (6, 0, 0), "Hips.loc": (0, 0, -0.30),
    "Spine": (16, 0, 0), "Chest": (8, 0, 0), "Neck": (-12, 0, 0), "Head": (-8, 0, 0),
    "UpperLeg.R": (-38, 0, 3), "UpperLeg.L": (-38, 0, -3),
    "LowerLeg.R": (58, 0, 0), "LowerLeg.L": (58, 0, 0),
    "Foot.R": (-24, 0, 0), "Foot.L": (-24, 0, 0),
    "UpperArm.R": (8, -12, 0), "LowerArm.R": (-12, 0, 0),
    "UpperArm.L": (14, 16, 0), "LowerArm.L": (-18, 0, 0),
    "Robe.F": (-10, 0, 0), "Robe.B": (8, 0, 0), "Hat": (-6, 0, 0),
}
J_RECOVER = {
    "Hips": (2, 0, 0), "Hips.loc": (0, 0, -0.08),
    "Spine": (5, 0, 0), "Chest": (2, 0, 0), "Neck": (-3, 0, 0),
    "UpperLeg.R": (-12, 0, 2), "UpperLeg.L": (-12, 0, -2),
    "LowerLeg.R": (18, 0, 0), "LowerLeg.L": (18, 0, 0),
    "Foot.R": (-6, 0, 0), "Foot.L": (-6, 0, 0),
    "UpperArm.R": (4, -6, 0), "UpperArm.L": (4, 6, 0),
    "Robe.F": (3, 0, 0), "Robe.B": (-2, 0, 0), "Hat": (-2, 0, 0),
}

# --------------------------------------------------------------------- FALL (loop)
F_A = {
    "Hips": (-2, 0, 0), "Hips.loc": (0, 0, 0.08),
    "Spine": (-6, 0, 0), "Chest": (-3, 0, 0), "Neck": (4, 0, 0), "Head": (2, 0, 0),
    "UpperLeg.R": (-16, 0, 6), "LowerLeg.R": (28, 0, 0), "Foot.R": (12, 0, 0),
    "UpperLeg.L": (10, 0, -6), "LowerLeg.L": (18, 0, 0), "Foot.L": (10, 0, 0),
    "UpperArm.R": (-8, -30, 0), "LowerArm.R": (-20, 0, 0),
    "UpperArm.L": (-8, 30, 0), "LowerArm.L": (-20, 0, 0),
    "Robe.F": (-10, 0, 0), "Robe.B": (8, 0, 0), "Robe.L": (0, 0, 6), "Robe.R": (0, 0, -6),
    "Hat": (-6, 0, 0), "Staff": (4, 0, 0),
}
F_B = {
    "Hips": (0, 0, 0), "Hips.loc": (0, 0, 0.04),
    "Spine": (-4, 0, 0), "Chest": (-2, 0, 0), "Neck": (3, 0, 0), "Head": (3, 0, 0),
    "UpperLeg.R": (-10, 0, 7), "LowerLeg.R": (22, 0, 0), "Foot.R": (8, 0, 0),
    "UpperLeg.L": (6, 0, -7), "LowerLeg.L": (24, 0, 0), "Foot.L": (12, 0, 0),
    "UpperArm.R": (-4, -34, 0), "LowerArm.R": (-16, 0, 0),
    "UpperArm.L": (-4, 34, 0), "LowerArm.L": (-16, 0, 0),
    "Robe.F": (-13, 0, 0), "Robe.B": (10, 0, 0), "Robe.L": (0, 0, 8), "Robe.R": (0, 0, -8),
    "Hat": (-8, 0, 0), "Staff": (2, 0, 0),
}


# --------------------------------------------------------------------- SUMMON (9 poses)
S_STANCE = {
    "Hips.loc": (0, 0, -0.10), "Spine": (4, 0, 0), "Chest": (2, 0, 0),
    "Neck": (-4, 0, 0), "Head": (-4, 0, 0),
    "UpperLeg.R": (-8, 0, 7), "UpperLeg.L": (-8, 0, -7),
    "LowerLeg.R": (12, 0, 0), "LowerLeg.L": (12, 0, 0),
    "Foot.R": (-5, 0, 0), "Foot.L": (-5, 0, 0),
    "Robe.F": (2, 0, 0), "Robe.B": (-2, 0, 0), "Hat": (-2, 0, 0),
}
S_RAISE = {
    "Hips.loc": (0, 0, -0.10), "Spine": (2, 0, -3), "Chest": (1, 0, -3),
    "Neck": (-6, 0, 1), "Head": (-6, 0, 2),
    "UpperLeg.R": (-8, 0, 7), "UpperLeg.L": (-8, 0, -7),
    "LowerLeg.R": (12, 0, 0), "LowerLeg.L": (12, 0, 0),
    "Foot.R": (-5, 0, 0), "Foot.L": (-5, 0, 0),
    "UpperArm.R": (-72, -10, 0), "LowerArm.R": (-26, 0, 0), "Hand.R": (0, 0, -6),
    "UpperArm.L": (6, 8, 0), "LowerArm.L": (-8, 0, 0),
    "Robe.F": (-4, 0, 0), "Robe.B": (3, 0, 0), "Hat": (-4, 0, 0), "Staff": (-6, 0, 0),
}
S_POINT = {
    "Hips.loc": (0, 0, -0.08), "Spine": (-2, 0, -2), "Chest": (-1, 0, -2),
    "Neck": (-8, 0, 0), "Head": (-8, 0, 0),
    "UpperLeg.R": (-6, 0, 7), "UpperLeg.L": (-6, 0, -7),
    "LowerLeg.R": (10, 0, 0), "LowerLeg.L": (10, 0, 0),
    "UpperArm.R": (-104, -6, 0), "LowerArm.R": (-14, 0, 0), "Hand.R": (0, 0, -4),
    "UpperArm.L": (10, 10, 0), "LowerArm.L": (-6, 0, 0),
    "Robe.F": (-6, 0, 0), "Robe.B": (4, 0, 0), "Hat": (-8, 0, 0), "Staff": (-4, 0, 0),
}
S_EXTEND = {
    "Hips.loc": (0, 0, -0.08), "Spine": (-2, 0, -2), "Chest": (-1, 0, -2),
    "Neck": (-8, 0, 0), "Head": (-8, 0, 0),
    "UpperLeg.R": (-6, 0, 7), "UpperLeg.L": (-6, 0, -7),
    "LowerLeg.R": (10, 0, 0), "LowerLeg.L": (10, 0, 0),
    "UpperArm.R": (-104, -6, 0), "LowerArm.R": (-14, 0, 0), "Hand.R": (0, 0, -4),
    "UpperArm.L": (-64, 16, 0), "LowerArm.L": (-18, 0, 0), "Hand.L": (0, 0, 10),
    "Robe.F": (-6, 0, 0), "Robe.B": (4, 0, 0), "Hat": (-8, 0, 0), "Staff": (-4, 0, 0),
}
S_HOLD = {
    "Hips.loc": (0, 0, -0.06), "Spine": (2, 0, -4), "Chest": (2, 0, -4),
    "Neck": (-8, 0, 2), "Head": (-6, 0, 4),
    "UpperLeg.R": (-6, 0, 7), "UpperLeg.L": (-6, 0, -7),
    "LowerLeg.R": (10, 0, 0), "LowerLeg.L": (10, 0, 0),
    "UpperArm.R": (-96, -12, 0), "LowerArm.R": (-24, 0, 0), "Hand.R": (0, 0, -8),
    "UpperArm.L": (-58, 22, 0), "LowerArm.L": (-26, 0, 0), "Hand.L": (0, 0, 12),
    "Robe.F": (-6, 0, 0), "Robe.B": (4, 0, 0), "Robe.L": (0, 0, 4), "Robe.R": (0, 0, -4),
    "Hat": (-6, 0, 2), "Staff": (2, 0, 0),
}
S_HOLD2 = merge(S_HOLD, {
    "Hips.loc": (0, 0, -0.045), "Spine": (3, 0, -5), "Chest": (3, 0, -5),
    "Head": (-7, 0, 5), "Hat": (-9, 0, 3), "Staff": (5, 0, 1),
    "Robe.L": (0, 0, 6), "Robe.R": (0, 0, -6), "Robe.F": (-8, 0, 0),
})
S_LOWER = {
    "Hips.loc": (0, 0, -0.10), "Spine": (3, 0, -1), "Chest": (2, 0, -1),
    "Neck": (-4, 0, 0), "Head": (-3, 0, 0),
    "UpperLeg.R": (-8, 0, 7), "UpperLeg.L": (-8, 0, -7),
    "LowerLeg.R": (12, 0, 0), "LowerLeg.L": (12, 0, 0),
    "UpperArm.R": (-30, -4, 0), "LowerArm.R": (-12, 0, 0),
    "UpperArm.L": (-16, 10, 0), "LowerArm.L": (-10, 0, 0),
    "Robe.F": (-2, 0, 0), "Hat": (-2, 0, 0), "Staff": (-2, 0, 0),
}

# --------------------------------------------------------------------- THROW ORB (8 poses)
T_WIND = {
    "Hips.loc": (0, 0, -0.04), "Spine": (-6, 0, 4), "Chest": (-4, 0, 4),
    "Neck": (2, 0, -3), "Head": (0, 0, -6),
    "UpperArm.R": (30, -10, 0), "LowerArm.R": (-26, 0, 0),
    "UpperArm.L": (8, 6, 0), "LowerArm.L": (-10, 0, 0),
    "Robe.F": (-5, 0, 0), "Robe.B": (4, 0, 0), "Hat": (-5, 0, 3),
}
T_RAISE = {
    "Hips.loc": (0, 0, -0.03), "Spine": (-2, 0, 2), "Chest": (-1, 0, 2),
    "Neck": (-2, 0, -1), "Head": (-2, 0, -2),
    "UpperArm.R": (-58, -12, 0), "LowerArm.R": (-34, 0, 0), "Hand.R": (0, 0, -5),
    "UpperArm.L": (2, 8, 0), "LowerArm.L": (-8, 0, 0),
    "Robe.F": (-3, 0, 0), "Hat": (-4, 0, 1), "Staff": (-6, 0, 0),
}
T_AIM = {
    "Hips.loc": (0, 0, -0.03), "Hips": (2, 0, -2), "Spine": (4, 0, -2),
    "Chest": (4, 0, -2), "Neck": (2, 0, 0), "Head": (4, 0, -2),
    "UpperArm.R": (-84, -8, 0), "LowerArm.R": (-20, 0, 0), "Hand.R": (0, 0, -3),
    "UpperArm.L": (-6, 12, 0), "LowerArm.L": (-14, 0, 0),
    "UpperLeg.R": (-4, 0, 5), "UpperLeg.L": (-4, 0, -5),
    "LowerLeg.R": (6, 0, 0), "LowerLeg.L": (6, 0, 0),
    "Robe.F": (2, 0, 0), "Hat": (2, 0, 0), "Staff": (-2, 0, 0),
}
T_CHARGE = {
    "Hips.loc": (0, 0, -0.05), "Hips": (1, 0, -3), "Spine": (-2, 0, -1),
    "Chest": (-1, 0, -1), "Neck": (0, 0, 0), "Head": (2, 0, -1),
    "UpperArm.R": (-72, -6, 0), "LowerArm.R": (-28, 0, 0), "Hand.R": (0, 0, -6),
    "UpperArm.L": (-2, 10, 0), "LowerArm.L": (-12, 0, 0),
    "UpperLeg.R": (-4, 0, 5), "UpperLeg.L": (-4, 0, -5),
    "Robe.F": (-2, 0, 0), "Hat": (-2, 0, 0), "Staff": (4, 0, 0),
}
T_THRUST = {
    "Hips.loc": (0, 0, -0.06), "Hips": (4, 0, 2), "Spine": (14, 0, 2),
    "Chest": (10, 0, 2), "Neck": (-10, 0, 0), "Head": (-6, 0, 0),
    "UpperArm.R": (-56, -16, 0), "LowerArm.R": (-6, 0, 0), "Hand.R": (0, 0, 4),
    "UpperArm.L": (-16, 16, 0), "LowerArm.L": (-8, 0, 0),
    "UpperLeg.R": (-10, 0, 5), "UpperLeg.L": (4, 0, -5),
    "LowerLeg.R": (14, 0, 0), "LowerLeg.L": (10, 0, 0),
    "Robe.F": (10, 0, 0), "Robe.B": (-6, 0, 0), "Hat": (5, 0, 0), "Staff": (6, 0, 0),
}
T_RECOIL = {
    "Hips.loc": (0, 0, -0.04), "Hips": (0, 0, 0), "Spine": (-6, 0, 0),
    "Chest": (-4, 0, 0), "Neck": (2, 0, 0), "Head": (0, 0, 0),
    "UpperArm.R": (-26, -4, 0), "LowerArm.R": (-14, 0, 0),
    "UpperArm.L": (-6, 10, 0), "LowerArm.L": (-12, 0, 0),
    "Robe.F": (-4, 0, 0), "Robe.B": (3, 0, 0), "Hat": (-5, 0, 0), "Staff": (-4, 0, 0),
}
T_RECOVER = {
    "Hips.loc": (0, 0, -0.02), "Spine": (2, 0, 0), "Chest": (1, 0, 0),
    "UpperArm.R": (-8, -2, 0), "LowerArm.R": (-6, 0, 0),
    "UpperArm.L": (-2, 4, 0), "Robe.F": (1, 0, 0), "Hat": (-1, 0, 0),
}


# --------------------------------------------------------------------- POUNCE (10 poses)
P_CROUCH = {
    "Hips": (8, 0, 0), "Hips.loc": (0, 0, -0.30),
    "Spine": (18, 0, 0), "Chest": (8, 0, 0), "Neck": (-14, 0, 0), "Head": (-10, 0, 0),
    "UpperLeg.R": (-34, 0, 3), "UpperLeg.L": (-34, 0, -3),
    "LowerLeg.R": (56, 0, 0), "LowerLeg.L": (56, 0, 0),
    "Foot.R": (-22, 0, 0), "Foot.L": (-22, 0, 0),
    "UpperArm.R": (16, -8, 0), "LowerArm.R": (-14, 0, 0),
    "UpperArm.L": (16, 8, 0), "LowerArm.L": (-14, 0, 0),
    "Robe.F": (-8, 0, 0), "Robe.B": (6, 0, 0), "Hat": (-4, 0, 0),
}
P_COIL = {
    "Hips": (10, 0, 0), "Hips.loc": (0, 0, -0.42),
    "Spine": (20, 0, -3), "Chest": (10, 0, -3), "Neck": (-16, 0, 0), "Head": (-10, 0, 2),
    "UpperLeg.R": (-44, 0, 3), "UpperLeg.L": (-44, 0, -3),
    "LowerLeg.R": (70, 0, 0), "LowerLeg.L": (70, 0, 0),
    "Foot.R": (-26, 0, 0), "Foot.L": (-26, 0, 0),
    "UpperArm.R": (14, -16, 0), "LowerArm.R": (-40, 0, 0), "Hand.R": (0, 0, -8),
    "UpperArm.L": (18, 10, 0), "LowerArm.L": (-20, 0, 0),
    "Robe.F": (-12, 0, 0), "Robe.B": (8, 0, 0), "Hat": (-6, 0, 0), "Staff": (14, 0, 0),
}
P_LAUNCH = {
    "Hips": (2, 0, 0), "Hips.loc": (0, 0, 0.10),
    "Spine": (6, 0, 0), "Chest": (3, 0, 0), "Neck": (-4, 0, 0), "Head": (-4, 0, 0),
    "UpperLeg.R": (2, 0, 3), "UpperLeg.L": (2, 0, -3),
    "LowerLeg.R": (8, 0, 0), "LowerLeg.L": (8, 0, 0),
    "Foot.R": (24, 0, 0), "Foot.L": (24, 0, 0),
    "UpperArm.R": (-22, -12, 0), "LowerArm.R": (-16, 0, 0),
    "UpperArm.L": (-30, 14, 0), "LowerArm.L": (-16, 0, 0),
    "Robe.F": (12, 0, 0), "Robe.B": (-8, 0, 0), "Hat": (7, 0, 0), "Staff": (-8, 0, 0),
}
P_AIR = {
    "Hips": (4, 0, 0), "Hips.loc": (0, 0, 0.40),
    "Spine": (12, 0, 0), "Chest": (6, 0, 0), "Neck": (-8, 0, 0), "Head": (-6, 0, 0),
    "UpperLeg.R": (-26, 0, 4), "UpperLeg.L": (16, 0, -4),
    "LowerLeg.R": (36, 0, 0), "LowerLeg.L": (24, 0, 0),
    "Foot.R": (16, 0, 0), "Foot.L": (10, 0, 0),
    "UpperArm.R": (-18, -18, 0), "LowerArm.R": (-18, 0, 0),
    "UpperArm.L": (-24, 24, 0), "LowerArm.L": (-22, 0, 0),
    "Robe.F": (16, 0, 0), "Robe.B": (-12, 0, 0), "Robe.L": (0, 0, 6), "Robe.R": (0, 0, -6),
    "Hat": (10, 0, 0), "Staff": (-6, 0, 0),
}
P_ATTACK = {
    "Hips": (6, 0, 0), "Hips.loc": (0, 0, 0.30),
    "Spine": (16, 0, -2), "Chest": (10, 0, -2), "Neck": (-12, 0, 0), "Head": (-10, 0, 2),
    "UpperLeg.R": (-30, 0, 4), "UpperLeg.L": (20, 0, -4),
    "LowerLeg.R": (44, 0, 0), "LowerLeg.L": (20, 0, 0),
    "Foot.R": (14, 0, 0), "Foot.L": (6, 0, 0),
    "UpperArm.R": (-66, -18, 0), "LowerArm.R": (-10, 0, 0), "Hand.R": (0, 0, 6),
    "UpperArm.L": (-30, 26, 0), "LowerArm.L": (-20, 0, 0),
    "Robe.F": (18, 0, 0), "Robe.B": (-14, 0, 0), "Hat": (12, 0, 0), "Staff": (-10, 0, 0),
}
P_DESCEND = {
    "Hips": (4, 0, 0), "Hips.loc": (0, 0, 0.14),
    "Spine": (6, 0, 0), "Chest": (3, 0, 0), "Neck": (-4, 0, 0), "Head": (-2, 0, 0),
    "UpperLeg.R": (-16, 0, 5), "UpperLeg.L": (-16, 0, -5),
    "LowerLeg.R": (30, 0, 0), "LowerLeg.L": (30, 0, 0),
    "Foot.R": (-10, 0, 0), "Foot.L": (-10, 0, 0),
    "UpperArm.R": (-10, -16, 0), "LowerArm.R": (-12, 0, 0),
    "UpperArm.L": (-14, 20, 0), "LowerArm.L": (-16, 0, 0),
    "Robe.F": (-6, 0, 0), "Robe.B": (5, 0, 0), "Hat": (-4, 0, 0), "Staff": (4, 0, 0),
}
P_LAND = {
    "Hips": (6, 0, 0), "Hips.loc": (0, 0, -0.34),
    "Spine": (18, 0, 0), "Chest": (8, 0, 0), "Neck": (-14, 0, 0), "Head": (-8, 0, 0),
    "UpperLeg.R": (-40, 0, 3), "UpperLeg.L": (-40, 0, -3),
    "LowerLeg.R": (62, 0, 0), "LowerLeg.L": (62, 0, 0),
    "Foot.R": (-24, 0, 0), "Foot.L": (-24, 0, 0),
    "UpperArm.R": (-6, -14, 0), "LowerArm.R": (-12, 0, 0),
    "UpperArm.L": (-10, 18, 0), "LowerArm.L": (-16, 0, 0),
    "Robe.F": (-10, 0, 0), "Robe.B": (8, 0, 0), "Hat": (-6, 0, 0), "Staff": (8, 0, 0),
}
P_STAND = {
    "Hips": (2, 0, 0), "Hips.loc": (0, 0, -0.10),
    "Spine": (6, 0, 0), "Chest": (2, 0, 0), "Neck": (-4, 0, 0),
    "UpperLeg.R": (-10, 0, 2), "UpperLeg.L": (-10, 0, -2),
    "LowerLeg.R": (14, 0, 0), "LowerLeg.L": (14, 0, 0),
    "Foot.R": (-4, 0, 0), "Foot.L": (-4, 0, 0),
    "UpperArm.R": (-2, -6, 0), "UpperArm.L": (-2, 6, 0),
    "Robe.F": (-3, 0, 0), "Robe.B": (2, 0, 0), "Hat": (-2, 0, 0),
}

# --------------------------------------------------------------------- HIT (4 poses)
H_DEFLECT = {
    "Hips.loc": (0, 0.06, -0.04), "Hips": (-2, 0, 0),
    "Spine": (-16, 0, 4), "Chest": (-8, 0, 4), "Neck": (-6, 0, 0), "Head": (-8, 0, 6),
    "UpperArm.L": (-14, 10, 0), "LowerArm.L": (-24, 0, 0), "Hand.L": (0, 0, 8),
    "UpperArm.R": (10, -6, 0), "LowerArm.R": (-8, 0, 0),
    "UpperLeg.R": (6, 0, 3), "UpperLeg.L": (2, 0, -3),
    "Robe.F": (-9, 0, 0), "Robe.B": (7, 0, 0), "Hat": (-8, 0, 4), "Staff": (6, 0, 0),
}
H_STAGGER = {
    "Hips.loc": (0, 0.03, -0.06), "Hips": (-1, 0, 0),
    "Spine": (-8, 0, -2), "Chest": (-4, 0, -2), "Neck": (-2, 0, 0), "Head": (0, 0, -4),
    "UpperArm.L": (-6, 4, 0), "LowerArm.L": (-14, 0, 0),
    "UpperArm.R": (6, -4, 0), "LowerArm.R": (-6, 0, 0),
    "UpperLeg.R": (8, 0, 2), "UpperLeg.L": (-4, 0, -2), "LowerLeg.R": (10, 0, 0),
    "Robe.F": (-4, 0, 0), "Robe.B": (3, 0, 0), "Hat": (-3, 0, -2), "Staff": (2, 0, 0),
}
H_RECOVER = {
    "Hips.loc": (0, 0.01, -0.02), "Spine": (3, 0, 0), "Chest": (1, 0, 0),
    "Head": (-2, 0, 0), "UpperArm.L": (-2, 2, 0), "Robe.F": (1, 0, 0), "Hat": (-1, 0, 0),
}

# --------------------------------------------------------------------- DEATH (8 poses)
DE_HIT = {
    "Hips.loc": (0, 0.06, -0.04), "Hips": (-2, 0, 0),
    "Spine": (-18, 0, 6), "Chest": (-8, 0, 4), "Neck": (-6, 0, 0), "Head": (-10, 0, 8),
    "UpperArm.L": (-18, 16, 0), "LowerArm.L": (-26, 0, 0),
    "UpperArm.R": (12, -8, 0), "LowerArm.R": (-8, 0, 0),
    "Robe.F": (-10, 0, 0), "Robe.B": (8, 0, 0), "Hat": (-10, 0, 6), "Staff": (8, 0, 0),
}
DE_BUCKLE = {
    "Hips.loc": (0, 0.02, -0.55), "Hips": (4, 0, 0),
    "Spine": (18, 0, 2), "Chest": (8, 0, 0), "Neck": (-14, 0, 0), "Head": (-6, 0, 2),
    "UpperLeg.R": (-42, 0, 4), "UpperLeg.L": (-42, 0, -4),
    "LowerLeg.R": (68, 0, 0), "LowerLeg.L": (68, 0, 0),
    "Foot.R": (-28, 0, 0), "Foot.L": (-28, 0, 0),
    "UpperArm.L": (-8, 14, 0), "LowerArm.L": (-14, 0, 0),
    "UpperArm.R": (16, -10, 0), "LowerArm.R": (-10, 0, 0),
    "Robe.F": (-6, 0, 0), "Robe.B": (5, 0, 0), "Hat": (-4, 0, 0), "Staff": (14, 0, 0),
}
DE_TILT = {
    "Hips": (-32, 0, 0), "Hips.loc": (0, 0.10, -0.85),
    "Spine": (12, 0, 4), "Chest": (6, 0, 2), "Neck": (-10, 0, 0), "Head": (-4, 0, 0),
    "UpperLeg.R": (-30, 0, 5), "UpperLeg.L": (-30, 0, -5),
    "LowerLeg.R": (54, 0, 0), "LowerLeg.L": (54, 0, 0),
    "Foot.R": (-20, 0, 0), "Foot.L": (-20, 0, 0),
    "UpperArm.L": (-26, 20, 0), "LowerArm.L": (-18, 0, 0),
    "UpperArm.R": (-8, -14, 0), "LowerArm.R": (-14, 0, 0),
    "Robe.F": (10, 0, 0), "Robe.B": (-8, 0, 0), "Hat": (-14, 0, 0), "Staff": (24, 0, 0),
}
DE_DOWN = {
    "Hips": (-68, 0, 0), "Hips.loc": (0, 0.26, -1.35),
    "Spine": (8, 0, 2), "Chest": (4, 0, 0), "Neck": (0, 0, 0), "Head": (2, 0, 2),
    "UpperLeg.R": (-20, 0, 6), "UpperLeg.L": (-20, 0, -6),
    "LowerLeg.R": (40, 0, 0), "LowerLeg.L": (40, 0, 0),
    "Foot.R": (-10, 0, 0), "Foot.L": (-10, 0, 0),
    "UpperArm.L": (-18, 26, 0), "LowerArm.L": (-12, 0, 0),
    "UpperArm.R": (-6, -20, 0), "LowerArm.R": (-10, 0, 0),
    "Robe.F": (14, 0, 0), "Robe.B": (-10, 0, 0), "Hat": (-18, 0, 0), "Staff": (40, 0, 0),
}
DE_GROUND = {
    "Hips": (-86, 0, 0), "Hips.loc": (0, 0.34, -1.72),
    "Spine": (2, 0, 0), "Chest": (1, 0, 0), "Neck": (8, 0, 0), "Head": (6, 0, 6),
    "UpperLeg.R": (-12, 0, 6), "UpperLeg.L": (-6, 0, -4),
    "LowerLeg.R": (26, 0, 0), "LowerLeg.L": (14, 0, 0),
    "Foot.R": (0, 0, 0), "Foot.L": (0, 0, 0),
    "UpperArm.L": (-10, 34, 0), "LowerArm.L": (-6, 0, 0),
    "UpperArm.R": (-6, -28, 0), "LowerArm.R": (-6, 0, 0),
    "Robe.F": (16, 0, 0), "Robe.B": (-12, 0, 0), "Robe.L": (0, 0, 8), "Robe.R": (0, 0, -8),
    "Hat": (-20, 0, 0), "Staff": (58, 0, 0),
}
DE_SETTLE = merge(DE_GROUND, {
    "Hips": (-88, 0, 0), "Hips.loc": (0, 0.36, -1.76),
    "Head": (4, 0, 8), "Hat": (-24, 0, 2), "Staff": (74, 0, 0),
    "UpperArm.L": (-6, 38, 0), "UpperArm.R": (-2, -32, 0),
})
DE_DROP = merge(DE_SETTLE, {
    "Staff": (88, 0, 0), "Hand.R": (-14, 0, 0), "Hat": (-26, 0, 3),
})

STAFF_CARRY_WALK = {"UpperArm.R": (3, -2, 0), "LowerArm.R": (-3, 0, 0), "Hand.R": (0, 0, 0)}
STAFF_CARRY_RUN = {"UpperArm.R": (12, -4, 0), "LowerArm.R": (-14, 0, 0), "Hand.R": (0, 0, 0)}


def mirror_keep_staff(pose, carry):
    p = mirror_pose(pose)
    p.update(carry)
    return p


def wt(pose, tilt):
    """Attach a world-space staff orientation to a pose (staff-lock solver)."""
    p = dict(pose)
    p["Staff.world"] = tilt
    return p


CLIPS = {
    "Witch_Idle": dict(loop=True, staff_lock=True, keys=[
        (1, wt(IDLE_A, (0.0, 0.0, 0.0))), (16, wt(IDLE_B, (1.6, -0.8, 0.0))),
        (31, wt(IDLE_C, (-0.9, 0.6, 0.0))), (46, wt(IDLE_D, (0.8, -0.4, 0.0))),
        (61, wt(IDLE_A, (0.0, 0.0, 0.0)))]),
    "Witch_Walk": dict(loop=True, staff_lock=True, keys=[
        (1, wt(W_CONTACT, (2.5, -1.5, 0))), (5, wt(W_DOWN, (1.6, -1.0, 0))),
        (9, wt(W_PASS, (0.5, -0.5, 0))), (13, wt(W_UP, (1.5, -1.0, 0))),
        (17, wt(mirror_keep_staff(W_CONTACT, STAFF_CARRY_WALK), (2.0, -1.2, 0))),
        (21, wt(mirror_keep_staff(W_DOWN, STAFF_CARRY_WALK), (1.4, -0.9, 0))),
        (25, wt(mirror_keep_staff(W_PASS, STAFF_CARRY_WALK), (0.4, -0.4, 0))),
        (29, wt(mirror_keep_staff(W_UP, STAFF_CARRY_WALK), (1.2, -0.8, 0))),
        (33, wt(W_CONTACT, (2.5, -1.5, 0)))]),
    "Witch_Run": dict(loop=True, staff_lock=True, keys=[
        (1, wt(R_CONTACT, (7.0, -4.0, 0))), (4, wt(R_DOWN, (5.0, -3.0, 0))),
        (7, wt(R_PUSH, (6.0, -3.5, 0))), (10, wt(R_FLIGHT, (9.0, -5.0, 0))),
        (13, wt(mirror_keep_staff(R_CONTACT, STAFF_CARRY_RUN), (7.0, -4.0, 0))),
        (16, wt(mirror_keep_staff(R_DOWN, STAFF_CARRY_RUN), (5.0, -3.0, 0))),
        (19, wt(mirror_keep_staff(R_PUSH, STAFF_CARRY_RUN), (6.0, -3.5, 0))),
        (22, wt(mirror_keep_staff(R_FLIGHT, STAFF_CARRY_RUN), (9.0, -5.0, 0))),
        (25, wt(R_CONTACT, (7.0, -4.0, 0)))]),
    "Witch_Jump": dict(loop=False, staff_lock=True, keys=[
        (1, wt(BASE, (0, 0, 0))), (8, wt(J_CROUCH, (-8, -3, 0))),
        (13, wt(J_LAUNCH, (4, -2, 0))), (19, wt(J_RISE, (-4, -3, 0))),
        (26, wt(J_APEX, (-2, -4, 0))), (32, wt(J_FALL, (6, -3, 0))),
        (38, wt(J_LAND, (-10, -4, 0))), (44, wt(J_RECOVER, (-2, -2, 0))),
        (50, wt(BASE, (0, 0, 0)))]),
    "Witch_Fall": dict(loop=True, staff_lock=True, keys=[
        (1, wt(F_A, (-12, -8, 0))), (12, wt(F_B, (-9, -10, 0))), (25, wt(F_A, (-12, -8, 0)))]),
    "Witch_Summon": dict(loop=False, staff_lock=True, keys=[
        (1, wt(BASE, (0, 0, 0))), (9, wt(S_STANCE, (-4, -4, 0))),
        (18, wt(S_RAISE, (-8, -8, 0))), (26, wt(S_POINT, (-14, -10, 0))),
        (34, wt(S_EXTEND, (-14, -10, 0))), (44, wt(S_HOLD, (-10, -14, 0))),
        (54, wt(S_HOLD2, (-6, -12, 0))), (62, wt(S_LOWER, (-4, -6, 0))),
        (72, wt(BASE, (0, 0, 0)))]),
    "Witch_ThrowOrb": dict(loop=False, staff_lock=True, keys=[
        (1, wt(BASE, (0, 0, 0))), (9, wt(T_WIND, (14, -6, 0))),
        (16, wt(T_RAISE, (-6, -8, 0))), (22, wt(T_AIM, (26, -8, 0))),
        (28, wt(T_CHARGE, (18, -6, 0))), (34, wt(T_THRUST, (50, -10, 0))),
        (40, wt(T_RECOIL, (12, -4, 0))), (48, wt(T_RECOVER, (4, -2, 0))),
        (56, wt(BASE, (0, 0, 0)))]),
    "Witch_Pounce": dict(loop=False, staff_lock=True, keys=[
        (1, wt(BASE, (0, 0, 0))), (7, wt(P_CROUCH, (-6, -4, 0))),
        (13, wt(P_COIL, (16, -6, 0))), (18, wt(P_LAUNCH, (-6, -4, 0))),
        (25, wt(P_AIR, (-2, -6, 0))), (33, wt(P_ATTACK, (54, -8, 0))),
        (40, wt(P_DESCEND, (14, -4, 0))), (47, wt(P_LAND, (8, -6, 0))),
        (55, wt(P_STAND, (2, -2, 0))), (64, wt(BASE, (0, 0, 0)))]),
    "Witch_Hit": dict(loop=False, staff_lock=True, keys=[
        (1, wt(BASE, (0, 0, 0))), (4, wt(H_DEFLECT, (10, -6, 0))),
        (10, wt(H_STAGGER, (5, -4, 0))), (16, wt(H_RECOVER, (2, -2, 0))),
        (20, wt(BASE, (0, 0, 0)))]),
    "Witch_Death": dict(loop=False, staff_lock=False, keys=[
        (1, BASE), (7, DE_HIT), (15, DE_BUCKLE), (23, DE_TILT), (31, DE_DOWN),
        (39, DE_GROUND), (47, DE_SETTLE), (56, DE_DROP), (64, DE_SETTLE)]),
}
