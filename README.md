# Boss Editor skills

The video editing, animation, motion graphics and sound skills from the Boss Editor workspace, packaged for Claude Code and the Claude desktop app. This repo has skills only. Tools, sound libraries, B-roll and fonts are not included.

## Install

**Option 1: from Claude (gets updates)**

In Claude Code or the Claude desktop app (Code tab), type:

```
/plugin marketplace add kalyanbondada-netizen/boss-editor-skills
/plugin install boss-editor-video@boss-editor-skills
```

To get new versions later: `/plugin marketplace update boss-editor-skills`.

**Option 2: copy the files**

```powershell
git clone https://github.com/kalyanbondada-netizen/boss-editor-skills.git
cd boss-editor-skills
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Restart Claude afterwards. You don't have to name skills: Claude picks the right one from what you ask for.

## What's inside

| Job | Skills |
| --- | --- |
| Rules and house style | my-editor, my-style, harness2 |
| Talking-head edits | talking-head-editor, raw-cut, telugu-captions, video-use |
| Anime and art styles (coded, free) | leviathan (cel anime), lemo-opuscar (oil, watercolor, ukiyo-e…), vox-collage-explainer |
| AI video prompt studios | 3d-animation, cartoon-episodes, documentary, commercial-pipeline, skeleton-ads, song-style-ad, talking-object, claymation, paper-animation, motion-design |
| Motion graphics | hyperframes, hyperframes-cli, hyperframes-registry, media-use, motion-director, claude-motion, teardown, remotion-* |
| Sound and voice | earshot, real-sound, voicestudio |
| Research and hand-off | creator-video-analysis, adobe-handoff, resolve-handoff |

## Before you start

- Some skills point to folders on the original PC (`C:\Users\Deeraj\OneDrive\AII\Boss-Editor\…`, the `tools/` scripts, the `06 Assets` libraries). Those parts won't work until you make your own workspace. Claude will say when something is missing.
- Most coded skills need **Node.js** and **FFmpeg** installed. talking-head-editor and raw-cut also need **Python**.
- my-editor and my-style hold the original editor's rules and look. Change them to make them yours.
- Skills that came from other people keep their own `LICENSE` files (claude-motion, leviathan, teardown, video-use).
