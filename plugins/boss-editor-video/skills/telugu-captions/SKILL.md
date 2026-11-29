---
name: telugu-captions
description: Word-by-word Telugu/Tenglish captions in the user's own spelling for C:\Users\Deeraj\OneDrive\AII\Boss-Editor videos. The user's script is the caption text; the audio only gives timing (local whisper.cpp, Telugu mode). Use whenever captions are needed for Telugu or Tenglish speech.
---

# telugu-captions

## Principle

- The user's script is the caption text — Telugu words in English letters (Tenglish). **Never translate it, never fix the spelling.**
- The audio only gives the timing.

## Timing source

- **whisper.cpp, local and free**: `python tools/transcribe_whisper.py <clip> --language te`. Its Telugu words are rough; that's fine because only the timing is used, the words come from the script. Ask the user before every transcription; never transcribe until asked.
- Diffusion Studio is not used any more (the user won't pay for credits, 2026-11-05).
- No ElevenLabs key is set up. If the user later adds one, they put `ELEVENLABS_API_KEY=` in `C:\Users\Deeraj\OneDrive\AII\Boss-Editor\video-use\.env` themselves. Never ask them to paste a key in chat.

## Per video

1. Get the clip path and the user's script (Tenglish caption text).
2. Transcribe (after the user's OK).
3. `python tools/alignscript.py <edit>/transcripts/<clip>.json <script.txt> -o <edit>/captions.json --srt <edit>/captions.srt`.
4. Report every line listed as "said differently" and ask how to caption it.
5. Put `captions.json` into `edit.json` → `captions`. Style per my-editor:
   - Clean borderless captions, word by word.
   - Reels: one word at a time, centre low.
   - YouTube: a small word over one big keyword.
6. Telugu timing can slip a beat. When the user names the word, re-anchor it by editing that entry's `startMs` / `endMs`.

## Never

- Generate music or SFX with ElevenLabs (or any paid generator). Use the libraries in `06 Assets/brand/music` and `06 Assets/brand/sfx`.
