# Boss Editor skills

**Made by Suvan.** Free to use (MIT license).

85 video editing, animation, motion graphics and sound skills for Claude Code and the Claude desktop app, all in one folder: [`skills/`](skills/). This repo has skills only. Tools, sound libraries, B-roll and fonts are not included.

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
| Anime and animation styles (coded, free) | leviathan (cel anime), lemo-opuscar (99 film styles: oil paint, watercolor, ukiyo-e, stickman, crayon picture book, blueprint, art deco), anidoodle (32 hand-drawn styles: pencil and watercolour, marker comic, cut paper, charcoal, pixel art), huashu-art-motion (paintings that move + Kurzgesagt / Vox / whiteboard / 3Blue1Brown explainer styles), vox-collage-explainer, hyperframes-animation, hyperframes-keyframes |
| 3D in code (three.js) | cartoon-short-kit (2D cartoon characters in a painted 3D world, rendered in Remotion), cartoon-3d-short (its engine: bridge template, look-match loop, code-made sound), threejs-fundamentals, threejs-geometry, threejs-materials, threejs-lighting, threejs-textures, threejs-shaders, threejs-animation, threejs-postprocessing, threejs-loaders, threejs-interaction, threejs-performance, threejs-asset-pipeline, threejs-react-three-fiber |
| Directing and camera | shot-director (shot lists, 22 camera moves, prompt templates, review checklist), still-to-film (stills or AI images → a film with real depth-parallax camera moves) |
| AI video prompt studios | 3d-animation, cartoon-episodes, documentary, commercial-pipeline, skeleton-ads, song-style-ad, talking-object, claymation, paper-animation, motion-design |
| Motion graphics and launch videos | brag, brag-slim (your app or website → 20-second launch video), vox-director (Vox paper-collage videos, needs a paid Atlas Cloud key), motion-graphics, product-launch-video, general-video, faceless-explainer, slideshow, music-to-video, hyperframes, hyperframes-core, hyperframes-creative, hyperframes-cli, hyperframes-studio, hyperframes-registry, remotion-to-hyperframes, media-use, motion-director, claude-motion, teardown, remotion-* (12) |
| Sound and voice | earshot, real-sound, hyperframes-audio, voicestudio |
| Research and hand-off | webapp-testing (Playwright screenshots and checks, used as a visual critic on stills), watch (Claude watches any video: frames + transcript), rea-video (how was this video made, shot by shot, and how to remake it), creator-video-analysis, adobe-handoff, resolve-handoff |

## Before you start

- Some skills point to folders on the original PC (`C:\Users\Deeraj\OneDrive\AII\Boss-Editor\...`, the `tools/` scripts, the `06 Assets` libraries). Those parts won't work until you make your own workspace. Claude will say when something is missing.
- Most coded skills need **Node.js** and **FFmpeg** installed. talking-head-editor and raw-cut also need **Python**.
- my-editor and my-style hold Suvan's editing rules and look. Change them to make them yours.
- Skills that came from other open-source projects keep their own `LICENSE` file (claude-motion, earshot, real-sound, leviathan, teardown, video-use, brag, brag-slim, huashu-art-motion, vox-director, watch, shot-director, still-to-film, threejs-*, cartoon-3d-short: MIT; HyperFrames skills, anidoodle, rea-video and webapp-testing: Apache-2.0; lemo-opuscar: SKILL.md CC BY-NC 4.0, scripts MIT). Each of these has a `NOTICE.md` naming the original author and repo.

## More free skills (not copied here)

- **Manim** for math animations: `pip install manim`, then use any Manim skill.
- Seven Indian mythology reel styles (folk scroll, cutout puppets, temple diorama, painterly storybook, cinematic cel, chibi, pixel art) shared by Ishan Sharma: [Google Drive folder](https://drive.google.com/drive/folders/1yQGjPJYCUqKh_9SYBAgmNMYtHyyzX2Ws). They have no licence for re-sharing, so download them from there.
