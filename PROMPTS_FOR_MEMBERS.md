# Prompts for Blocky Shorts 2.0.0

Paste these into Claude Code, opened in the Blocky Shorts folder, one at a time. Wait for each step to finish and
look at what Claude shows you before the next one. Change the words in [brackets].

## 1. Install and test (once)
> Read START_HERE.md, CLAUDE.md and SKILL.md. Check my setup (Python, ffmpeg, Blender 5.2) and install what is
> missing with the installer from INSTALL.md (ask me before you install anything). Then run the template test: make
> its plan, run the checks, render it as a half-size draft, assemble it silent with captions, and show me the QA result.

## 2. The idea
> Give me 5 ideas for a [30]-second blocky Short in the "in this world…" format, each with its rule, the hook in the
> first second, the friend at stake, the twist and the ending. Our own characters and world only.

## 3. The script
> Write the script for idea [number], [30] seconds at narration pace, following references/scripts.md. Show me the
> lines and the timing.

## 4. The voice (choose one)
With your own ElevenLabs key (put it in your project's vo/.env.local yourself; Claude never opens it):
> Make the voice-over with ElevenLabs: samples of 3 voices first, then build the one I choose, finish it at -14 LUFS
> and check the words.

With a wav of your own:
> I put my recording in [project]/vo/voice.wav. Get the word timings from it.

No voice:
> Make it silent with captions at narration pace.

## 5. The cast and the world
> Choose the cast and the sets from the library for this story and show me their sheets. Make new ones only if
> nothing fits, in the same blocky family.

## 6. The plan
> Plan the shots on the words: a cut every 1.25-1.5 seconds, the world in the first frame, a close-up for every
> feeling. Show me plan/SHOTS.md.

## 7. Staging, checks and test frames
> Stage every shot in shots.py, run the checks until there are 0 issues, then render one test frame per shot and
> show me a sheet of them.

## 8. Drafts and critics
> Render a half-size draft and assemble it. Run two strict critics on it as in references/critic.md, fix the notes
> they share on test frames, and repeat until the scores stop improving. Show me each draft.

## 9. The final
> Render the final, assemble it with grain and a short fade-out, run QA and show me the MP4, the QA result and 10
> frames from it.

## 10. Save the lessons
> Write down what we learned in this Short that would help the next one: add it to references/pitfalls.md and tell me
> what you added.

## Handy extras
- Faster while blocking: "Render the draft with `--look draft`."
- Fix one shot: "Re-render only S07 as test frames 200, 215."
- After a crash: "Resume the final render."
- Free disk space: "Delete the final PNG frames now that the MP4 passed QA."
