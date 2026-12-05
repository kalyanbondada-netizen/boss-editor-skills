---
name: cartoon-short-kit
description: The Boss-Editor / Ifkins "3D Shorts Studio" (set up 2026-12-05): 2D cartoon characters in a painted 3D world, rendered with three.js + React Three Fiber inside our Remotion project, from a script + voice. Use for any Ifkins (or other) short "in the 3D cartoon style", "2D characters in a 3D world", "stickman in 3D", "like the bridge video", or when the user pastes the Antigravity 3D Shorts Studio prompts. Holds the exact paths, commands, PC limits and the order of work; the look comes from the style blueprint.
---

# cartoon-short-kit (Boss-Editor 3D Shorts Studio)

Say in one line which skills you loaded. For Ifkins also load **ifkins-studio** (its 12 rules win over everything here).

## What is installed (2026-12-05)
| Piece | Where |
|---|---|
| Engine (three.js + R3F + postprocessing in Remotion) | `remotion/src/videos/bridge/` (template = the full "Bridge That Fell for a Song" short), entry `remotion/src/sandboxes/cartoonkit/index.tsx` (composition `BridgeShort`) |
| Helper scripts | `remotion/scripts/`: `bridge-stills.mjs` (stills), `sbs_sheet.py` (ours vs ref sheet), `short_qa.py` (every-frame QA), `bridge_shots.py`, `bridge_merge.py` |
| Sound templates (code-made, no licence risk) | `09 Skills/Claude-Skills/claude-animated-shorts/templates/audio/` (sfx_gen, music, mix) |
| Upstream skill (full pipeline + look-match loop) | **cartoon-3d-short** (`09 Skills/Claude-Skills/claude-animated-shorts/SKILL.md`, MIT, mromidev) |
| Style source of truth | `02 My Channel/Ifkins/3d-studio/references/STYLE_BLUEPRINT.md` + the reference Shorts + every-frame measurements beside it |
| Skills it uses | threejs-* (13), watch, rea-video, shot-director, still-to-film (stills → parallax), webapp-testing (visual critic, Python Playwright installed), earshot / real-sound |

## Commands (run in `remotion/`)
```powershell
npm run stills:cartoon -- out/<slug>/x_ 100,400,900 0.5      # stills; bundles go to E:/remotion-tmp automatically
npm run studio:cartoon                                          # preview for the user's approval
python scripts/sbs_sheet.py out/<slug>/sbs.jpg --ours a.jpg b.jpg --ref r1.jpg r2.jpg
npx remotion render src/sandboxes/<slug>/index.tsx <Comp> out/<slug>/video.mp4 --codec h264 --crf 16 --scale 1.3333 --gl=angle --props='{\"post\":{\"ink\":false}}'
python scripts/short_qa.py final.mp4 out/<slug>/qa shots.json
```
- Typecheck: `npx tsc --noEmit -p .` (filter to your folder; `aiStory/one-tree-each/Tree.tsx` has an older unrelated error).
- Set `BRIDGE_ENTRY=src/sandboxes/<slug>/index.tsx` to render a new short's own entry (copy the cartoonkit entry).

## Order of work (from the doc, with our rules)
1. **Blueprint first.** New reference style → put the videos in a `references/` folder, measure EVERY frame
   (`references/measure/measure_frames.py <video> <out>`, never 1 fps sampling), plus watch / rea-video / shot-director,
   then write `references/STYLE_BLUEPRINT.md`. Treat it as the root source of truth.
2. **Script + voice.** Ifkins: script by `guides/SCRIPT.md`, voice by `tools/tts.py`. Align the script to the voice at
   30 fps without changing the voice (whisper word times, hand-fixed) → `words.json` → `shots.json`.
3. **Build.** Copy `src/videos/bridge/` → `src/videos/<slug>/` and the entry; brand character in `toon.ts` (Ifkins mascot,
   never redesigned); sets in `build.ts`/`world.ts`/`paint.ts`; cameras in `story.ts`; lighting presets per beat in `lights.ts`;
   world ink OFF (`post.ink=false`) unless the blueprint says otherwise.
4. **Look check.** Test stills + side-by-side sheet vs reference frames; webapp-testing as visual critic (framing,
   clipping, lighting); fix; then **stop and wait for the user's approval** in `npm run studio:cartoon`.
5. **Final.** 2K 1440x2560, music + SFX made in code, -6 dB under the voice, silent drop before the twist, master
   (Ifkins: -11 LUFS / -1 dBTP), `short_qa.py`, earshot critique, then `tools/make_player.py --embed` + the upload kit.

## This PC (measured 2026-12-05)
- Intel UHD graphics, 8 GB RAM (~1.8 GB free with apps open): the **first still takes ~3-4 min** (world + textures
  build); later stills ~50 s. Timeout in `bridge-stills.mjs` raised to 600 s. Close Chrome tabs before 2K renders.
- Remotion bundles copy `public/` into the temp folder: always E:/remotion-tmp (set by the script). Ask before deleting
  old `remotion-webpack-bundle-*` folders there when a project is done.
- Kenney CC0 props (`public/bridge/kenney/*.glb`) are **not** downloaded: the loader skips them (404s in the log are
  expected). Only the bridge town used them; new worlds are built in `build.ts`.
- Fixed for our package versions: `Bridge.tsx` EffectComposer children are a filtered array
  (@react-three/postprocessing 3.x types reject `null`).

## Never
- Never upload, publish or send the reference videos or frames (study only). Never copy their scripts, characters,
  names or shots. Never say the reference channel's name in a voice-over or description.
