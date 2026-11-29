# The editable harness (what Train can change)

The harness has the same components as Harness² (system prompt, guardrails, memory, tool guidance, subagents, skills, scripts, plugins), mapped onto Claude Code:

| Harness² component | Claude Code / C:\Users\Deeraj\OneDrive\AII\Boss-Editor | When it is in context | Cost |
| --- | --- | --- | --- |
| system prompt + guardrails | `CLAUDE.md` (project), `~/.claude/CLAUDE.md` (global) | always | every token, every turn |
| memory | `~/.claude/projects/E--Claude-Editor/memory/*.md` + `MEMORY.md` | index always, files on recall | index line always |
| skills | `.claude/skills/*` (my-editor, creator-video-analysis, vox-collage-explainer, adobe-handoff), `~/.claude/skills/*` (my-style, talking-head-editor, raw-cut, telugu-captions, remotion-*) | description always, body on demand | small |
| scripts | `tools/*.py` (cut, render, facetrack, audio_polish, alignscript …) | on demand | none until run |
| tool guidance | the "Tools" table in CLAUDE.md, each tool's `--help` | always / on demand | |
| subagents | `.claude/agents/<name>.md` | own context, returns text | a whole extra run |
| plugins | hooks in `.claude/settings.json` (PreToolUse / PostToolUse / Stop) | inside the tool loop, cannot be skipped | none in context |
| brand data | `06 Assets/brand/brand.json`, `06 Assets/brand/*/INDEX.md`, `remotion/src/videos/*.tsx` reference builds | when read | |

Off limits: `video-use/` (engine), `~/.claude/repos/harness2/` (reference clone), raw footage (`aroll/ broll/ screen/`).

## INV levers seen in video work

- **Render reliability:** retry rule for a Chrome launch timeout, 720p probes before 4K, closing heavy apps, chunked renders on 8 GB RAM.
- **QA that can't be skipped:** a Stop or PostToolUse hook that runs the QA-stills check after `render.py`, or a `tools/qa_*.py` script that flags text over the face box, clipped word ends (cut within 40 ms of a word edge), or loudness off target.
- **Order of gates:** transcript → plan + style frames → preview → final. Divergence here is costly.
- **Asset lookup:** always INDEX.md first, never browsing a library.
- **Repeated hand-rolled ffmpeg:** turn it into a script.

## DOM levers seen in video work

- **Motion timing:** enter 6–10 frames with ease-out, exit 4–6 frames with ease-in, stagger 2–4 frames, hold ≥ reading time.
- **Hierarchy:** one idea on screen, with old elements leaving when new ones arrive (my-editor rule 13).
- **Sync:** graphics land on the stressed word, not the sentence start. Cards change on cuts or beats.
- **Format pacing:** YouTube changes every 4–6 s, Reels every 1–2 s (my-editor Formats table).
- **Sound:** about 10 tied SFX per video, music bed under voice, loudness per format.
- **Script craft** (for scripts and motion-design explainers):
  - a hook in the first line that names the payoff
  - one claim per beat, each beat paired with a visual
  - Telugu/Tenglish in the user's own spelling
  - CTA last
- **Reference grounding:** `07 Inspiration - Instagram Analysis/creators/<name>/STYLE.md` and the user's approved builds are the source; never invent platform "rules".

Candidates for new on-demand skills, if evidence supports them: `motion-timing`, `reel-hook`, `script-writer` (Tenglish), `qa-checklist`. Create one only when a Train run cites the moment that needs it.
