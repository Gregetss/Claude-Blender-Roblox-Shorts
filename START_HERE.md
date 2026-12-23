# Start here: Blocky Shorts 2.0.0

**What it is.** A Claude Code skill that makes vertical "in this world…" Shorts (1080×1920, 30 fps) with blocky toy
characters: our own characters, worlds and stories, a hard cut every ~1.4 s on the words, a camera that never rests.
Claude writes the script with you, plans the shots, builds the scenes and renders every frame in **Blender 5.2**
with a photographed, cinematic look. You never open Blender: Claude drives it with scripts and shows you the result
at every step.

**What you need**
- **Windows 10 or 11 (64-bit)**, or a **Mac with Apple Silicon** (M1 or newer). Intel Macs can't run it: Blender 5.2
  has no Intel Mac build. Mac support is written and reviewed but **not yet tested on a real Mac**.
- A graphics card that Blender 5 supports: NVIDIA (GTX 10-series or newer), AMD (RX 400/500 series, GCN 4, or newer) or Intel Arc on
  Windows; any Apple Silicon Mac. Tested on an NVIDIA RTX 4060 Ti 8 GB.
- About **6 GB free** for the install (Blender ~1.5 GB, Python packages ~1 GB, the speech model 0.5 GB) and
  **10-20 GB** for renders while you work (finals are PNG frames; delete them once the MP4 passes QA).
- Claude Code, and an internet connection for the first install (Blender comes from blender.org, packages from PyPI).
- Optional: an ElevenLabs account of your own for voice-overs. Without one you can make silent Shorts with captions,
  or use any wav you record.

**Install and test (the first prompt).** Unzip this folder anywhere (not inside another project), open Claude Code
in it (the folder with `SKILL.md`), and paste:

> Read START_HERE.md, CLAUDE.md and SKILL.md. Check my setup (Python, ffmpeg, Blender 5.2) and install what is
> missing with the installer from INSTALL.md (ask me before you install anything). Then run the template test: make
> its plan, run the checks, render it as a half-size draft, assemble it silent with captions, and show me the QA result.

**What happens next**
1. Claude checks Python, ffmpeg and Blender and asks before it installs anything. The installer downloads Blender
   5.2.4 from blender.org (about 400 MB, checked against blender.org's SHA-256) into `tools/blender/`, and makes a
   private Python in `.venv/`. 10-20 minutes the first time.
2. It renders the 4.5 s template (the planet store) as a half-size draft and assembles it silent with captions:
   `template/out/short_draft.mp4`, with `qa.json` and a shot sheet next to it. QA PASS means everything works.
3. Then make your own Short with the prompts in `PROMPTS_FOR_MEMBERS.md`, one step at a time: idea, script, voice,
   cast and world, plan, test frames and critics, final.

Times on the test machine (RTX 4060 Ti 8 GB) are in `INSTALL.md`: plan on 3.5-8 minutes of draft and 10-12 minutes of
final rendering for every 10 seconds of Short.

**Good to know**
- Everything renders locally. Nothing is uploaded. No key is needed except your own ElevenLabs key for new
  voice-overs, which stays in your own `.env.local` (Claude never opens it).
- Our characters and worlds only: no game characters, logos or names. Every word on a sign is invented and checked.
- Music and sound effects are not included: add only files you hold a licence for.
- Already using Blocky Shorts 1.2? Read `UPGRADING_FROM_1.2.md`: 2.0 is a separate skill and both can stay installed.
