---
name: harness2
description: Train Claude to get better at the user's videos, motion-design videos and scripts with Google Research's Harness² method (Propose–Probe–Compose plus a lessons library). The model never changes; what improves is the harness around it — CLAUDE.md, skills, rules, tools, hooks. Use when the user says "train yourself", "learn from this", "improve how you edit/animate/write", "harness2", "make it better next time"; after a video is delivered; after the user rejects a cut, style frame, motion graphic or script; and at the start of any new video, motion piece or script to read the lessons first.
---

# harness2: recursive harnessing for video work

Based on **google-research/harness2** (Apache-2.0, paper arXiv:2610.14224). The repo is cloned for reference at `~/.claude/repos/harness2`. The repo itself is a Linux + Vertex AI benchmark runner for OpenCode/Codex agents and is **not run here**. This skill is its method, carried out by hand inside Claude Code.

The model stays fixed; the system around it gets better. There are two loops:

- **Task loop (Propose → Probe → Compose):** on the current video, propose harness edits along two dimensions, probe each one with a cheap test render on the same footage or script, then compose one harness from what the probes actually showed.
- **Library loop:** after each task, record what each edit did and at most one lesson that transfers. The next task reads the library before doing anything.

## Where things live

| What | Where |
| --- | --- |
| Library (global, all projects) | `~/.claude/harness2/`: `INDEX.md`, `ledger.md` (edit rows), `lessons.md` (transferable lessons), `runs/<date>_<slug>/` (snapshots, candidates, probe key, notes), `harness.json` (what counts as the harness per workspace) |
| Helper | `python ~/.claude/skills/harness2/scripts/h2.py --help` (stdlib only) |
| Method, adapted prompts | `references/method.md`: read it before step 2 of a Train run |
| What you can change, video levers | `references/video-levers.md` |

On first use, run `h2.py init`. It creates the library and a `harness.json` for `C:\Users\Deeraj\OneDrive\AII\Boss-Editor`.

## Mode A: Read (start of every video, motion piece or script; under 1 minute)

`h2.py lessons --grep "<keywords for this job>"` (or open `lessons.md`). Apply each matching lesson as a **hypothesis**, not a fact: it was true on an earlier task. Mention the lessons you are applying in one line.

## Mode B: Train (after delivery, a rejected cut, or "train yourself")

The default budget is **k=1**: one INV candidate and one DOM candidate. "Train harder" means k=2 in parallel (two per dimension) or sequential rounds where each round edits the previous checkpoint.

0. **Snapshot.** Run `h2.py snapshot --run <slug>`. It copies the current harness into `runs/<slug>/base/` (rollback and diff source).
1. **Evidence.** Collect what actually happened on this task:
   - `edit/project.md`
   - the user's notes, quoted word for word
   - QA sheets and renders
   - retries, errors and anything slow
   
   Number the moments E1…En, each with a file and a timestamp. **Divergence is the signal:** where two attempts, scenes or versions did different things, the harness left that choice to chance. The user's corrections are the strongest evidence there is.
2. **Propose** two candidates as real file edits in copies of base (`h2.py candidate --run <slug> --name INV` / `--name DOM`):
   - **INV, how Claude works:** procedure, order of steps, tools and `tools/*.py` scripts, QA checks, render settings, hooks, subagents. Test: if the subject of the video changed, would this edit still make sense? If not, it belongs to DOM.
   - **DOM, what a senior editor / motion designer / scriptwriter knows:** pacing per format, motion timing and easing, typography, hierarchy, colour, sync to speech, SFX budget, hook and retention structure, Telugu/Tenglish script voice.

   Every edit cites an E#. With no moment to cite, the edit is speculation and is dropped. **KEEP_BASE is a valid answer.**
3. **Probe.** Run each harness on the **same task**, at the smallest size that shows the difference: 3–5 QA stills or a 5–10 s 720p clip of the worst moment. For scripts, rewrite the same 20-second section. Render base, INV and DOM **one at a time** (8 GB RAM). Then run `h2.py shuffle --run <slug> base INV DOM`. It assigns blind letters A/B/C and saves the key.
4. **Select (blind).** Send the user the A/B/C files (SendUserFile) and ask one question: which is best, and why? If the user is away, judge it yourself in this order:
   - **Coverage:** everything asked is there.
   - **Correctness:** sync, no clipped words, text off the face, loudness, no glitches.
   - **Fidelity:** follows my-editor and my-style.

   Plainest can win, and picking base is a normal outcome.
5. **Compose** one harness. Merge the edits whose probe showed the mechanism, resolve overlaps rather than concatenating, and drop edits that changed nothing. Write the notes as `kept|revised|dropped -> <edit> -> <evidence>`. Show `h2.py diff --run <slug> --name FINAL`, and apply to the real files **only after the user says yes**: these are the user's rules. Then run `h2.py apply --run <slug> --name FINAL` (it backs up first).
6. **Reflect.**
   - For each changed component, run `h2.py log-edit`. It needs the component, the change, what was observed, and a verdict: `helped | hurt | no-effect | confounded`. Prefer `confounded` when one probe changed several things at once.
   - Then write at most one lesson with `h2.py log-lesson` (cue = the *shape* of the situation, lesson = the operation on a named component, plus evidence and confidence), or NO_ENTRY.
   - Finally run `h2.py index`.

## Mode C: Quick capture (one correction mid-edit)

The user's "make this a rule" still goes into my-editor exactly as before. Also add one `h2.py log-edit` row (verdict `helped` only after the next render confirms it), so the library sees it.

## Hard rules (from the paper's failure list, adapted)

- **Cheapest form first:**
  1. a skill (on-demand)
  2. a `tools/` script for anything mechanical that was hand-rolled or got wrong
  3. a subagent (big input, small answer)
  4. a hook in `.claude/settings.json` (a check that must not be skipped)
  5. always-on text in CLAUDE.md or memory, and only for a short rule true for every video. Pay for it by cutting something.
- A new skill needs a `description` that names its trigger situation narrowly. A script a skill names must exist in the same change.
- **Never change the deliverable's shape** (format, length, aspect, what the user asked for). A harness changes *how* Claude works, never *what* it delivers.
- **User rules win.** Never weaken, rewrite or delete a my-editor rule, my-style choice or memory feedback. Add or sharpen only, and only with the user's yes.
- Never edit inside `video-use/` or `~/.claude/repos/harness2/`. Raw footage stays untouched (my-editor).
- Record only what the evidence shows. A guessed fact in the library poisons every later task.
- Workspace facts ("in C:\Users\Deeraj\OneDrive\AII\Boss-Editor, `render.py` needs Chrome closed for 4K") are labelled as such. Procedure is written for the whole kind of work.
