# Blender asset project — Witch Enemy / Shadow Minion

Low-poly Roblox-friendly characters generated entirely from Python scripts.

## Environment

- Blender 4.2.15 LTS at `~/opt/blender` (bundled Python 3.11 has `bpy`, FBX + glTF addons).
- System python has no `bpy`; always run scripts through Blender:
  `~/opt/blender -b --factory-startup -P scripts/<script>.py -- [args]`

## Build pipeline (order matters)

```bash
~/opt/blender -b --factory-startup -P scripts/build_witch.py     # -> work/witch.blend
~/opt/blender -b --factory-startup -P scripts/animate_witch.py   # -> work/witch_anim.blend
~/opt/blender -b --factory-startup -P scripts/build_minion.py    # -> work/minion.blend
~/opt/blender -b --factory-startup -P scripts/animate_minion.py  # -> work/minion_anim.blend
~/opt/blender -b --factory-startup -P scripts/export_all.py      # -> assets/**
BLENDER=~/opt/blender python3 work/run_verify.py -- assets/witch_enemy/Witch_Enemy.fbx
```

Renders: `scripts/render_views.py --mode {turnaround,hero,minion}`, contact sheets per clip
`scripts/render_clip.py --clip Witch_Run --frames 1,4,7`.

## Conventions

- 1 Blender unit = 1 Roblox stud, Z-up, character faces -Y in Blender (FBX exports `-Z` forward, `Y` up).
- 30 fps, all clips start at frame 1.
- Bone names: `Hips, Spine, Chest, Neck, Head, Hat, UpperArm/LowerArm/Hand.{R,L},
  UpperLeg/LowerLeg/Foot.{R,L}, Robe.F/B/L/R, Staff` (24 bones). `Staff` is a child of `Hand.R`.
- Staff is a separate mesh (`Witch_Staff`) skinned to the `Staff` bone only.
- Pose data in `scripts/clips_witch.py` uses world-axis euler degrees per bone
  (`X` = pitch forward, `Y` = roll, `Z` = yaw); `"Hips.loc"` is a local offset.
- `"Staff.world"` on a pose is consumed by `wanim.solve_staff_lock`: it counter-rotates the
  staff bone so the staff keeps that world orientation (0,0,0 = vertical) while the hand
  moves. This is what keeps the grip rigid and stops the staff sweeping through the body.
  Do not author `Staff` rotations directly in clips that use `staff_lock=True`.
- Leg weights blend around knee/ankle/hip (`leg_weight`), arms blend at the elbow plus a
  shoulder blend into `Chest`, the skirt blends `Hips -> Robe.*`.
- `work/` is git-ignored scratch space; deliverables live in `assets/`.

## Gotchas

- `bpy.ops` needs a context; the build scripts create objects via `bmesh`/`bpy.data` instead.
- FBX NLA export skips muted tracks — `export_all.py` unmutes them for the combined file.
- `verify_export.py` re-imports in a clean session; it fails on unweighted verts or missing UVs.
