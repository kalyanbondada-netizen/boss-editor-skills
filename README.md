# Boss Editor skills

**Made by Suvan Bondada.** Free to use (MIT license).

60 video editing, animation, motion graphics and sound skills for Claude Code and the Claude desktop app, all in one folder: [`skills/`](skills/). This repo has skills only. Tools, sound libraries, B-roll and fonts are not included.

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
| Talking-head edits | talking-head-editor, raw-cut, telugu-captions, video-use, talking-head-recut, embedded-captions |
| Anime and animation styles (coded, free) | leviathan (cel anime), lemo-opuscar (oil paint, watercolor, ukiyo-e, satellite briefing, exploded teardown), vox-collage-explainer, hyperframes-animation, hyperframes-keyframes |
| AI video prompt studios | 3d-animation, cartoon-episodes, documentary, commercial-pipeline, skeleton-ads, song-style-ad, talking-object, claymation, paper-animation, motion-design |
| Motion graphics and launch videos | motion-graphics, product-launch-video, general-video, faceless-explainer, slideshow, music-to-video, hyperframes, hyperframes-core, hyperframes-creative, hyperframes-cli, hyperframes-studio, hyperframes-registry, remotion-to-hyperframes, media-use, motion-director, claude-motion, teardown, remotion-* (12) |
| Sound and voice | earshot, real-sound, hyperframes-audio, voicestudio |
| Research and hand-off | creator-video-analysis, adobe-handoff, resolve-handoff |

## Before you start

- Some skills point to folders on the original PC (`C:\Users\Deeraj\OneDrive\AII\Boss-Editor\…`, the `tools/` scripts, the `06 Assets` libraries). Those parts won't work until you make your own workspace. Claude will say when something is missing.
- Most coded skills need **Node.js** and **FFmpeg** installed. talking-head-editor and raw-cut also need **Python**.
- my-editor and my-style hold Suvan's editing rules and look. Change them to make them yours.
- Skills that came from other open-source projects keep their own `LICENSE` file (claude-motion, earshot, real-sound, leviathan, teardown, video-use: MIT; HyperFrames skills: Apache-2.0).
