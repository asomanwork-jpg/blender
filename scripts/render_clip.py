"""Render a contact sheet of key frames for one animation clip.

blender -b -P scripts/render_clip.py -- --blend work/witch_anim.blend \
        --clip Witch_Walk --frames 1,6,11,17,22,27 --out work/walk.png [--samples 16]
"""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from render_views import aim, arg, compositor_green, studio


def main():
    blend = os.path.abspath(arg("--blend", "work/witch_anim.blend"))
    clip = arg("--clip", "Witch_Idle")
    frames = [int(f) for f in arg("--frames", "1").split(",")]
    out = os.path.abspath(arg("--out", "work/clip.png"))
    samples = int(arg("--samples", "16"))
    res = int(arg("--res", "380"))

    bpy.ops.wm.open_mainfile(filepath=blend)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "Filmic"
    scene.view_settings.look = "Medium High Contrast"
    scene.render.resolution_x = res
    scene.render.resolution_y = int(res * 1.4)
    scene.render.image_settings.file_format = "PNG"

    rig = bpy.data.objects["Witch_Rig"]
    act = bpy.data.actions[clip]
    rig.animation_data.action = act

    mesh = bpy.data.meshes.new("Floor")
    mesh.from_pydata([(-14, -14, 0), (14, -14, 0), (14, 14, 0), (-14, 14, 0)], [],
                     [(0, 1, 2, 3)])
    mesh.update()
    floor = bpy.data.objects.new("Floor", mesh)
    floor.is_shadow_catcher = True
    scene.collection.objects.link(floor)

    cam_data = bpy.data.cameras.new("Cam")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = 8.2
    cam = bpy.data.objects.new("Cam", cam_data)
    cam.location = (-6.5, -12.0, 3.6)
    aim(cam, (0, 0, 3.3))
    scene.collection.objects.link(cam)
    scene.camera = cam
    studio()
    compositor_green(glow=True)

    tiles = []
    tmp = os.path.join(os.path.dirname(out), "_tile.png")
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath = tmp
        bpy.ops.render.render(write_still=True)
        img = bpy.data.images.load(tmp)
        w, h = img.size
        px = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)
        tiles.append(px)
        bpy.data.images.remove(img)

    sheet = np.concatenate(tiles, axis=1)
    h, w, _ = sheet.shape
    out_img = bpy.data.images.new("sheet", width=w, height=h, alpha=True)
    out_img.pixels = sheet.reshape(-1).tolist()
    out_img.filepath_raw = out
    out_img.file_format = "PNG"
    out_img.save()
    if os.path.exists(tmp):
        os.remove(tmp)
    print("SHEET " + out + " frames=" + str(frames))


if __name__ == "__main__":
    main()
