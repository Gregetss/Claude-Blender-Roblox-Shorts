# Voice-over and word timing

## With the user's own ElevenLabs key
The key lives only in the user's `.env.local` (copy `.env.example`) in the voice folder, or in the environment variable
`ELEVENLABS_API_KEY`. **Never open, print or cat it, never ask for it in chat**; the tools read it in code only.
Make `<project>/vo/` with `script_multivoice.txt` (`NARRATOR: text`, one paragraph per line) and `voices.json` (the
chosen voice id). From that folder:
```
PY <skill>/tools/voice/tts_build.py check      # quota and settings (no credits)
PY <skill>/tools/voice/tts_build.py samples    # one short line per role first: let the user pick the voice
PY <skill>/tools/voice/tts_build.py build      # the whole script; asks before spending; caches every turn
PY <skill>/tools/voice/vo_finish.py 1.12       # tempo (pitch kept), first word on frame 0, -14 LUFS
PY <skill>/tools/voice/stt_check.py            # local accuracy check (no key)
```
## With the user's own wav
Any recording works (a phone, Windows' speech, another TTS). Put it at `<project>/vo/voice.wav` with the script at
`vo/script.txt` (one line per sentence or beat).

## Word timing (local, no key)
`PY tools/transcribe.py <project>/vo/voice.wav <project>/vo/script.txt <project>/vo/timings.json` — faster-whisper times
aligned to the script's exact words (one turn per script line). Never give Whisper the script as a prompt; captions use
the script's words, Whisper only gives the times. Then `PY tools/plan_src.py <project>`. Captions are lowercase (the
v1.2 style) except "I" and the names you list in `plan/story.py`: `KEEP_CASE = ["Leo", "Mia"]`.

Test voice without any account: Windows has a free built-in voice (System.Speech); a Mac has `say -o voice.aiff`
(convert with ffmpeg). Good for timing a draft; record or generate the real voice later and re-run the word timing.

Pace: ~260 words per minute, first word at 0.0 s, the picture runs ~0.5-0.9 s past the last word.
