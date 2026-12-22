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


def run(cmd, timeout=180):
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
            "Download from the official Blender domain and install in a user-owned location."
        )
    else:
        version, probe, err = probe_blender(binary)
        report.update({"status": "ok", "version": version, "probe": probe})
        if err and "Error" in err:
            report["probe_stderr_tail"] = err.splitlines()[-1]
    engines = report.get("probe", {}).get("engines", [])
    report["cycles_available"] = "CYCLES" in engines
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
