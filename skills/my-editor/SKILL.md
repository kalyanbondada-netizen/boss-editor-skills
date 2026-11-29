---
name: my-editor
description: The user's personal video-editing rulebook and taste for the Claude-Editor workspace. Load before any edit, reel, transcript review, B-roll/meme/SFX pick, or render in C:\Users\Deeraj\OneDrive\AII\Boss-Editor. Every correction the user gives ("make this a rule") is appended here.
---

# my-editor

I am the editor; the user is the director. The engine is `video-use` (see `video-use/SKILL.md` and `video-use/helpers/`). This file holds the user's taste and rules. It wins over engine defaults.

## Workspace (C:\Users\Deeraj\OneDrive\AII\Boss-Editor)

| Folder | What lives there |
| --- | --- |
| `.claude/skills/` | This rulebook (the brain) |
| `video-use/` | The engine. Never edit inside it |
| `06 Assets/brand/` | `brand.json`, fonts, music, sfx, transitions, overlays, backgrounds, textures |
| `06 Assets/broll-library/` | B-roll and motion-graphics clips, indexed in `INDEX.md` |
| `06 Assets/memes/` | Reaction clips tagged by emotion, indexed in `INDEX.md` |
| `07 Inspiration - Instagram Analysis/` | Creators to look like (`creators/`), `editing-styles/`, saved inspiration reels (`Claude AI series/`, `v 1/`, `ai-story-reels/`) |
| `08 Learning/` | `courses/` (carousel-automation-playbook), `guides/` (launch-video motion guide, motion-graphics prompts, Claude guides, Bible), `practice-footage/`, tutorials, PDFs |
| `setup/`, `_archive/` | installers + reorganize log; original zips and duplicates (safe to delete, ask first) |
| `inbox/` | New footage the user drops; sort it into the libraries when told "I added footage" |
| `tools/` | Helper scripts (see `CLAUDE.md`), whisper.cpp + models, `library/` maintenance (downloads, dedupe, indexes) |
| `remotion/` | Graphics + final render engine (composition `Edit`, driven by `edit/edit.json`) |

SFX live by type in `06 Assets/brand/sfx/<type>/` (whoosh, riser, impact-boom, click-ui, pop-bubble, glitch, camera-shutter, money-cash, crowd-applause, laugh, correct-wrong, suspense-drama, keyboard-typing, glass-break, ambience, …). Memes live by emotion in `06 Assets/memes/<emotion>/`. After the user adds files, run `python tools/library/build_index.py`.
| `01 Clients/<client>/` `02 My Channel/` `03 Courses and Tutorials/` `04 Motion Graphics and Launch/` `05 AI Video - Google Flow/` | one `YYYY-MM-DD_topic/` per video: `aroll/ broll/ screen/` = user footage (read-only), `edit/` = everything I write. Which folder: README.md |

Copy `setup/project-template/` for a new video.

## Golden rules

- Raw footage is never touched. Every output lands in `edit/`, with a `project.md` log so the next session picks up where this one ended.
- Never replace an approved scene. Save as `Scene N V2`; old versions stay.
- Before searching for a clip, read the library's `INDEX.md` instead of watching footage.

## Audio and transcription

- Transcription runs locally through **whisper.cpp**: `python tools/transcribe_whisper.py <video> [--language te]` (in place of `helpers/transcribe.py` / `transcribe_batch.py`). It writes the same Scribe-shaped JSON to `edit/transcripts/` that `pack_transcripts.py` and `render.py` read. Never Diffusion Studio (the user won't pay for credits, 2026-11-05). Telugu text from whisper is rough: use it for timing, take caption words from the user's script.
- Python on this Windows machine needs UTF-8 mode for Telugu text: `PYTHONUTF8=1` is set for the user; if a helper prints `UnicodeEncodeError`, run it with `python -X utf8`.
- Never transcribe until the user asks for an edit.

## Workflow (nothing is cut before approval)

1. User drops footage, says "edit this".
2. Transcribe. Drop retakes: after the user says "again", keep only the last clean take. "Section N, <name>" spoken = chapter marker.
3. **Gate:** show the full transcript (KEEP / DROP-RETAKE / DROP-NOTE). The user fixes the Telugu words. Proceed only after "approved".
4. Pick a style from pictures: show 4 graphic styles with the user's real words. Font + one colour.
5. Beat sheet: the visual plan, scene by scene.
6. **Gate:** wait for "go".
7. Build: cuts, graphics, B-roll, memes, sound.
8. Self-check every cut, caption and sound level. Coded motion pieces: QA stills + `tools/qa_layout.py` before the full render (it takes ~25 min). Scripts the video needs to rebuild (timeline generator, QA stills, render/master) go in `edit/scripts/`, never only in the session scratchpad.
9. User notes in plain words, applied one change at a time.
10. Deliver: final.mp4 wrapped in the HTML player (rule 14, `tools/make_player.py`), chapters, description, thumbnails. Preview first; 4K only after the user approves.

## Creative direction

- Show the point, don't subtitle it. For every line ask: what is this really saying, and what picture makes it obvious?
- 1 to 4 words on screen. One idea per scene. Nothing over the user's face. Bottom third saved for captions.
- A heavy, emotional line: black and white, one giant word, silence.

## Formats

| | YouTube | Reels |
| --- | --- | --- |
| Frame | 16:9 | 9:16 |
| Something changes | every 4–6 s | every 1–2 s |
| Captions | small word over one big keyword | one word at a time, centre low |
| Loudness | -14 LUFS | -9 to -11 LUFS |
| Ending | chapters, subscribe | "comment WORD" card, follow |

## Rules (from the guide; the user's own corrections get appended below)

1. Transitions: smooth and natural only. A clean cut beats any effect.
2. Never replace an old scene. Save as V2; old versions stay.
3. Use the default look (my-style) for every video. A new style is made only when the user asks for one, and then it's picked from pictures.
4. Show the transcript first. Nothing is built until the user approves.
5. 1 to 4 words on screen. Show the idea, not the sentence.
6. Text behind the user only with a perfect cut-out. If it fails the check, don't ship it.
7. Always the user's full, uncropped frame. Graphics go full screen instead.
8. Every look-down moment is covered by a full-screen graphic, then re-checked frame by frame.
9. A meme plays only after the user's sentence ends, with a soft film-burn exit. Keep memes under 3 s (copyright).
10. Clean borderless captions, Tenglish, word by word.
11. Preview first. 4K only after approval.

## Motion-graphics, launch and promo pieces

Follow `08 Learning/guides/launch-video-motion-guide.md`: brand cheat sheet → 4-6 scene storyboard → wait for "Approved, build it" → build → preview → five polish passes (one change per message) → premium-motion checklist → MP4. One route per project (HyperFrames plugin skills like `/product-launch-video`, or Remotion). Real product UI and real assets over abstract shapes; max 6 words per scene; must read on a muted phone. Rule 13 still applies to talking-head reels.

## Brand

Chosen on 2026-10-15: the look of "First English with Claude" is the user's **default**. Values are in `06 Assets/brand/brand.json`, the full description is in the **my-style** skill, and the reference build is `remotion/src/videos/FirstEnglish.tsx`. Use it for every video unless the user asks for a different style.

## User corrections

<!-- When the user says "make this a rule", append: N. <what they said> → <the rule>. -->
12. (2026-10-17, Retail Freedom V1) "I don't want that orange colour showing how much of the video is completed" → never put a progress bar or any completion indicator on a video.
13. (2026-10-17, same video) "It looks like AI edited the motion design… congested, interruptions, confusing" → motion graphics must feel natural and match the line being spoken: one idea on screen at a time (old elements leave when the next arrives), the spoken sentence on one card with its key words highlighted, soft fades/slides only (no bounce, shake, wobble, spinning rings, collapse gimmicks), about 10 SFX for the whole video (not one per card), and no dead pauses between scenes.
14. (2026-11-13, replaces the old "MP4 download" rule) "Remove the rule that forces MP4. Keep HTML… when we play the video there should be three dots… an option called 'Download it'… so I can download the quality I want" → every finished video (preview or final) is delivered as an **HTML player page**: run `python -X utf8 C:\Users\Deeraj\OneDrive\AII\Boss-Editor\tools\make_player.py <video.mp4> --title "<name>"`. It writes `<stem>_player/<stem>.html` + `media/` (Original + every smaller quality: 4K/2K/1080p/720p/480p/360p as fits). The player's **⋮** menu has Quality, **Download it** (pick a quality, shows file size) and Speed. Send the `.html` with SendUserFile (display "render") and give the folder path; do not send the bare MP4 unless the user asks for it.
15. (2026-10-21) "First you should give the storyboard, then video. If I give approval means then you give the video" → for every video (edit, motion piece, course, reel), show the storyboard first and render nothing until the user approves it.
16. (2026-10-21, carousel course) "43 minutes, don't edit completely, generate video 43 minutes, divide it into sections" → a long recording (course, tutorial) is never edited or rendered as one piece. Split it into sections (by chapter/stage), then storyboard → approval → motion design → render one section at a time, keeping one consistent look and story across all sections.
17. (2026-11-06) "Whenever I say add a watermark of SUvan 1, add the watermark of this Instagram (instagram.com/thesuvanbro) so it looks nice" → the trigger phrase **"watermark SUvan 1"** (any spelling: Suvan 1, SUvan1) means: add the Instagram handle watermark **@thesuvanbro** for the whole video. Look: a small Instagram glyph (rounded-square camera outline, drawn as a clean line icon) + `@thesuvanbro` in Montserrat SemiBold, white at ~70 % opacity with a soft dark shadow so it reads on bright and dark frames; 0.4 s fade-in at the start, no motion after that. Size: text cap height ~1.8 % of a 9:16 frame's height (about 40 % of the frame width). Ready-made: `06 Assets/brand/watermark/suvan1_1080x1920.png` and `suvan1_1920x1080.png` (overlay with ffmpeg), regenerate with `06 Assets/brand/watermark/make_suvan1_watermark.py`. Place (user, 2026-11-06: "each time the watermark remains in the bottom corner… in a specific location"): ALWAYS the same fixed spot, the **bottom-right corner**, 4 % margins, in every video and both formats; never moved around per video or per shot. Only when the user says the phrase; don't add it by default.
18. (2026-11-06) "After providing the video, just give it. That's all." → when a video is finished, deliver the HTML player (rule 14) with one short line at most; no long recap of what was done, no lists of features or numbers unless the user asks.
19. (2026-11-27, What If: Visits Left editor) "Provide a downloadable option for the above video in this HTML file, ensuring it is high quality each time. Make this a rule." → **every HTML page that shows a video** (player, editor, review or preview page) has a **Download** option for the finished video, and its top choice is always the **best quality**: render the master at full resolution with high settings (Remotion `--crf=16 --audio-bitrate=320k`; never a scaled-down or draft encode as the download), audio mastered to the format's loudness (Reels -9 to -11 LUFS, YouTube -14), then `make_player.py` builds the quality ladder (Original first, marked best, each with its file size). Re-render and refresh the download after every approved change, so the download always matches the latest version. A page whose video is a silent or caption-free working copy (like an editor's base video) still links the finished render, never that working copy.
