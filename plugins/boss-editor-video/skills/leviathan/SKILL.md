---
name: leviathan
description: Reference engine and production method for a cel-anime film rendered entirely in code with three.js (no video or image model) - the open-source LEVIATHAN short (83 s, 39 shots). Use when the user wants an anime-style / cel-shaded / "theatrical anime" animated short, an AI-remake where characters must really animate (run, fly, fight) instead of parallax stills, giant robots / monsters / ships / ocean / underwater / lightning / splash FX in code, a deterministic headless-Chrome frame render to MP4, or wants to split a coded film across parallel agent "departments" with a production contract. Film output only - never load it to build a website.
---

# LEVIATHAN: coded cel-anime films

Source: https://github.com/0xCodez/leviathan (MIT code; story/shots/designs follow a short by AHMII and are NOT covered by
the licence, so never reuse its story, archer/leviathan designs or shot list for the user's own film. Reuse the engine and
the method). Full repo on this PC: `C:\Users\Deeraj\OneDrive\AII\Boss-Editor\09 Skills\Claude-Skills\leviathan\` (this skill folder is a copy without `dist/`).

## What to take from it
- **Look pipeline** (`src/engine.js`, `src/glsl.js`, `src/materials.js`): shadow -> reflection -> main MRT (colour + normal/depth/material id) -> paint (depth-aware Kuwahara on background pixels = gouache) -> ink (id/depth/normal edges on cel pixels, pressure noise) -> screen-space water -> atmosphere -> overlay FX -> bloom -> high-key grade + grain.
- **Material ids**: 0 painted (no ink), 1-99 inked cel, 100+ cel without ink; neighbouring parts get different ids so ink lines fall at plate boundaries. `celMaterial` options in `src/materials.js`.
- **Anime timing**: characters on twos (12 drawings/s), water FX on threes; held poses, snappy accents, huge things move slowly.
- **Every frame is a pure function of time** (`state.t`, `CUES`): seeded RNG (`src/util.js`), no `Math.random`, so the render is resumable and any frame order works.
- **Shots as data**: `src/shots.js` (story beats `CUES`, `SHOTS`), cameras/looks per department in `src/cams/*.js`:
  `CAMS = { s05: (lt, d, t, st) => ({ pos, look, fov, roll?, near?, far? }) }`, `LOOKS` for sun, water, shadow, key light, ink width.
- **Characters with volume**: convex-hull armour plates + projected panel lines (`src/archer-*.js`), skinned bent creature with procedural hide (`src/lev-*.js`), instanced containers on hulls (`src/ships-*.js`).
- **Production method**: `CONTRACT.md` = the shared bible: art direction in the client's words, story, designs, shot table, sets/scale, strict file ownership per department, department APIs (anchors, `pose()`), engine facts, how to check work with stills. Copy this structure when running parallel agents on one film.

## Commands (run inside the project folder; Node 18+, Chrome, ffmpeg)
- `npm install`, then `npx serve .` and open `index.html?scale=1` to scrub live.
- Stills: `node tools/snap.mjs --scale 1 --out out/<dept> --sheet name s:foot t:12.4 f:300`; free camera `"q:test=1&cam=0,60,300&at=0,60,0&fov=35&t=10=name:mytest"`; skip parts with `&energy=0&splash=0&...`.
- Load errors: `node tools/check.mjs 40`. Full build: `npm run build` (audio WAV -> resumable MP4 segments -> single-file HTML player in `dist/`).
- On this PC (8 GB RAM): render at `--scale 1` first, close Chrome tabs before a full render; set `CHROME=` if Chrome isn't found.

## House rules when using it here (Boss-Editor)
- One route per project: this three.js engine is its own route, never mixed with HyperFrames or Remotion in the same film.
- **Sound**: the repo's soundtrack is synthesized Web Audio. The user's rule is no synth-sounding SFX when real ones exist: score and SFX come from `06 Assets/brand/sfx`, `06 Assets/brand/music` or **real-sound**, checked with **earshot**. Treat `src/audio*.js` as a timing reference (cue lock) only.
- Characters must truly animate (rig, poses, follow-through), not slide stills. Pointing hands use the index finger.
- Storyboard gate and style frames (stills) are shown before any long render; nothing final before approval.
- New films go in `videos/YYYY-MM-DD_topic/edit/`; copy the engine there, never edit the files in `09 Skills/Claude-Skills/leviathan/`.
