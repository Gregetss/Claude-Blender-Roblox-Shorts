# Install Blocky Shorts 2.0.0 (Windows and Mac)

You need about 6 GB of free disk space for the install (Blender ~1.5 GB, Python packages ~1 GB, the speech model
0.5 GB) plus 10-20 GB for renders while you work, an internet connection for the first install, and a GPU that
Blender 5 supports (NVIDIA GTX 10-series or newer, AMD RX 400/500 series (GCN 4) or newer, Intel Arc, or Apple Silicon; tested on an
RTX 4060 Ti 8 GB). Windows 10/11 64-bit, or a Mac with Apple Silicon.

## The easiest way: let Claude do it
Open Claude Code in this folder (the one with `SKILL.md`) and send:
> Read SKILL.md and check my setup: Python, ffmpeg and Blender. Install what's missing.

Claude checks Python, ffmpeg and Blender and runs the installer below for what is missing, asking you before it
installs anything.

## Windows 10/11 (x64): one step
```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```
It prints the time of each step:
1. **Python 3.12** (installed with winget if missing) → a local `.venv` → the pinned packages (`requirements.txt`).
2. **ffmpeg** with winget (`Gyan.FFmpeg`) if it is not on PATH.
3. **Blender 5.2.4**: the official portable zip from `https://download.blender.org/release/Blender5.2/`, checked
   against blender.org's published SHA-256 and the value pinned in the script; a mismatch deletes the download and
   stops. Blender goes into `tools\blender\`. It is never part of this skill: you get it from blender.org under its
   own licence (GPL).
4. **A check**: the template's plan, its numeric checks, two draft frames, and `tools\bench.json` (this PC's speed).
Options: `-SkipBlender` (you already put Blender 5.2.4 in `tools\blender\`), `-SkipFfmpeg`, `-SkipCheck`.

## Mac (Apple Silicon): one step
```bash
bash install.sh
```
Same steps: Python 3.10+ (from python.org or Homebrew; the script tells you if it is missing), `.venv`, ffmpeg with
Homebrew (it asks first), the Blender 5.2.4 dmg for Apple Silicon (`macos-arm64`, SHA-256 checked against
blender.org's published file and a pinned value, `Blender.app` copied into `tools/blender/`), then the check.
**Intel Macs are not supported:** blender.org publishes no Intel build of Blender 5.2 (the installer stops with a
message). Renders use Metal; expect them to take longer than on the RTX test machine on base M-series chips.
**Honest note: Mac is supported but not yet tested on a real Mac.** The installer was read line by line and its
download links and checksum were checked against blender.org. Environment options: `SKIP_BLENDER=1`,
`SKIP_FFMPEG=1`, `SKIP_CHECK=1`.

## How long renders take (measured)
On the test machine: Windows 11, NVIDIA RTX 4060 Ti 8 GB, Blender 5.2.4, the cinema look (the default), the numeric
checks included (every frame in drafts and tests, every 2nd frame in finals), the set built once per run.

| what | template (planet store, 4.5 s) | Say It example (street + space, 22 s) | Clap, a new Short made from the zip (lawn, 90,000 grass blades, 17.6 s) | per 10 s of Short |
|---|---|---|---|---|
| draft (half size, 8 samples) | 94 s | 709 s | 809 s and 563 s (the first shared the GPU) | **3.5-8 min** |
| test (half size, 16 samples, motion blur) | - | 909 s | - | about 7 min |
| final (full size, 32 samples, motion blur) | 301 s | 1,588 s (another job shared the GPU on a second run: 2,091 s) | 1,094 s | **10-12 min** (up to 16 when the GPU is shared) |

So a 60 s Short is about 20-45 min as a draft and **about 70 min as a final** on this card; a 20 s Short about
25 min. A test frame (`still`) takes 10-35 s. `--look draft` is faster (no haze, no depth of field, no detail pass).
Slower GPUs and Macs take longer: the installer writes this machine's speed to `tools/bench.json`.

## Start with Claude
Open Claude Code in this folder and ask, for example:
> Read SKILL.md and make me a 30-second blocky Short: in this world, your shadow says what you really think.

Claude reads `CLAUDE.md`, `SKILL.md` and `references/`, then walks you through: script → voice (samples first) → plan
on the words → cast and sets → checks → test frames → half-size drafts with two critics → final → captions, mix,
−14 LUFS → QA, showing you the result at each step. You never open Blender.

## The voice-over key (only for new voice-overs)
Voice-overs use **your own** ElevenLabs account: copy `.env.example` to `.env.local` in your project's `vo/` folder
(or set `ELEVENLABS_API_KEY`) and put your key there. Never share that file. Everything else (rendering, word timing,
captions, mixing) runs locally without a key. Any wav of your own works too (tested with the free voice built into
Windows), and so does no voice at all: a silent Short with captions.

## If something fails
- "ffmpeg is installed but not on PATH yet": open a new terminal and run the installer again.
- The first render of a set is slower: Blender compiles its shaders once per run.
- Another render running: renders wait for each other (`tools/gpu_lock.py`), including other Blender renders.
- A render log is named in every error message; it holds Blender's full output.
