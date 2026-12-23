# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
# "The Planet That Talks Back" (the v1.2 worked example), ported unchanged: 49 shots anchored to words of the
# voice-over. The voice-over is not included (it belongs to its author): bring your own reading of the script and
# run tools/transcribe.py to make vo/timings.json, then tools/plan_src.py.
TITLE = "The Planet That Talks Back"
TAIL = 0.6
SHOTS = [
    # id,   anchor,                     set,     what we see
    ("S01", (1, "in", 1), "store", "HOOK at 0.0 s: kid + dad walk the aisle, kid's face 3/4, planets glowing on the shelves, price tags in frame"),
    ("S02", (1, "aliens", 1), "store", "close-up: the kid looks up in wonder, a planet's glow on the face"),
    ("S03", (1, "planets", 1), "store", "wide, high: the whole store, shelves of planets, a big window onto space, the PLANET SHOP sign"),
    ("S04", (2, "big", 1), "store", "low angle: the dad looks up at a huge gas giant on a stand"),
    ("S05", (2, "shiny", 1), "store", "close-up: the kid beside a chrome planet, seeing his own reflection"),
    ("S06", (2, "ones", 3), "store", "medium: a ringed planet spins on a shelf, the kid points"),
    ("S07", (3, "saturn", 1), "store", "insert: the ringed gold planet with its tag SATURN $9,999,999"),
    ("S08", (3, "fortune", 1), "store", "close-up: the dad's shock (mouth O, antennae straight up)"),
    ("S09", (3, "jupiter", 1), "store", "insert: the striped giant, a tiny storm crackling on it, tag FREE STORMS!"),
    ("S10", (3, "storms", 1), "store", "close-up: the kid laughs as the little lightning flickers on his face"),
    ("S11", (4, "but", 1), "store", "medium: the kid crouches by the bottom shelf, curious"),
    ("S12", (4, "earth", 2), "store", "low by the floor: a small dusty Earth on the bottom shelf among junk"),
    ("S13", (4, "planet", 1), "store", "high 3/4: the kid kneeling at the bottom shelf, the dad behind looking down"),
    ("S14", (5, "ninety-nine", 1), "store", "insert: the big paper 99¢ tag next to the dusty Earth"),
    ("S15", (6, "an", 1), "store", "medium: the dad picks Earth up and holds it in his palm"),
    ("S16", (6, "and", 1), "store", "close-up: the dad, one brow up, turns toward the counter"),
    ("S17", (7, "the", 1), "store", "medium: the little seller behind the counter leans in over it"),
    ("S18", (7, "whispered", 1), "store", "close-up: the seller, hand by his mouth, sly eyes"),
    ("S19", (8, "it", 1), "store", "macro: Earth in the dad's hand, tiny city lights twinkling"),
    ("S20", (8, "humans", 1), "store", "close-up: the dad's shock"),
    ("S21", (9, "the", 1), "store", "medium: the dad puts Earth back on the bottom shelf"),
    ("S22", (9, "too", 1), "store", "close-up: the dad shakes his head, arms crossed"),
    ("S23", (10, "but", 1), "store", "close-up: the kid hugs Earth to his chest"),
    ("S24", (10, "fallen", 1), "store", "medium-close: the kid holds Earth up, heart eyes, sparkles"),
    ("S25", (11, "so", 1), "store", "wide: dad and kid walk to the door, the kid carries Earth in a glass jar"),
    ("S26", (11, "earth", 1), "store", "close: the jar in the kid's arms, Earth bobbing inside, the kid's happy face above"),
    ("S27", (12, "and", 1), "home", "the kid's room at night: the jar on the windowsill, the kid's face close beside it"),
    ("S28", (12, "human", 1), "jar", "macro through the glass: Earth turns, tiny houses and lights on it"),
    ("S29", (13, "they", 1), "earth", "down on Earth: tiny blocky houses pop up out of the grass (cities)"),
    ("S30", (13, "they", 2), "earth", "two humans tug-of-war over a sandwich on a lawn"),
    ("S31", (13, "they", 3), "earth", "a red car with a rocket flame shoots up into the sky"),
    ("S32", (13, "just", 1), "home", "close-up: the kid at the jar, head tilted, the little car floating past inside the glass"),
    ("S33", (14, "every", 1), "home", "wide room at night: kid at the round window, the jar glowing on the sill"),
    ("S34", (14, "kid", 1), "home", "close-up: the kid, chin on his hands, the jar's glow on his face"),
    ("S35", (14, "through", 1), "home", "from outside the round window: kid and jar inside, stars around"),
    ("S36", (15, "until", 1), "jar", "macro: Earth's night side, city lights blink"),
    ("S37", (15, "humans", 1), "earth", "night on Earth: humans on a hill shine flashlights up at the sky"),
    ("S38", (16, "it", 1), "jar", "glowing letters rise from Earth inside the jar: IS ANYONE OUT THERE?"),
    ("S39", (16, "anyone", 1), "home", "close-up: the kid reads it, eyes wide"),
    ("S40", (17, "the", 1), "home", "close-up: the kid's slow smile"),
    ("S41", (17, "and", 1), "home", "medium: the kid holds a hand-written card HI! up to the glass"),
    ("S42", (18, "the", 1), "store2", "next day: the seller at the counter flips through a big catalog"),
    ("S43", (18, "looked", 1), "store2", "insert: the catalog page, Earth, 99¢"),
    ("S44", (19, "earth", 1), "store2", "close-up: the seller's shock"),
    ("S45", (19, "cents", 1), "store2", "insert: the tag flips from 99¢ to PRICELESS"),
    ("S46", (20, "because", 1), "store2", "wide: a crowd of aliens squeezed in at the door, all pointing at the Earth poster"),
    ("S47", (20, "every", 1), "space", "outside: flying saucers queue up in space to the shop's door"),
    ("S48", (20, "wanted", 1), "home", "the kid hugs the jar on the windowsill, smiling; Earth's lights blink"),
    ("S49", (20, "talks", 1), "jar", "macro: Earth in the jar, its little lights blink HI back (end)"),
]

TAGS = [
    # (line, word, text, on-object note)
    (3, "saturn", "SATURN $9,999,999", "price tag on the ringed gold planet"),
    (3, "jupiter", "FREE STORMS!", "tag on the striped giant"),
    (5, "ninety-nine", "99¢", "big paper price tag beside the dusty Earth on the bottom shelf"),
    (16, "is", "IS ANYONE OUT THERE?", "glowing letters inside the jar"),
    (19, "cents", "PRICELESS", "the flipped price tag"),
]
