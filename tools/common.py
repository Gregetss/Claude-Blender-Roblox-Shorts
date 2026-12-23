# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""Shared helpers for the tools (never imports bpy): where Blender is, and running it headless through the GPU lock
with its full output in a log file."""
import os
import platform
import subprocess
import sys
import time

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(SKILL, "tools")
BLENDER_DIR = os.path.join(SKILL, "blender")


def blender_exe():
    """BLOCKY_BLENDER (env) > tools/blender/ (installed by install.ps1 / install.sh) > blender on PATH"""
    env = os.environ.get("BLOCKY_BLENDER")
    if env and os.path.exists(env):
        return env
    if platform.system() == "Darwin":
        p = os.path.join(SKILL, "tools", "blender", "Blender.app", "Contents", "MacOS", "Blender")
    elif os.name == "nt":
        p = os.path.join(SKILL, "tools", "blender", "blender.exe")
    else:
        p = os.path.join(SKILL, "tools", "blender", "blender")
    if os.path.exists(p):
        return p
    import shutil
    w = shutil.which("blender")
    if w:
        return w
    raise SystemExit("Blender not found: run install.ps1 (Windows) or install.sh (Mac), or set BLOCKY_BLENDER")


def run_blender(script, args, log, gpu=True):
    """blender -b --factory-startup --python-exit-code 1 -P <script> -- <args>, through the GPU lock, output to log"""
    cmd = [blender_exe(), "-b", "--factory-startup", "--python-exit-code", "1", "-P", script, "--"] + [str(a) for a in args]
    if gpu:
        cmd = [sys.executable, os.path.join(TOOLS, "gpu_lock.py"), "--"] + cmd
    os.makedirs(os.path.dirname(os.path.abspath(log)), exist_ok=True)
    t0 = time.time()
    with open(log, "w", encoding="utf-8", errors="replace") as f:
        rc = subprocess.call(cmd, stdout=f, stderr=subprocess.STDOUT)
    dt = time.time() - t0
    if rc != 0:
        tail = open(log, encoding="utf-8", errors="replace").read()[-1500:]
        raise SystemExit(f"Blender failed ({rc}) after {dt:.1f} s; log: {log}\n{tail}")
    return dt
