# The critic loop

Every review round is judged by **independent critics** (fresh sub-agents with no shared context), never by the
author. One critic's score moves ±1-2 points between rounds on an unchanged film, so use **two critics per round** and
track their mean; never chase a single ±1 swing.

## The packet (only our own material)
- The half-size draft MP4 and its shot sheet (`tools/shot_sheet.py`); 20 frames at full size (`render.py ... still
  --frames`), weighted to flagged shots and accents; the script with word timings (`plan/SHOTS.md`); `out/qa.json`;
  `check_report.json`; `references/style.md` and `references/scripts.md` as the target.
- Never third-party frames, other creators' videos or their names.

## The brief (give it unchanged every round)
You are a strict reviewer of a vertical animated Short with blocky toy characters. Find problems, don't praise. Score
1-10 for: story/timing, characters (on model, readable at phone size, faces acting), motion (smooth, nobody frozen,
no jitter, hands and props in contact), light (shaping, mood, faces readable), world (density, made-up words only),
camera (framing, face above the caption band, push-ins, cut rhythm, geography), effects (fire, smoke, tears, physics
believable), captions. For every problem give the shot, the frame, what is wrong and a concrete fix. Hard fails: any
real brand, logo, game avatar or lookalike, real landmark or celebrity; a face cut by the frame or under the captions;
a frozen hold; a lens inside an object. End with the five most important fixes and one line
`SCORES: story=N chars=N motion=N light=N world=N camera=N fx=N captions=N`.

## Rules (lessons from earlier rounds)
1. Verify each item on full frames before fixing (critics are wrong sometimes); fix the critics' **shared** notes first.
2. Check every fix on a **test frame** before any full render; render rounds at half size (`draft`).
3. Change one approach at a time; if something fails three times, drop it.
4. Keep the cut rhythm (~1.25-1.5 s): a fix that adds cuts can lower the score.
5. Re-run `--check` and the QA on every round.
6. After ~4-10 rounds scores plateau; stop and show the owner instead of spending renders on ±1 swings.
7. When shared engine code changes, re-render 3 frames of an earlier Short with its original settings and compare
   (mean pixel difference within the noise of two renders) before trusting the change.

## The cinema look: extra things to check (2.0.0)
Judge drafts in the cinema look (the `draft` preset keeps it; only `--look draft` drops it). On top of the brief:
- focus: the face (or the lens subject) is sharp at f/2.8; the background soft but readable; a rack focus lands;
  nothing soft behind glass (blended glass writes depth)
- light: a rim on every subject from the cheated sun; faces never washed out by a sun right behind them, a practical
  light near the lens, or glass; no frame blown white; the darkest shot still reads on a phone
- haze: depth in wides; never a white wall over the action (smoke, dust)
- the operator: alive, never shaky on a close-up; the 180 degree shutter smears fast moves, never faces
- glass: the dome reads on a bright sky (a tinted edge), no speckle in wides, hidden in close-ups through it
- captions: every word readable over the brightest frame behind it; never a line jump during the pop
- detail: folds, hair, stitching read as cloth and hair (not wood grain or carving)
