"""Authoring helpers for the witch / minion animation clips.

Poses are written in world-ish axes (degrees) and converted into bone-local
rotations, so authoring stays readable regardless of bone roll:
  X = pitch (+ tips a downward-pointing limb backwards), Y = twist, Z = yaw/lean.
"""
import math

import bpy
from mathutils import Euler, Vector

LOC_SUFFIX = ".loc"
WORLD_SUFFIX = ".world"


def world_rot(pb, rx, ry, rz):
    R = Euler((math.radians(rx), math.radians(ry), math.radians(rz)), "XYZ").to_matrix()
    rest = pb.bone.matrix_local.to_3x3()
    return (rest.inverted() @ R @ rest).to_euler("XYZ")


def loc_local(pb, v):
    rest = pb.bone.matrix_local.to_3x3()
    return rest.inverted() @ Vector(v)


def mirror_pose(pose):
    """Mirror a pose across the character's centre plane."""
    out = {}
    for key, val in pose.items():
        loc = key.endswith(LOC_SUFFIX)
        bone = key[: -len(LOC_SUFFIX)] if loc else key
        if bone.endswith(".L"):
            bone = bone[:-2] + ".R"
        elif bone.endswith(".R"):
            bone = bone[:-2] + ".L"
        elif bone in ("Robe.L", "Robe.R"):
            bone = "Robe.R" if bone == "Robe.L" else "Robe.L"
        if loc:
            out[bone + LOC_SUFFIX] = (-val[0], val[1], val[2])
        else:
            out[bone] = (val[0], -val[1], -val[2])
    return out


def merge(*poses):
    out = {}
    for p in poses:
        out.update(p)
    return out


def solve_staff_lock(rig, keys, hand_name="Hand.R", staff_name="Staff", default=(0.0, 0.0, 0.0)):
    """Counter-rotate the staff bone so the staff keeps a chosen world orientation.

    Poses may supply "Staff.world": (rx, ry, rz) degrees; missing means `default`.
    This keeps the grip perfectly rigid: the staff follows the hand's position but
    not its rotation, so it never sweeps through the body or the garment.
    """
    hand = rig.pose.bones[hand_name]
    staff = rig.pose.bones[staff_name]
    offset = hand.bone.matrix_local.inverted() @ staff.bone.matrix_local
    rest_rot = staff.bone.matrix_local.to_3x3().to_4x4()
    for frame, pose in keys:
        bpy.context.scene.frame_set(int(frame))
        bpy.context.view_layer.update()
        target = pose.get("Staff.world", default)
        R = rest_rot @ Euler((math.radians(target[0]), math.radians(target[1]),
                              math.radians(target[2])), "XYZ").to_matrix().to_4x4()
        basis = offset.inverted() @ hand.matrix.inverted() @ R
        staff.rotation_mode = "XYZ"
        staff.rotation_euler = basis.to_euler("XYZ")
        staff.keyframe_insert("rotation_euler", frame=frame)
    for fcu in staff.id_data.animation_data.action.fcurves:
        if fcu.data_path.endswith('["' + staff_name + '"].rotation_euler') or staff_name in fcu.data_path:
            for kp in fcu.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"


def build_clip(rig, name, keys, loop=False, constant_frames=(), staff_lock=False):
    """keys: [(frame, pose_dict)]. Rotations in degrees, '<bone>.loc' in studs."""
    if rig.animation_data is None:
        rig.animation_data_create()
    act = bpy.data.actions.new(name)
    act.use_fake_user = True
    rig.animation_data.action = act

    rot_bones, loc_bones = set(), set()
    for _, pose in keys:
        for key in pose:
            if key.endswith(".world"):
                continue
            if key.endswith(LOC_SUFFIX):
                loc_bones.add(key[: -len(LOC_SUFFIX)])
            else:
                rot_bones.add(key)

    for frame, pose in keys:
        for bone in sorted(rot_bones):
            pb = rig.pose.bones[bone]
            pb.rotation_mode = "XYZ"
            pb.rotation_euler = world_rot(pb, *pose.get(bone, (0.0, 0.0, 0.0)))
            pb.keyframe_insert("rotation_euler", frame=frame)
        for bone in sorted(loc_bones):
            pb = rig.pose.bones[bone]
            pb.location = loc_local(pb, pose.get(bone + LOC_SUFFIX, (0.0, 0.0, 0.0)))
            pb.keyframe_insert("location", frame=frame)

    for fcu in act.fcurves:
        for kp in fcu.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"
            if int(round(kp.co[0])) in constant_frames:
                kp.interpolation = "CONSTANT"
        fcu.update()

    # reset the rig so the next clip starts from the bind pose
    for pb in rig.pose.bones:
        pb.rotation_euler = (0, 0, 0)
        pb.location = (0, 0, 0)

    if staff_lock:
        solve_staff_lock(rig, keys)
        for pb in rig.pose.bones:
            if pb.name != "Staff":
                continue

    act["loop"] = bool(loop)
    rig.animation_data.action = act
    return act


def push_to_nla(rig, act, name=None):
    track = rig.animation_data.nla_tracks.new()
    track.name = name or act.name
    strip = track.strips.new(track.name, int(round(act.frame_range[0])), act)
    strip.name = track.name
    track.mute = True
    rig.animation_data.action = None
    return track
