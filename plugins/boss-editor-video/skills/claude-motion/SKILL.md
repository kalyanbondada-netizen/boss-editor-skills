---
name: claude-motion
description: Taste + self-review layer for coded motion graphics (Remotion) and web-sim videos (three.js / canvas pages captured frame-by-frame to 60 fps), from github.com/whaleyxbt/claude-motion. Use on any Remotion motion graphic, explainer, promo or title piece for numbers on easing, springs, stagger, reading holds, type and colour, and for the contact-sheet review loop before calling a render done. Use for simulation-style videos (swarms of agents, particles, a 3D machine the camera flies through, exploded views) via its sims/ pipeline and beat-synced capture. Video output only - never load it to build a website.
---

# claude-motion (router)

Source: `C:\Users\Deeraj\OneDrive\AII\Boss-Editor\09 Skills\Claude-Skills\claude-motion` (MIT, cloned 2026-11-06). This folder is a copy without `.git`, `media/`, `node_modules`.
The repo's own skills live in `.claude/skills/` here; they are NOT installed under their own names because `motion-design` clashes with the paper-cut prompt skill. Read the one(s) you need:

| Need | Read |
| --- | --- |
| Easing curves, spring presets, stagger, holds, type scale, one-accent colour, texture, motivated transitions | `.claude/skills/motion-design/SKILL.md` |
| Render draft → contact sheet per beat → checklist → fix (mandatory before "done") | `.claude/skills/review-loop/SKILL.md` |
| Simulation / 3D fly-through as one HTML page, `render(t)` pure in time, 60 fps capture, cuts on the beat | `.claude/skills/web-sims/SKILL.md` + `sims/README.md` |
| Procedural (synthesized) SFX engine | `.claude/skills/sound-design/SKILL.md` — see the sound rule below |

Overview, commands, conventions: `AGENTS.md`, `README.md`.

## Rules for this workspace (override the repo where they conflict)

- **Sound:** the user's rule is real recordings over synth. Use **real-sound** + **earshot** for every soundtrack. The `sfx/` synth engine is only for placeholder timing beds or UI ticks earshot has judged acceptable; never ship it as the final mix when real SFX exist in `06 Assets/brand/sfx/`. Its `wave.mjs` beat/loudness check is still useful.
- **Route:** one route per project (CLAUDE.md). This is a *Remotion* layer: use it with the remotion-* skills, not inside a HyperFrames project. The taste rules (numbers in motion-design §2–§9) and the review checklist apply to either route.
- **Windows:** run Python as `python -X utf8 -m sfx ...`, not `python3` (the npm `sfx` script uses `python3`; call it directly). Paths in its docs assume Linux (`/usr/bin/chromium`); on this PC Remotion / Playwright download their own browser.
- **Working copy:** never build inside this skills folder or `09 Skills/Claude-Skills/`. Copy the repo into `videos/<date>_<topic>/edit/motion/` and run `npm install` there (`npx playwright install chromium` only for sims). 8 GB RAM: render drafts with `--scale=0.5`, close Chrome before the final.
- **Formats:** the user's Reels are 9:16 1080×1920; the repo defaults are 1:1 (Remotion example) and 4:5 1080×1350 (sims). Ask or use the project's format.
- Storyboard gate and polish passes from `08 Learning/guides/launch-video-motion-guide.md` still come first.
