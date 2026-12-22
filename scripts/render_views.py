"""Render turnaround / hero previews of the witch asset.

blender -b -P scripts/render_views.py -- --blend work/witch.blend --out work/preview.png
                                                       [--mode turnaround|hero|side] [--samples 32]
"""
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from wcommon import hexcol


def arg(name, default=None):
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if name in argv:
        return argv[argv.index(name) + 1]
    return default


def setup_world(strength=0.35):
    world = bpy.data.worlds.new("W")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.05, 0.05, 0.06, 1)
    bg.inputs[1].default_value = strength


def add_light(name, kind, loc, energy, rot=(0, 0, 0), size=6.0, color=(1, 1, 1)):
    data = bpy.data.lights.new(name, kind)
    data.energy = energy
    data.color = color
    if kind == "AREA":
        data.size = size
    ob = bpy.data.objects.new(name, data)
    ob.location = loc
    ob.rotation_euler = rot
    bpy.context.scene.collection.objects.link(ob)
    return ob


def aim(ob, target):
    d = Vector(target) - ob.location
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def studio(target=(0, 0, 3.2)):
    setup_world()
    key = add_light("Key", "AREA", (-6.5, -9.0, 11.0), 3000, size=9.0)
    aim(key, target)
    fill = add_light("Fill", "AREA", (8.0, -7.0, 4.5), 900, size=10.0)
    aim(fill, target)
    rim = add_light("Rim", "AREA", (2.0, 9.0, 8.0), 1600, size=8.0)
    aim(rim, target)
    rim2 = add_light("Rim2", "AREA", (-8.0, 7.0, 6.0), 900, size=8.0)
    aim(rim2, target)


def build_copies(rotations, spacing):
    srcs = [ob for ob in bpy.data.objects if ob.type == "MESH"]
    made = []
    for idx, (rot, x) in enumerate(rotations):
        for src in srcs:
            ob = src.copy()
            ob.data = src.data
            ob.modifiers.clear()
            ob.parent = None
            ob.animation_data_clear()
            ob.rotation_euler = (0, 0, math.radians(rot))
            ob.location = (x, 0, 0)
            bpy.context.scene.collection.objects.link(ob)
            made.append(ob)
    for src in srcs:
        src.hide_render = True
        src.hide_viewport = True
    return made


def compositor_green(glow=True):
    scene = bpy.context.scene
    scene.use_nodes = True
    tree = scene.node_tree
    tree.nodes.clear()
    rl = tree.nodes.new("CompositorNodeRLayers")
    bg = tree.nodes.new("CompositorNodeRGB")
    bg.outputs[0].default_value = (0.0, 1.0, 0.02, 1.0)
    over = tree.nodes.new("CompositorNodeAlphaOver")
    tree.links.new(bg.outputs[0], over.inputs[1])
    tree.links.new(rl.outputs["Image"], over.inputs[2])
    last = over.outputs[0]
    if glow:
        gl = tree.nodes.new("CompositorNodeGlare")
        gl.glare_type = "FOG_GLOW"
        gl.quality = "MEDIUM"
        gl.threshold = 1.0
        gl.size = 7
        tree.links.new(over.outputs[0], gl.inputs[0])
        last = gl.outputs[0]
    comp = tree.nodes.new("CompositorNodeComposite")
    tree.links.new(last, comp.inputs[0])


def main():
    blend = os.path.abspath(arg("--blend", "work/witch.blend"))
    out = os.path.abspath(arg("--out", "work/preview.png"))
    mode = arg("--mode", "turnaround")
    samples = int(arg("--samples", "32"))

    bpy.ops.wm.open_mainfile(filepath=blend)

    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 6
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "Filmic"
    scene.view_settings.look = "Medium High Contrast"

    if mode == "turnaround":
        rotations = [(0, -4.65), (90, -1.55), (180, 1.55), (270, 4.65)]
        build_copies(rotations, 3.1)
        scene.render.resolution_x = 1536
        scene.render.resolution_y = 1024
        cam_data = bpy.data.cameras.new("Cam")
        cam_data.type = "ORTHO"
        cam_data.ortho_scale = 13.0
        cam = bpy.data.objects.new("Cam", cam_data)
        cam.location = (0, -30, 3.30)
        cam.rotation_euler = (math.radians(90), 0, 0)
    elif mode == "minion":
        rotations = [(0, -1.55), (90, -0.52), (180, 0.52), (270, 1.55)]
        build_copies(rotations, 1.0)
        scene.render.resolution_x = 1536
        scene.render.resolution_y = 1024
        cam_data = bpy.data.cameras.new("Cam")
        cam_data.type = "ORTHO"
        cam_data.ortho_scale = 4.4
        cam = bpy.data.objects.new("Cam", cam_data)
        cam.location = (0, -14, 0.95)
        cam.rotation_euler = (math.radians(90), 0, 0)
    elif mode == "side":
        rotations = [(90, 0.0)]
        build_copies(rotations, 3.1)
        scene.render.resolution_x = 700
        scene.render.resolution_y = 1000
        cam_data = bpy.data.cameras.new("Cam")
        cam_data.type = "ORTHO"
        cam_data.ortho_scale = 7.6
        cam = bpy.data.objects.new("Cam", cam_data)
        cam.location = (0, -30, 3.30)
        cam.rotation_euler = (math.radians(90), 0, 0)
    else:  # hero
        scene.render.resolution_x = 1000
        scene.render.resolution_y = 1250
        cam_data = bpy.data.cameras.new("Cam")
        cam_data.type = "PERSP"
        cam_data.lens = 85
        cam = bpy.data.objects.new("Cam", cam_data)
        cam.location = (-6.0, -11.5, 5.6)
        aim(cam, (0, 0, 3.35))

    bpy.context.scene.collection.objects.link(cam)
    scene.camera = cam
    studio()
    compositor_green(glow=True)
    scene.render.filepath = out
    bpy.ops.render.render(write_still=True)
    print("RENDERED " + out)


if __name__ == "__main__":
    main()
