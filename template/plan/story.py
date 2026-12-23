# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
# The template's story (silent, 4.5 s): shots anchored to seconds. A voiced Short anchors them to words instead:
# ("S01", (line, "word", nth), "store", "what we see") with vo/timings.json from tools/transcribe.py.
TITLE = "Template: the planet store"
DURATION = 4.5
SHOTS = [
    ("S01", 0.0, "store", "the kid and the dad walk down the aisle toward us, planets glowing on the shelves"),
    ("S02", 1.5, "store", "close-up: the kid sees something, curious, then lights up"),
    ("S03", 3.0, "store", "close-up: the dad's shock, antennae straight up"),
]
CAPTIONS = [
    {"text": "in this store,", "a": 0.0, "b": 1.5},
    {"text": "planets", "a": 1.5, "b": 3.0},
    {"text": "talk back", "a": 3.0, "b": 4.5},
]
