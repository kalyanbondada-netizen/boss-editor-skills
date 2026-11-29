---
name: adobe-handoff
description: Build an approved C:\Users\Deeraj\OneDrive\AII\Boss-Editor edit inside Premiere Pro (sequence with real cuts, zoom keyframes, markers, music/SFX tracks) and After Effects (one comp per graphic, captions, look), then open both. Use ONLY when the user explicitly says to edit in Premiere Pro / After Effects / "the Adobe tools". Normal edits stay in code (talking-head-editor).
---

# Adobe hand-off (only when asked)

The default editor is code (Remotion + FFmpeg). Use this skill only after the user says to edit in Premiere Pro or After Effects. Never use DaVinci Resolve for it.

The approval flow doesn't change: transcript → plan → approval come first. This skill only decides **where** the approved edit is built.

## Steps
1. Make sure the video has `edit/edl.json` (cuts) and `edit/edit.json` (music, SFX files, caption words).
2. Write `edit/adobe/handoff.json` from the approved plan. Copy the shape of
   `02 My Channel/Reels/2026-10-15_first-english-with-claude/edit/adobe/handoff.json`:
   - `zoom.segments` (one `[start, end]` scale per EDL range), `zoom.punch` (`[time, amount]`)
   - `sfx`: `{key, at, volume, attack, why}`, where `key` is a key in `edit.json` `sfx`
   - `graphics`: `{name, from, to, why, out, layers[]}`. Layer types: `text` (optional `box`), `row` (centred line-up of
     text / `arrow` / `bars`), `rect`, `circle`, `arrow`, `check`, `card`, `null` (group, children use `parent`).
     Animations (`anim`, combine with `+`): `rise`, `wobble`, `fadeup`, `slidein`, `pop`, `stamp`, `grow`, `track`, `ring`,
     `shake`, `bob`. Times inside a graphic are local seconds (`at`). Every `why` becomes a Premiere marker.
   - `captions.hide`: windows where cards cover the captions.
3. Tell the user to close Chrome/Edge (8 GB RAM), then run:
   `python tools/adobe_handoff.py "<category>/<name>"`
   After Effects opens, builds the comps, renders them with alpha into `edit/adobe/graphics/`, and saves the `.aep`.
   Then Premiere opens `edit/adobe/<title>.xml`.
4. Point the user to `edit/adobe/LEARN.md` (tracks, markers, try-it-yourself steps) and log the run in `project.md`.

## Notes
- The user has declined screen-control access: don't drive the apps with computer use. The tool needs no clicking.
- After Effects scripts can't write files (the Preferences > Scripting setting is off), so the tool waits for the `.aep` file to appear.
- Fonts: Anton, Montserrat, Poppins and Inter are installed (see `06 Assets/brand/fonts/INDEX.md`). Impact and Arial Black are only a fallback.
- Telugu text in After Effects needs Preferences > Type > South Asian and Middle Eastern text engine.
- `--skip-ae` reuses existing renders. `--no-premiere` writes the XML without opening Premiere.
