---
name: talking-head-editor
description: Full edit of a talking-head video (YouTube 16:9 or Shorts/Reels 9:16) in C:\Users\Deeraj\OneDrive\AII\Boss-Editor — analyze, graphics plan per line with timestamps, 3 style frames, preview + QA sheet, final. Load for any "edit this video" request, together with my-editor (the user's rules) and my-style.
---

# talking-head-editor

Workspace `C:\Users\Deeraj\OneDrive\AII\Boss-Editor`. Always also load **my-editor** (user rules + approval gates) and **my-style** (reference look). Engines: `video-use/` (cuts, grade, subtitles) and `remotion/` (graphics + final render, composition `Edit` driven by `<edit>/edit.json`, schema in `remotion/src/types.ts`).

## Pipeline

1. **Analyze** — `python tools/analyze.py <clip>` (probe, loudness, silences, contact sheet). HDR (iPhone)? Convert first: `python tools/hdr_to_sdr.py <clip> -o <edit>/<clip>_sdr.mp4`.
2. **Transcribe** — Telugu/Tenglish: `python tools/transcribe_diffusion.py <clip>` (Diffusion Studio). English: `python tools/transcribe_whisper.py <clip>`. Then `python video-use/helpers/pack_transcripts.py --edit-dir <edit>`.
3. **Gate** — show the transcript (KEEP / DROP-RETAKE / DROP-NOTE). Wait for "approved".
4. **raw-cut** skill → `edl.json`, 1.1x, -14 LUFS.
5. **Graphics plan** — one line per spoken line with timestamps: what it really says → what picture makes it obvious (counter, grid snap, rising line, before/after, nodes, proof screenshot, B&W giant word). Map graphics to the user's words ("when I say X, show Y"). Pull assets from `06 Assets/broll-library/INDEX.md`, `06 Assets/memes/INDEX.md`, `06 Assets/brand/sfx/INDEX.md` — never invent logos or numbers.
6. **3 style frames** — render with `python tools/render.py qa <edit>/edit.json --at t1 t2 t3` using the user's real words. Wait for a pick.
7. **Gate** — beat sheet approved → "go".
8. **Preview + QA sheet** — `python tools/render.py preview <edit>/edit.json`; QA stills at every graphic; measure loudness. Self-check every cut, caption and sound level (video-use self-eval).
9. **Final** — only after approval: `python tools/render.py final <edit>/edit.json` (4K). Deliver final.mp4, chapters, description, thumbnails.

## Rules

- Text never on the user's face: `python tools/facetrack.py track <clip>` and keep overlays out of face boxes.
- Platform safe zones — 9:16: top 15% and bottom 20% clear (captions sit just above the bottom 20%).
- One music track under the voice (about -20 dB; ~7–8% of voice level), ducked while talking.
- SFX on graphics, not on every word. Cap the count; each SFX tied to something visible.
- Convert HDR first.
- A section re-edit still delivers the full video. Never replace an approved scene — save V2.
- Plans are cheap, renders take time: get approvals before rendering.
- After delivery, offer: "delete previews and cut-outs of this project" (keeps disk free; 100 GB minimum).
