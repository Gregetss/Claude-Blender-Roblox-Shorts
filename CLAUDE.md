# Blocky Shorts 2.0.0 — start here

Read `SKILL.md` first, then `references/` (`scripts.md` and `style.md` before any creative decision, `LOOK.md` and
`DETAIL.md` for the cinema look (the default), `blender.md` for the engine, `render.md` for every command, `critic.md` for the review loop, `voice.md`, `library.md`, `pitfalls.md`).
Then follow the workflow in SKILL.md step by step, showing the user the result at each ★ step.

- Setup check: `tools/blender/` must hold Blender 5.2.4 (`tools/blender/blender.exe --version`, Mac:
  `tools/blender/Blender.app/Contents/MacOS/Blender --version`) and `.venv/` must import faster_whisper; if not, check
  Python, ffmpeg and Blender and run `install.ps1` (Windows) or `install.sh` (Mac) after asking the user (INSTALL.md).
  A finished install also has `tools/bench.json` (written by the installer's last step).
- You do all the Blender work with scripts (`tools/render.py`, `blender/*.py`); the user never opens Blender.
- The cast and sets: `library/CATALOG.md` and its sheets. The pattern for a new Short: `template/`.
- Never open, print or cat any `.env` file, and never ask for an API key in chat: the user's key stays in their
  `.env.local` or environment. Without a key, use any voice-over wav and `tools/transcribe.py`.
- Original only: made-up names on screen (web-check each one), no real brands, games, game avatars, places,
  celebrities or logos. Never upload anything.
- One render at a time: the tools wrap every render in `tools/gpu_lock.py`.
- This folder is the skill `blocky-shorts-2`. If a Blocky Shorts 1.2 skill (`blocky-shorts`, Remotion) is also
  installed, ignore it here: follow this folder's files.
- The member's guide: `START_HERE.md`, `PROMPTS_FOR_MEMBERS.md`.
