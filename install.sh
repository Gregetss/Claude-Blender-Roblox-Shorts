#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 the Blocky Shorts authors. Adapted from the Inkwell Boulevard 1.0.2 installer and released
# under the MIT licence by its copyright holder.
# Blocky Shorts 2.0.0 - one-step installer for macOS on Apple Silicon (M1 or newer).   Run from the skill folder:  bash install.sh
# It: (1) checks Python 3.10+ (python.org or Homebrew), makes .venv and installs the pinned packages;
#     (2) installs ffmpeg with Homebrew if it is missing (asks first);
#     (3) downloads the official Blender 5.2.4 dmg (macos-arm64) from download.blender.org, checks its SHA-256 against
#         blender.org's published checksum file, copies Blender.app into tools/blender/;
#     (4) renders the template's first frames as a check and writes tools/bench.json (this Mac's render speed).
# Nothing is uploaded anywhere. No API key is needed to install. NOTE: written for macOS but not yet tested on a real
# Mac. Blender 5.2 has no build for Intel Macs (blender.org publishes macos-arm64 only), so Intel Macs are not supported.
set -euo pipefail
cd "$(dirname "$0")"
ROOT="$(pwd)"
T0=$(date +%s)
step() { printf '\n== %s\n' "$1"; }

step "Python 3.10+ and the pinned packages"
PY=""
for c in python3.12 python3.13 python3.11 python3.10 python3; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)'; then PY="$c"; break; fi
done
if [ -z "$PY" ]; then
  echo "Python 3.10+ not found. Install it from https://www.python.org/downloads/macos/ (or: brew install python@3.12), then run install.sh again."
  exit 1
fi
[ -x .venv/bin/python ] || "$PY" -m venv .venv
.venv/bin/python -m pip install --upgrade pip --quiet
.venv/bin/python -m pip install -r requirements.txt --quiet
echo "venv ready: .venv"

if [ "${SKIP_FFMPEG:-0}" != "1" ]; then
  step "ffmpeg"
  if command -v ffmpeg >/dev/null 2>&1; then
    echo "ffmpeg already on PATH: $(command -v ffmpeg)"
  elif command -v brew >/dev/null 2>&1; then
    read -r -p "ffmpeg is missing. Install it with Homebrew now? [y/N] " a
    if [ "$a" = "y" ] || [ "$a" = "Y" ]; then brew install ffmpeg; else echo "Skipped: install ffmpeg yourself."; exit 1; fi
  else
    echo "ffmpeg is missing and Homebrew is not installed: see https://brew.sh, then: brew install ffmpeg"; exit 1
  fi
fi

if [ "${SKIP_BLENDER:-0}" != "1" ]; then
  step "Blender 5.2.4 from download.blender.org"
  VER=5.2.4
  if [ "$(uname -m)" != "arm64" ]; then
    echo "This Mac has an Intel processor. Blender 5.2 runs on Apple Silicon Macs only (blender.org publishes no Intel"
    echo "build of 5.2), so Blocky Shorts 2.0 cannot run here. Use a Windows PC or an Apple Silicon Mac."
    exit 1
  fi
  ARCH=arm64
  DMG="blender-$VER-macos-$ARCH.dmg"
  BASE="https://download.blender.org/release/Blender5.2"
  DEST="$ROOT/tools/blender"
  if [ -x "$DEST/Blender.app/Contents/MacOS/Blender" ]; then
    echo "Blender already in tools/blender"
  else
    TMP="$ROOT/tools/_download"; mkdir -p "$TMP" "$DEST"
    echo "Downloading $BASE/$DMG (about 400 MB)..."
    curl -L --fail -sS -o "$TMP/$DMG" "$BASE/$DMG"
    PUB=$(curl -sSL --fail "$BASE/blender-$VER.sha256" | awk -v f="$DMG" '$2==f || $2=="*"f {print $1}' | sed -n 1p)  # sed reads all input: no SIGPIPE under pipefail
    ACT=$(shasum -a 256 "$TMP/$DMG" | awk '{print $1}')
    echo "SHA-256 published: $PUB"; echo "SHA-256 download : $ACT"
    PINNED=e73d564f97061b2496ccc5a0bd738937d2d3d0acae23621a00bbc7534dfd135f  # blender-5.2.4.sha256 on blender.org
    if [ -z "$PUB" ] || [ "$PUB" != "$ACT" ] || [ "$ACT" != "$PINNED" ]; then
      rm -f "$TMP/$DMG"; echo "SHA-256 mismatch: the download is not the official Blender $VER; it was deleted, nothing was installed."; exit 1
    fi
    MNT=$(hdiutil attach -nobrowse -readonly "$TMP/$DMG" | awk -F'\t' '/\/Volumes\//{print $NF}' | tail -1)
    cp -R "$MNT/Blender.app" "$DEST/"
    hdiutil detach "$MNT" -quiet
    rm -rf "$TMP"
  fi
  "$DEST/Blender.app/Contents/MacOS/Blender" -b --factory-startup --version 2>/dev/null | sed -n 1p  # head -1 would SIGPIPE Blender and stop the script (pipefail)
fi

if [ "${SKIP_CHECK:-0}" != "1" ]; then
  step "Check: the template's plan, numeric checks and two draft frames"
  .venv/bin/python -I tools/plan_src.py template
  .venv/bin/python -I tools/render.py template draft --frames 30,70
  .venv/bin/python -I tools/bench.py
fi
step "Done in $(( $(date +%s) - T0 )) s (Blocky Shorts $(cat VERSION))"
echo "Next: open Claude Code in this folder and ask for a Short (see INSTALL.md, 'Start with Claude')."
