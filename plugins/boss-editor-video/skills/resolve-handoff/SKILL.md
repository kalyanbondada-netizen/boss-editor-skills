---
name: resolve-handoff
description: Export an C:\Users\Deeraj\OneDrive\AII\Boss-Editor cut so the user can finish it by hand in DaVinci Resolve (free) — EDL timeline, subtitles and a transparent graphics layer. Use when the user wants final touches / grading by hand, or says "Resolve", "DaVinci", or "CapCut handoff".
---

# resolve-handoff

1. `python tools/export_resolve.py <edit>/edl.json --fps <fps>` writes `<edit>/resolve/`:
   - `cut.edl` (CMX3600 timeline)
   - `captions.srt`, when `master.srt` exists
2. Transparent graphics layer (Remotion, ProRes 4444 with alpha), from `C:\Users\Deeraj\OneDrive\AII\Boss-Editor\remotion`:
   `npx remotion render Edit <edit>/resolve/graphics.mov --codec=prores --prores-profile=4444 --props=<edit>/.edit.props.json --public-dir=<edit>/.public`
   - Set `segments` to `[]` in a copy of edit.json first, so only graphics and captions render.
3. Tell the user how to import:
   - In Resolve: File → Import → Timeline → `cut.edl`. Relink media to the `aroll/` folder.
   - Drop `graphics.mov` on V2 and `captions.srt` on the subtitle track.
4. Never move or rename the source footage.
