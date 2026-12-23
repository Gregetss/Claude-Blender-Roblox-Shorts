# Third-party notices

This skill's own files are under the MIT licence (`LICENSE`), except `blender/` and every file that imports bpy (runs inside Blender): `template/shots.py` and `examples/*/shots.py`, each marked GPL-3.0-or-later in its header, which are
GPL-3.0-or-later (`blender/LICENSE`). The items below are third-party code, assets or tools, each under its own licence.

| Item | Author | Licence | Where |
|---|---|---|---|
| Poppins (Bold, ExtraBold) | Indian Type Foundry | SIL Open Font License 1.1 (`assets/fonts/OFL-Poppins.txt`); not covered by MIT | `assets/fonts/` |
| Mulberry32 PRNG (as published by bryc; ported to Python) | Tommy Ettinger | CC0 1.0 (credited as a courtesy) | `blender/engine/planets.py` |
| `gpu_lock.py`, `transcribe.py`, `measure.py`, `compare.py`, `flicker.py`, `analyze_pacing.py`, `shot_sheet.py`, `critic.py`, `region_flicker.py`, the story formula and style references | Blocky Shorts v1.2 authors | MIT | `tools/`, `references/` |
| Installers, voice tools, mastering loop, render settings and physics baking adapted from Inkwell Boulevard 1.0.2 | the Inkwell Boulevard authors | released under MIT (installers, voice and assembly tools) and GPL-3.0-or-later (`blender/` code) by the copyright holder | `install.ps1`, `install.sh`, `tools/voice/`, `tools/assemble.py`, `blender/engine/core.py`, `blender/engine/physics.py` |
| CC0 textures (17 sets, 1K JPEG) and models (10, glTF with 1K textures) | Poly Haven | CC0 1.0 (public domain); each listed below and in `assets/cc0/LICENSES.md` | `assets/cc0/` |

Not bundled (installed separately, each under its own licence):
- **Blender 5.2.4** (GNU GPL), downloaded from download.blender.org by the installer and checked by SHA-256.
- **Python packages** pinned in `requirements.txt` (faster-whisper MIT, ctranslate2 MIT, numpy BSD, Pillow MIT-CMU,
  PyAV BSD, huggingface_hub Apache-2.0, onnxruntime MIT, and their dependencies), installed into `.venv` by pip.
- **ffmpeg** (LGPL/GPL builds), installed by winget or Homebrew.
- **Whisper model weights** (MIT), downloaded once by faster-whisper from Hugging Face.
- **Text-to-speech**: the user's own ElevenLabs account and key, under ElevenLabs' terms.

No music or sound effects ship with the skill. Every other texture is procedural (shader nodes or numpy).

## CC0 assets and their sources

Textures (Poly Haven, CC0 1.0):
- `assets/cc0/textures/asphalt_02/`: https://polyhaven.com/a/asphalt_02
- `assets/cc0/textures/checkered_pavement_tiles/`: https://polyhaven.com/a/checkered_pavement_tiles
- `assets/cc0/textures/clay_roof_tiles/`: https://polyhaven.com/a/clay_roof_tiles
- `assets/cc0/textures/concrete_floor_01/`: https://polyhaven.com/a/concrete_floor_01
- `assets/cc0/textures/concrete_pavement/`: https://polyhaven.com/a/concrete_pavement
- `assets/cc0/textures/cotton_jersey/`: https://polyhaven.com/a/cotton_jersey
- `assets/cc0/textures/denim_fabric/`: https://polyhaven.com/a/denim_fabric
- `assets/cc0/textures/leather_white/`: https://polyhaven.com/a/leather_white
- `assets/cc0/textures/painted_metal_shutter/`: https://polyhaven.com/a/painted_metal_shutter
- `assets/cc0/textures/plastered_wall_04/`: https://polyhaven.com/a/plastered_wall_04
- `assets/cc0/textures/rough_linen/`: https://polyhaven.com/a/rough_linen
- `assets/cc0/textures/square_tiles_03/`: https://polyhaven.com/a/square_tiles_03
- `assets/cc0/textures/terrazzo_tiles/`: https://polyhaven.com/a/terrazzo_tiles
- `assets/cc0/textures/terry_cloth/`: https://polyhaven.com/a/terry_cloth
- `assets/cc0/textures/white_stucco_02/`: https://polyhaven.com/a/white_stucco_02
- `assets/cc0/textures/wood_floor_deck/`: https://polyhaven.com/a/wood_floor_deck
- `assets/cc0/textures/wood_planks/`: https://polyhaven.com/a/wood_planks

Models (Poly Haven, CC0 1.0):
- `assets/cc0/models/cardboard_box_01/`: https://polyhaven.com/a/cardboard_box_01
- `assets/cc0/models/fire_hydrant/`: https://polyhaven.com/a/fire_hydrant
- `assets/cc0/models/metal_trash_can/`: https://polyhaven.com/a/metal_trash_can
- `assets/cc0/models/painted_wooden_bench/`: https://polyhaven.com/a/painted_wooden_bench
- `assets/cc0/models/planter_box_01/`: https://polyhaven.com/a/planter_box_01
- `assets/cc0/models/planter_box_02/`: https://polyhaven.com/a/planter_box_02
- `assets/cc0/models/potted_plant_01/`: https://polyhaven.com/a/potted_plant_01
- `assets/cc0/models/potted_plant_02/`: https://polyhaven.com/a/potted_plant_02
- `assets/cc0/models/potted_plant_04/`: https://polyhaven.com/a/potted_plant_04
- `assets/cc0/models/utility_box_01/`: https://polyhaven.com/a/utility_box_01

