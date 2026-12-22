---
name: blender
description: Use this skill for Blender 3D production: modelling, sculpting, UVs, materials, rigging, animation, optimization, rendering, bpy automation, editing existing projects, and exporting or validating BLEND, FBX, GLB, or glTF assets.
triggers:
  - /blender
---

# Blender production skill

Use this playbook for any Blender-related production task, including new assets, characters, props,
rigs, animations, renders, scene edits, and game-ready exports.

**Invocation:** `/blender <task>`

Plain-language requests such as “use the Blender skill” are also suitable when the skill is available
to the current conversation.

The general workspace rules in `AGENTS.md` remain authoritative for privacy, security, licensing,
age restrictions, and file delivery. This file contains Blender-specific instructions and must not
weaken those global rules.

## Production principles

1. Inspect the environment, project, references, and source files before changing anything.
2. **Quality first, efficient execution second.** Reach the strongest result through focused decisions and
   iterations; do not trade away important shape, construction, or reference details merely to finish faster.
3. Choose modelling and rigging methods that fit the asset. Never force every task into primitives,
   procedural construction, sculpting, or one fixed workflow.
4. A primitive blockout is a temporary planning stage, not a finished asset, unless the requested art style
   explicitly calls for primitive, voxel, or deliberately blocky forms.
5. Use reproducible `bpy` automation where it improves precision, iteration, or repeatability. Do not let
   writing a script replace actual modelling decisions, visual review, or refinement.
6. Preserve existing work and make backups before destructive edits.
7. Validate exports by reopening them in a clean session.
8. Separate automated checks, visual inspection, and target-engine validation.
9. Never claim a test passed unless it was actually executed.
10. Optimize for the target platform without sacrificing the requested visual quality unnecessarily.
11. Prefer built-in and local tools. Do not introduce online services, add-ons, or external assets without
    a concrete reason and verified terms.
12. Keep the delivery clean: by default, each asset folder contains only its final `.blend`, `.fbx`, and
    `final.png` files. Temporary work belongs elsewhere.

## 0. Environment check (always first)

Never assume Blender is installed because a note says so. Run:

```bash
python3 <skill-dir>/scripts/check_env.py
```

If `scripts/` is missing because the skill was installed from a Markdown-only repository,
recreate the files from the appendix at the end of this document first.

It reports the Blender path and version, `bpy` probe, enabled add-ons, exporter availability, CPU,
RAM, free disk, and GPU device hints. Hardware detection is only a hint: it does not prove that Blender
can use a GPU or that a render engine is available.

If Blender is missing:
1. Check the official Blender download and release pages for a maintained version compatible with the
   project.
2. Prefer a maintained LTS release when stability matters, but do not hard-code a patch version.
3. Download only from an official Blender domain, check the archive, install into a user-owned location
   when appropriate, then rerun the environment check.
4. Do not upgrade an existing project's Blender version automatically.

Official starting points:
- `https://www.blender.org/download/`
- `https://www.blender.org/download/releases/`

Record the exact version in the project (`blender --version` output) and keep it for the whole project.
Do not upgrade a project's Blender version as a side effect of another task.

## A. Task analysis and planning

Before modelling, settle:

- Asset type and intended use (prop, character, creature, environment piece, mechanical object, etc.).
- Dimensions, unit scale, and intended real-world/engine size.
- Axis convention (Blender is Z-up; record target forward/up axes and exporter conversion).
- Origin/pivot location and orientation.
- Explicit polygon/triangle budget and target detail level.
- Separate parts, object hierarchy, collections, and attachment points.
- Materials, UVs, texture maps, and texture resolution.
- Whether a rig is needed and whether the asset is rigid, mechanical, or deforming.
- Required animation clips, duration, FPS, loop behaviour, and root-motion expectations.
- Target engine/platform (Godot, Unity, Unreal, Roblox, web, or other).
- Required formats (`.blend`, `.fbx`, `.glb`, `.gltf`, or another verified format).
- Whether this is a new asset or a non-destructive edit of an existing project.
- Device, memory, render-time, and runtime performance constraints.

Infer details that are unambiguous from the request and source files. Do not invent an important value
(scale, polygon budget, rig structure, animation duration, or export convention) without stating the
assumption. Ask only for a missing detail that materially changes the output and cannot be inferred
safely.

For substantial tasks, create a concise working plan covering scope, proportions, parts, modelling
approach, materials, rig/animation needs, target platform, and validation. Keep it internal or in a
temporary workspace by default; do not add `PLAN.md` to the final asset folder unless the user or project
specifically requests it.

### A0. Brief enrichment and creative direction

Users may provide a short prompt such as "make a cart", a detailed brief, a reference image, or a sequence
of small changes. Treat a short prompt as permission to make strong, coherent design decisions - not as
permission to produce a generic or unfinished object.

For a short or underspecified prompt:

1. Identify the object's purpose, likely use, intended audience/context, and any style already established
   by the project or conversation.
2. Preserve every explicit requirement and any supplied reference. Separate hard constraints from open
   creative choices.
3. Enrich the brief internally into a clear design direction: recognizable silhouette, proportions,
   construction, functional parts, distinctive features, material palette, colour hierarchy, and meaningful
   secondary details.
4. Choose a specific, memorable concept with a coherent visual identity. Avoid generic catalogue shapes.
5. Add plausible details that communicate how the object works and is assembled. Details must support the
   object's purpose, not become random decoration.
6. Use sensible defaults for details the user did not specify. Do not interrupt production with questions
   about choices that can be made safely and creatively.
7. State only material assumptions briefly when they affect scale, use, compatibility, or interpretation.
8. Begin creating the asset rather than returning only a rewritten prompt or a long proposal.

For example, "make a cart" should trigger a considered cart design, not a box on four cylinders. Depending
on the inferred setting, develop an intentional body and frame, believable wheel/axle mounting, handles,
structural supports, joints, edge treatments, functional details, and a coordinated material scheme. The
specific design must fit the context; do not add every possible feature indiscriminately.

### A0.1 Handling short follow-up prompts and revisions

Treat short follow-ups such as "make it wider", "add a canopy", "more medieval", or "improve the wheels"
as precise updates to the current asset unless the user clearly asks for a new asset.

- Preserve all approved design decisions and working geometry that the new instruction does not affect.
- Change the requested area and any dependent parts only; do not restart or simplify the whole model.
- Resolve conflicts by prioritizing the user's latest explicit instruction while retaining earlier compatible
  constraints and reference requirements.
- If the user asks to strengthen or improve the design, identify the weakest visual/functional areas and
  refine them with a consistent design language instead of adding unrelated decoration.
- Re-render and re-validate affected areas after significant changes; re-export the final files when needed.

## A1. Inspecting an existing project

Before editing a `.blend`, `.fbx`, `.glb`, or related project:

1. List source files, sizes, and modification dates.
2. Inspect objects, object types, hierarchy, transforms, origins, collections, modifiers, materials,
   images, armatures, vertex groups, actions, and frame range.
3. Check external dependencies and missing textures.
4. Identify names and structures that downstream projects may depend on.
5. Record the installed Blender version.
6. Create a backup before writing, such as `<name>.orig.blend`, `<name>.fbx.bak`, or a timestamped copy.

Do not overwrite the only original. Prefer focused edits over a full reconstruction.

## B. Modelling

Choose the method that fits the object, not one method for everything:

- **Procedural** (`bpy` primitives + transforms): mechanical parts, repeated structures, fast iteration.
- **Hard-surface**: bevelled boxes, booleans, bevel/weighted-normal modifiers, separate panels.
- **Mesh modelling**: explicit vertex/edge/face construction for custom silhouettes.
- **Organic**: subdivision-surface base meshes, proportional editing, sculpting, and retopology.
- **Sculpting**: use for organic detail when it adds value; plan a multiresolution/remesh and retopology
  pass before real-time use or deformation when topology requires it.
- **Retopology**: quad-dominant low-poly cage over a high-poly source; keep it riggable.
- **Modifiers**: bevel, mirror, solidify, array, subdivision, boolean - apply deliberately and in order.
- **Geometry Nodes**: for scatter, repetition, parametric variants; keep the node group readable.
- **Parts then assembly**: model separate parts, then join or parent, so rigid weights stay clean.
- **Purpose-built detail**: add seams, fasteners, brackets, panel breaks, hinges, supports, handles,
  trim, wear, and other details only when they improve function, construction, silhouette, or storytelling.
- **Custom shape refinement**: use bevels, controlled curvature, supporting edge loops, booleans, sculpting,
  and hand-built topology where appropriate. Do not leave important forms as untouched default primitives.
- **Mechanical credibility**: moving or load-bearing parts must have believable connections, clearance,
  thickness, mounting, and alignment. Do not add wheels, handles, joints, or accessories as disconnected
  visual tokens.
- **Design hierarchy**: make primary forms read clearly from a distance, secondary forms enrich the object
  at medium distance, and fine details reward close inspection. Avoid both empty generic surfaces and noisy,
  indiscriminate micro-detail.
- **Silhouette before ornament**: refine the overall outline and proportions before spending time on tiny
  surface details. Fine details must never disguise a weak base shape.

- `bpy.ops.mesh.primitive_cube_add(size=1)` spans -0.5..0.5, so `obj.scale = dims` gives `dims` as
  the full size; using `dims / 2` silently halves every part and leaves gaps between limbs and torso.
Low/medium/high detail means an explicit polygon target, not an adjective. Set a budget appropriate to
the asset and target platform; do not impose an arbitrary low polygon limit when none was requested.
Check the count with `sum(len(o.data.polygons) for o in meshes)` after each relevant pass.

Prefer the Blender Python API (`bpy`) for repeatable construction, precise placement, batch operations,
and export. Manual modelling, sculpting, or a hybrid workflow is preferred whenever it produces a materially
better shape. A Python-generated model is acceptable only when its final geometry and visual finish meet
the same quality bar as a carefully modelled asset. Preserve reproducibility without turning the task into
"write a script, run it once, export, and stop".

## C. UVs, materials and textures

- UV unwrap every mesh that will carry textures; check for overlaps and for zero-area UVs.
- Validate: every mesh has a UV layer, no NaNs, no missing images, no magenta (missing) materials.
- Materials: Principled BSDF, PBR values (base colour, metallic, roughness, normal, emission).
- Texture resolution: match the real need; a 4K texture on a 0.5 m prop is waste.
- Bake (normal/AO/curvature) only when the pipeline needs it, and record bake settings.
- Pack textures into the `.blend` or keep a documented `textures/` folder; never leave absolute paths.
- Before export, verify no material lost its texture: list `image.filepath` and check the files exist.
- Only use external textures whose commercial licence you verified (see the asset policy below).

## D. Rigging

- Build an armature with a clear, consistent bone-naming scheme and a documented hierarchy.
- Place bones at meaningful joint positions; set roll deliberately; inspect local axes numerically
  after a test rotation instead of guessing.
- Rigid weights (one group per part, one influence per vertex) for hard-surface and robots.
- Smooth weights (weight painting, normalised) for organic characters.
- Treat automatic weights (`parent_set(type="ARMATURE_AUTO")`) as a starting point, not proof of a
  correct rig. Multi-part hard-surface meshes may need manual groups and an explicit Armature modifier.
  Check unweighted vertices and actual deformation afterwards.
- IK/FK only when the animation needs it; add constraints after weights are correct.
- Rigify and other add-ons: confirm they are enabled in this build before relying on them.
- Verify skinning by evaluating the deformed mesh, not by reading bone rotations.

## E. Animation

- One Action per clip, named clearly (`Idle`, `Walk`, `Run`, `Wave`).
- Set the scene frame range and FPS explicitly; state them in the plan.
- Blender 4.4 and later use Action Slots. When assigning an Action through Python, inspect the
  installed API and set the appropriate Action Slot when required; do not assume that assigning
  `animation_data.action` alone is sufficient for every version.
- For looping clips, compare the first and last poses and inspect motion continuity at the seam;
  matching values alone may not guarantee matching velocity.
- Foot contact: solve ground contact per key by evaluating the deformed mesh and shifting the hips.
- NLA: push each action to its own track when the export relies on strips.
- Verify timing: report clip length in frames and seconds, and confirm every requested clip exists.
- Python API changes between versions: test any property before trusting it.

## F. Optimisation

- Polygon reduction: decimate or retopo deliberately, then re-check silhouette, UVs, weights and
  deformation. Never decimate a rigged mesh without re-verifying skinning.
- LODs: generate explicit levels when the target needs them (e.g. 100/50/25 percent) and name them
  `<asset>_LOD0..n`; record triangle counts.
- Mesh cleanup: remove accidental loose geometry, doubles, unused material slots, unused images, and
  orphan data after confirming they are not needed.
- Purge unused data (`bpy.ops.outliner.orphans_purge`) before saving the delivery `.blend`.
- Game readiness: deliberate scale and origins, no accidental negative scale, appropriate armature
  structure, collision/attachment points where needed, and materials the target engine can import.
- Re-check silhouette, normals, UVs, vertex weights, and animation after every significant reduction.

## G. Editing existing projects (non-destructive)

1. Inspect first: list objects, hierarchy, modifiers, materials, armature bones, actions, frame range.
2. Copy the source file to a backup before any write (`<name>.orig.blend` / `.fbx.bak`).
3. Change only what the request needs; keep object names, bone names, weights, materials and existing
   actions unless the change requires otherwise.
4. Prefer in-place edits over rebuilding from scratch.
5. Re-export with the same export settings as the source, then re-import and verify.
6. Report exactly what changed and what could not be preserved.

## H. Export

- Supported here: `.blend`, `.fbx`, `.glb`/`.gltf`. Confirm the exporter is enabled before use.
- FBX: `bake_anim_use_all_actions=False` plus `bake_anim_use_nla_strips=True`, otherwise every action is
  written twice. The FBX importer creates an active action but no NLA tracks.
- Check before delivery: scale, rotation, origins, bone orientation, mesh count, materials, textures,
  animation names and count, applied transforms.
- A successful export call is not proof of a valid file: always re-import it in a clean session.

## I. Tests and verification

Separate three layers and report each one:

**Automated** (`scripts/verify_export.py <file>`):
- file exists, non-zero, correct magic bytes;
- re-import in a clean session (`read_factory_settings(use_empty=True)`);
- mesh/object counts, vertex and polygon totals, normals present;
- non-manifold and loose geometry counts;
- UV layers present, materials and images resolved;
- armature present, bone count, hierarchy, unweighted vertices, max influences;
- actions present, names, frame ranges;
- deformation actually moves vertices between frames (evaluate with `object.evaluated_get(depsgraph)`; imported bones use quaternions, so reading `rotation_euler` shows 0 and proves nothing).

**Visual**: a preview render reviewed for silhouette, scale and obvious artifacts.

**Engine**: import into the target engine when it is available; verify scale, axes, materials, textures,
rig, animations, and warnings. If the engine is unavailable, report **NOT RUN** or **BLOCKED** explicitly.

Use these statuses consistently:
- **PASS** — executed and met the defined criteria.
- **WARN** — executed but found an issue or a condition needing review.
- **NOT RUN** — not executed.
- **BLOCKED** — could not run because a dependency or target environment was unavailable.

Never report a test as passing if it was not executed. A clean Blender re-import does not prove compatibility
with Godot, Unity, Unreal, Roblox, or another target engine.

## J. Preview and render

- Detect hardware first; never assume a GPU is usable.
- CPU-only: Cycles with `device="CPU"`, moderate samples, and denoising can be appropriate when it gives
  the best reliable result. Eevee availability and performance depend on the Blender build, graphics
  backend, and driver support; test the actual installation rather than guessing.
- Use a fast, low-cost draft render for iteration, then a separate final-quality render. Do not use draft
  settings for `final.png` when they visibly damage material quality, shadows, edges, or detail readability.
- Use deliberate camera framing, focal length, lighting, background, and composition that reveal the asset's
  silhouette and important details. Avoid hiding weak areas with camera angles or dramatic lighting.
- For a reference-driven asset, create comparison views that correspond as closely as practical to the
  reference angle and framing. Also inspect additional views internally to catch incomplete geometry.
- The delivered `final.png` should be a clean, high-quality presentation render with the whole asset visible
  and its distinctive features readable. Do not add labels, watermarks, UI, or decorative text unless asked.
- Keep temporary/draft renders outside the final asset folder. The final folder receives only `final.png`.
- State resolution, samples, device, render engine, and elapsed time only when relevant to understanding
  quality or a limitation; do not burden the user with routine implementation noise.

## J1. Reference fidelity and visual acceptance (MANDATORY)

When the user supplies an image, drawing, screenshot, or design reference, treat it as the primary visual
specification. It is not merely inspiration unless the user explicitly says otherwise.

Before modelling, inspect the reference and identify:

- overall silhouette and proportions;
- primary forms and how they connect;
- secondary forms, panels, seams, trim, and structural features;
- small but distinctive details and accessories;
- material types, colours, surface finish, and visual hierarchy;
- visible asymmetry, pose, orientation, and camera perspective.

Translate these observations into an internal visual checklist. Map every distinctive feature to actual
geometry, materials, or an intentionally represented detail. Do not silently omit a feature because it is
hard to model or because a simpler script is easier to write.

Rules:

1. A primitive-only blockout is never a final result unless primitive geometry is explicitly part of the
   requested art style.
2. Do not replace a complex silhouette with a stack of cubes, cylinders, or spheres. Use primitives only
   when they genuinely fit the shape or as a starting point for refinement.
3. Match the reference's major proportions and recognizable features before inventing enhancements.
4. If only one view is supplied, match that view carefully and make reasonable, restrained decisions for
   unseen areas. Do not claim unseen surfaces are reference-accurate.
5. Added design improvements must preserve the reference's identity and all explicit user constraints.
6. When no image is supplied, evaluate against the enriched design brief and the object's intended purpose.

### Visual review loop

A substantial visual task is not complete after the first render or a successful export.

1. Render a draft as soon as the major forms exist.
2. Inspect the asset visually, not only through object counts or script output.
3. Compare it with the reference or enriched brief. Look for silhouette errors, proportion problems,
   missing features, crude primitive shapes, disconnected parts, weak material separation, and unfinished areas.
4. Fix the highest-impact problems first, then refine secondary and fine details.
5. Render again and repeat only where the review identifies meaningful remaining defects.
6. Stop when the important visual requirements are met and further changes would have diminishing returns,
   or clearly report a specific limitation that prevents completion.

Do not impose an arbitrary number of iterations. Use as many focused review/refinement passes as the asset
needs. Do not waste time on repeated renders that do not answer a concrete visual question.

### Visual completion gate

Before delivery, confirm:

- The overall silhouette is recognizable, intentional, and consistent with the reference/brief.
- Proportions, scale relationships, and major part placements are convincing.
- Every required distinctive feature and accessory is present.
- Primary, secondary, and fine details are appropriately developed; no obvious placeholder blockout remains.
- Parts connect plausibly and mechanical features make sense where applicable.
- Materials, colours, and surface finishes are deliberate and consistent.
- There are no obvious intersections, floating parts, holes, shading artifacts, or unfinished visible surfaces.
- The final camera and lighting reveal the model clearly rather than concealing defects.

If any important item fails, continue refining before finalizing. Technical verification does not replace this gate.

## K. Script structure

Use this split structure when a substantial or repeatable scripted pipeline genuinely benefits from it.
Do not over-engineer a small one-off asset: a focused script or direct Blender work may be faster and
clearer. Scripts are working tools, not default deliverables; keep them outside the final asset folder
unless the user explicitly requests source scripts.

```
project/
  scripts/00_env.py         # environment + version check
  scripts/10_model.py       # geometry
  scripts/20_materials.py   # materials and textures
  scripts/30_rig.py         # armature + weights
  scripts/40_anim.py        # actions
  scripts/50_optimize.py    # cleanup, LODs
  scripts/60_export.py      # blend/FBX/GLB
  scripts/70_render.py      # previews
  scripts/verify_export.py  # automated checks
```

- Accept parameters (`argparse` / `--` args) instead of hard-coded values.
- Log clearly and fail loudly: raise on a missing object instead of continuing silently.
- Never claim Blender or an add-on exists without checking.
Working reference implementations in this repository: `demo/scripts/build.py` (procedural robot, rigid
skinning, foot-planting solver, blend+FBX), `verify.py` (clean-session re-import assertions),
`scene.py` (studio scene + Cycles renders), `modify.py` / `verify_edit.py` (non-destructive FBX edit).
Read them before writing a new pipeline; they encode the pitfalls above.


## L. Version policy

- Check the installed version, path, `bpy` availability, add-ons, RAM, CPU, GPU and disk before work.
- Prefer a current, maintained LTS that the scripts were tested against.
- Do not upgrade an existing project automatically; changing version is a project decision.
- Record the exact version in the project files.

## M. External assets policy

An external asset is any model, texture, HDRI, font, image, sound, add-on or script you did not create.
Before use: verify the source, the asset's own licence (not just the site's), free commercial use,
redistribution and embedding rights, attribution requirements, and any account or age conditions.
An asset without clear rights does not go into the final product. Default to creating assets locally.
If an approved external asset is genuinely necessary, record its rights in a project-level
`ASSET_LICENSES.md` (outside the per-model delivery folders); never add licence notes or extra files to an
asset folder that is required to contain only the three final deliverables. If the rights cannot be verified,
do not use the external asset.

Record every external asset in the project-level `ASSET_LICENSES.md`:

```markdown
| Asset | Source | Rights holder | Licence | Licence URL | Commercial | Attribution | Modify/redistribute | Checked |
|---|---|---|---|---|---|---|---|---|
```

## Delivery: connected GitHub repository (DEFAULT)

Follow `AGENTS.md` for the approved workspace, GitHub, privacy, and delivery rules in the current
OpenHands environment. This Blender skill defines the default asset layout but must not override a more
specific repository convention or higher-priority instruction. Never use undocumented API routes,
session-token extraction, cookies, or credentials in reusable scripts.

### Required final structure

For each independent model, create or update one dedicated folder in the connected repository:

```text
assets/
  <asset_slug>/
    <asset_slug>.blend
    <asset_slug>.fbx
    final.png
```

- Use a clear, stable, lowercase `asset_slug` with underscores or hyphens as appropriate.
- Each independent model gets its own folder. Never mix unrelated models in one folder.
- If the repository already has an established asset directory/name convention, follow it while keeping
  one dedicated folder per model and the three required final files.
- The `.blend` is the editable source of truth; `.fbx` is the exported model; `final.png` is the final
  presentation render.
- By default, place **only these three final files** in each asset folder. Do not add `README.txt`,
  `PLAN.md`, scripts, logs, draft renders, backup files, or unrelated exports there unless requested.
- Keep temporary scripts, intermediate renders, backups, and verification reports outside the final
  asset folder. Do not delete unrelated workspace files.
- Pack Blender textures into the `.blend`. Embed FBX media when the exporter supports it and verify the
  result by re-importing. Prefer self-contained materials that transfer reliably. If a required texture
  cannot be embedded or preserved in FBX, report the limitation clearly rather than silently omitting it.
- Avoid external assets by default. Any external asset used must pass the licensing and age/terms checks
  in section M. Do not put an unverified asset into a deliverable.

### Git workflow

1. Identify the actual connected repository root, current branch, remotes, and working-tree status.
2. Inspect existing repository conventions and the target asset folder before writing.
3. Preserve all pre-existing user changes. Never overwrite unrelated files or silently replace an existing
   asset. For an intentional update, preserve the prior source or use the repository's established history.
4. Generate the three final files in the correct asset folder.
5. Verify that the files exist, are non-empty, have plausible sizes, and pass the applicable checks below.
6. Review the exact changed-file list and stage only the intended asset folder/files. Never use `git add .`
   as a shortcut.
7. Commit with a concise, descriptive message and push to the connected repository's current working
   branch when the repository is authenticated and the platform/project instructions authorize it.
8. Never force-push, rewrite remote history, change branches without a reason, or overwrite concurrent work.
9. Confirm the push/commit result from the actual Git command or approved platform response. A local commit
   is not proof that the remote was updated.

If the repository, remote, authentication, or approved push mechanism is unavailable, keep the verified
files in the current workspace and report GitHub delivery as **BLOCKED**. Do not use Filebin, public
tunnels, exposed ports, or unrelated external file hosts as a workaround.

Never put API keys, session tokens, cookies, or other secrets in URLs, logs, READMEs, commits, or deliverables.
Do not claim that a file is downloadable or pushed until the current platform route or Git result confirms it.

## Appendix: bundled scripts
`scripts/` holds the environment checker and export verifier below. When `scripts/` is absent
(Markdown-only install), recreate these files at the stated paths, then run them as documented above.

### `scripts/check_env.py`

```python
#!/usr/bin/env python3
"""Report the Blender environment: binary, version, bpy, add-ons, hardware, render engine."""
import glob
import json
import os
import shutil
import subprocess
import sys


def find_blender():
    env = os.environ.get("BLENDER")
    if env and os.path.isfile(env) and os.access(env, os.X_OK):
        return env
    on_path = shutil.which("blender")
    if on_path:
        return on_path
    candidates = sorted(glob.glob(os.path.expanduser("~/opt/blender-*/blender")), reverse=True)
    return candidates[0] if candidates else None


def run(cmd, timeout=120):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def probe_blender(binary):
    code, out, err = run([binary, "--version"])
    version = out.splitlines()[0].strip() if out else err.splitlines()[0].strip()
    expr = (
        "import bpy, json, addon_utils;"
        "print('PROBE' + json.dumps({"
        "'version': bpy.app.version_string,"
        "'python': __import__('sys').version.split()[0],"
        "'addons': sorted(m.__name__ for m in addon_utils.modules() if addon_utils.check(m.__name__)[1]),"
        "'fbx_export': hasattr(bpy.ops.export_scene, 'fbx'),"
        "'gltf_export': hasattr(bpy.ops.export_scene, 'gltf'),"
        "'engines': sorted({e.bl_idname for e in bpy.types.RenderEngine.__subclasses__() if hasattr(e, 'bl_idname')}),"
        "}))"
    )
    code, out, err = run([binary, "-b", "--factory-startup", "--python-expr", expr])
    probe = {}
    for line in out.splitlines():
        if line.startswith("PROBE"):
            probe = json.loads(line[5:])
    return version, probe, err


def hardware():
    mem_kb = 0
    with open("/proc/meminfo") as fh:
        for line in fh:
            if line.startswith("MemTotal:"):
                mem_kb = int(line.split()[1])
    gpu = glob.glob("/dev/nvidia*") + glob.glob("/dev/dri/renderD*")
    usage = shutil.disk_usage(os.path.expanduser("~"))
    return {
        "cpu_count": os.cpu_count(),
        "ram_gib": round(mem_kb / 1024 / 1024, 1),
        "disk_free_gib": round(usage.free / 1024 ** 3, 1),
        "gpu_devices": gpu,
        "gpu_device_hint_present": bool(gpu),
    }


def main():
    binary = find_blender()
    report = {"blender_path": binary, "hardware": hardware()}
    if not binary:
        report["status"] = "missing"
        report["install_guidance"] = (
            "Check blender.org/download/ for a maintained release compatible with this project. "
            "Do not hard-code an old patch version; download from the official Blender domain, "
            "verify the archive, install in a user-owned location when appropriate, and re-run this check."
        )
    else:
        version, probe, err = probe_blender(binary)
        report.update({"status": "ok", "version": version, "probe": probe})
        if err and "Error" in err:
            report["probe_stderr_tail"] = err.splitlines()[-1]
    engines = report.get("probe", {}).get("engines", [])
    report["cycles_available"] = "CYCLES" in engines
    report["render_guidance"] = (
        "Test Cycles CPU first; use GPU rendering or Eevee only after Blender itself confirms "
        "a compatible device and a test render succeeds."
    )
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
```

### `scripts/verify_export.py`

```python
"""Verify an exported Blender file by re-importing it into a clean session.

Run inside Blender:
    blender -b --python verify_export.py -- model.fbx
Prints a JSON report and exits non-zero when a check fails.
"""
import bmesh
import bpy
import json
import os
import sys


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
    for sig in MAGIC.get(os.path.splitext(path)[1].lower(), ()):
        if head.startswith(sig):
            return True
    return False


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
        raise SystemExit(f"unsupported format: {ext}")


def mesh_stats(obj):
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold)
    loose = sum(1 for v in bm.verts if not v.link_edges)
    bm.free()
    return {
        "name": obj.name,
        "verts": len(me.vertices),
        "polys": len(me.polygons),
        "uv_layers": len(me.uv_layers),
        "materials": [s.material.name for s in obj.material_slots if s.material],
        "modifiers": [m.type for m in obj.modifiers],
        "non_manifold_edges": non_manifold,
        "loose_verts": loose,
        "has_faces": len(me.polygons) > 0,
        "has_armature_modifier": any(mod.type == "ARMATURE" for mod in obj.modifiers),
        "unweighted_verts": (
            sum(1 for v in me.vertices if not v.groups)
            if any(mod.type == "ARMATURE" for mod in obj.modifiers)
            else None
        ),
        "max_influences": max((len(v.groups) for v in me.vertices), default=0),
    }


def bone_tree(rig):
    return [
        {"name": b.name, "parent": b.parent.name if b.parent else None}
        for b in rig.data.bones
    ]


def bind(rig, act):
    rig.animation_data_create()
    rig.animation_data.action = act
    if act.slots:
        rig.animation_data.action_slot = act.slots[0]


def world_verts(meshes):
    """Evaluated world-space vertices, in a stable order, for deformation checks."""
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for m in meshes:
        ev = m.evaluated_get(dg)
        me = ev.to_mesh()
        out.extend(tuple(ev.matrix_world @ v.co) for v in me.vertices)
        ev.to_mesh_clear()
    return out


def max_move(a, b):
    """Largest per-vertex displacement between two evaluations (metres)."""
    if not a or len(a) != len(b):
        return None
    return round(max(sum((p - q) ** 2 for p, q in zip(va, vb)) ** 0.5
                     for va, vb in zip(a, b)), 6)


def main():
    files = argv_files()
    if not files:
        raise SystemExit("usage: blender -b --python verify_export.py -- <file>")
    path = os.path.abspath(files[0])
    report = {"file": os.path.basename(path), "problems": []}
    if not os.path.isfile(path):
        report["problems"].append("file does not exist")
        print(json.dumps(report, indent=1)); return 1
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
    report["images"] = [
        {"name": i.name, "filepath": i.filepath, "packed": bool(i.packed_file)}
        for i in bpy.data.images if i.name != "Render Result"
    ]
    if rigs:
        rig = rigs[0]
        report["bones"] = bone_tree(rig)
        report["bone_count"] = len(rig.data.bones)
    report["actions"] = [
        {"name": a.name, "frame_range": [round(v, 1) for v in a.frame_range]}
        for a in bpy.data.actions
    ]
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
                "max_vertex_move_m": delta, "moves": bool(moved),
            }
            if not moved:
                report["problems"].append(f"action {act.name} does not deform the mesh")

    if not meshes:
        report["problems"].append("no mesh objects")
    if any(
        m["unweighted_verts"] not in (None, 0)
        for m in report["meshes"]
    ):
        report["problems"].append("a skinned mesh has unweighted vertices")

    report["ok"] = not report["problems"]
    print("VERIFY_JSON " + json.dumps(report, indent=1))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
```

### File hash manifest

Do not include a script that reads OpenHands session secrets or calls an undocumented internal
workspace endpoint. Use the platform delivery instructions in `AGENTS.md` for delivery verification.

For local integrity checks, use:

```bash
sha256sum assets/<asset_slug>/*
```

Or use Python's standard `hashlib` library to write a manifest. Hashing a local file proves only the
local file's digest; it does not prove that a platform download succeeded. Verify that separately
through the currently approved platform UI or route.


## Final report checklist

At the end of a substantial Blender task, report in the user's language, briefly and concretely:

- What was created or changed and the key design choices that matter.
- The repository path for the asset folder.
- The three final files: `<asset_slug>.blend`, `<asset_slug>.fbx`, and `final.png`.
- Blender version, scale, and axis/export conventions when relevant.
- Mesh/triangle counts, materials, textures, bones, and animation clips when relevant.
- Visual review status, automated verification status, and target-engine import status separately.
- Git commit/push status, including the commit identifier when confirmed.
- Any limitation, blocked check, or unverified external licence.

Do not claim visual reference fidelity merely because the FBX imported successfully. Do not bury failed
checks or limitations in the final paragraph. Do not list temporary working files as final deliverables.
