---
name: creator-video-analysis
description: Study a creator from 3+ authorised videos (YouTube, Instagram, TikTok, Facebook links or local files) in C:\Users\Deeraj\OneDrive\AII\Boss-Editor — availability scan, download, storyboards, timed transcripts, then evidence-backed content cards, an editing style guide, a speaking style guide and a Creator Analysis Summary. Based on NextWork's "Build a Claude Video Research Agent". Use when the user says "analyse this creator", "study these videos", "how does X edit/talk", "/creator-video-analysis", or wants a reference style before an edit.
---

# Creator video analysis

The user directs; Claude runs everything. Pipeline: `tools/creator_research.py`. Workspace per creator:
`07 Inspiration - Instagram Analysis/creators/<name>/research/` (links.md, run-status.md, media/, audio/, storyboards/, transcripts/, guides/).

## Hard rules

- Authorised videos only: the user's own channel, a brand they manage, or written permission. If the user
  hasn't said so for a new creator, ask once ("Do you own these or have permission?"). A public link is not permission.
- Never cookies, never browser login, never `--cookies-from-browser`. A failed link stays `unavailable`; continue.
- One link per command (the script does this). Use exactly 3 videos unless the user gives more.
- Evidence before interpretation: every spoken claim cites `[Platform, mm:ss]`, every visual claim cites a
  storyboard frame `[Platform, frame 003]`. A pattern is **recurring** only with 2+ source moments; otherwise **tentative**.
- Do not infer pitch, accent, facial expression or emotion from transcripts.

## 1. Links

```
python tools/creator_research.py init <name> <url1> <url2> <url3>
```
Show links.md. Labels come from the platform (YouTube, Instagram, TikTok, Facebook, Local, Other).

## 2. Scan + download + evidence + audit

```
python tools/creator_research.py run <name> [--interval 5] [--lang en|te]
```
(or step by step: `scan`, `download`, `evidence`, `audit`). Run in the background: transcription is minutes per clip.
- Interval: 5 s default; 2 for fast-cut reels, 10 for long videos.
- `--lang te` for Telugu/Tenglish (Diffusion Studio must be open); English uses local whisper.cpp large-v3-turbo.
- Show run-status.md and the PASS/FAIL audit. Only PASS sources go into the guides.

Evidence per source `<src>` (e.g. `Youtube-abc123`):
- `storyboards/<src>_sheet_NN.jpg`: 4x4 tiles of the frames. **Look at these sheets, not every jpg** (cheap on tokens).
  Cell i of sheet j is frame (j-1)*16+i, at about (frame-1) * interval seconds.
- `storyboards/<src>.metrics.json`: duration, size, cut times, visual changes per 10 s, LUFS.
- `transcripts/<src>.txt`: `[mm:ss] line` (low-confidence lines tagged `(p~0.3)`); the `.json` has token probabilities.
- `media/<src>/video.info.json`: title, description, uploader, views.

## 3. Content cards → `research/content-intelligence-report.md`

One card per PASS source, same schema: **Summary, Hook, exactly three Key Points, Call to Action,
Visual Evidence, Delivery Evidence, Source** (title + URL). Then cross-video findings and exactly three
video ideas for the USER's channel grounded in the evidence. Flag uncertain wording with its probability.

## 4. Editing guide → `research/guides/editing-style-guide.md`

Editing Overview · Opening Structure · Shot and Cut Rhythm (use metrics: changes/10 s, cut times) ·
B-Roll and Supporting Visuals · On-Screen Text and Graphics (font look, size, position, colours, animation) ·
Transitions and Motion · Colour and Typography · Audio (LUFS, music bed, SFX, if visible/measurable) ·
What Varies by Video · Evidence Index. Practical ranges, not rigid rules.

## 5. Speaking guide → `research/guides/speaking-style-guide.md`

Speaking Overview · Hook Patterns · Sentence and Phrase Patterns · Vocabulary and Signature Language ·
Pacing and Pauses (words per minute from transcript timings) · Explanation Structure · Calls to Action ·
Tone and Energy (wording only) · What Varies by Video · Evidence Index. Short quotes with [source, mm:ss].

## 6. Creator Analysis Summary (print in chat, ~3 screens; do not print the full files)

- Creator at a Glance table.
- Up to five Most Useful Patterns: why it works, how to reuse it, short evidence, confidence.
- Video Comparison table: readable titles, hooks, structures, visual styles, CTAs.
- Creator Playbook: five-step video sequence, a reusable hook template, recommended section lengths.
- Tentative Observations, kept apart.
- Evidence Appendix with short citations ([YouTube, 00:14], [Instagram, frame 003]).
Readable titles, not source IDs. Paragraphs of two sentences or fewer.

## 7. Hand-off to the editor

- Append a short "Research summary" (pace, captions, graphics, audio, hook template) to
  `07 Inspiration - Instagram Analysis/creators/<name>/STYLE.md` so talking-head-editor can use it as a reference style.
- To borrow the style for the user's own videos, propose the specific changes to **my-style**; change it only on the user's yes.
- Downloaded clips are for study only, never footage in the user's edits.
- When the user is done with a creator, offer to delete `media/` and `audio/` (keep storyboards, transcripts, guides). Ask first.
