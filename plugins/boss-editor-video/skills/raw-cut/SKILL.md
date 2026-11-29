---
name: raw-cut
description: First-pass cut of a talking-head take in C:\Users\Deeraj\OneDrive\AII\Boss-Editor — tight pauses, fillers and false starts removed, repeated line keeps the LATER take, cut only at real silence, never clip a word, 1.1x speed applied last, voice at -14 LUFS. Use when the user says "raw cut", "cut the pauses", "remove retakes", or as step 1 of talking-head-editor.
---

# raw-cut

Workspace: `C:\Users\Deeraj\OneDrive\AII\Boss-Editor`. Tools in `tools/`, engine rules in `video-use/SKILL.md` (Hard Rules apply). User rules in `.claude/skills/my-editor/SKILL.md` win.

## Steps

1. Transcript must exist and be approved by the user (my-editor gate). Telugu/Tenglish → `python tools/transcribe_diffusion.py <clip>`; English → `python tools/transcribe_whisper.py <clip>` (free, local).
2. `python tools/cut.py <edit>/transcripts/<clip>.json --source <clip>` → `<edit>/edl.json`. It lists every drop with a reason.
3. Read `dropped` and the ranges against `takes_packed.md`. Fix by hand where the heuristic was wrong.
4. Render the cut: `python video-use/helpers/render.py <edit>/edl.json -o <edit>/preview.mp4 --preview`.
5. Speed 1.1x is applied **last** (after the cut, before graphics): `ffmpeg -i preview.mp4 -filter_complex "[0:v]setpts=PTS/1.1[v];[0:a]atempo=1.1[a]" -map [v] -map [a] cut_1.1x.mp4`.
6. Voice: `python tools/audio_polish.py <in> -o <out> --lufs -14` (Reels: `--lufs -10`).

## Rules

- Tight pauses: gaps > 0.35 s are tightened; cut only inside real silence (≥ 150 ms), 50 ms before / 80 ms after a kept word.
- Remove fillers (um, uh, hmm…) and false starts.
- Repeated line → keep the LATER take. "again" spoken = retake cue: the take before it is dropped.
- No split-second leftovers (no kept range shorter than 0.4 s).
- Never clip a word. Snap every edge to a word boundary.
- 30 ms audio fades at every segment boundary (video-use Hard Rule 3).
- Raw footage is never touched; all outputs in `<video>/edit/`.
