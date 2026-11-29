---
name: my-style
description: The user's default visual style for C:\Users\Deeraj\OneDrive\AII\Boss-Editor videos, approved on "First English with Claude" (2026-10-15) - Anton keywords above the head, Montserrat word-by-word captions on the chest, yellow accent, full-screen cards for big beats, jump-zooms, grain, low music bed, ~10 tied SFX. Use whenever the user says "edit with my-style" and for every edit by default, alongside talking-head-editor.
---

# my-style (the default look)

Approved by the user on 2026-10-15 ("Looks great. Save this style as my default look.").
- Exact values: `C:\Users\Deeraj\OneDrive\AII\Boss-Editor\06 Assets\brand\brand.json`.
- Working reference build to copy from: `remotion/src/videos/FirstEnglish.tsx`.
- Reference output: `02 My Channel/Reels/2026-10-15_first-english-with-claude/edit/First English with Claude - final.mp4`.

For a new video, copy `FirstEnglish.tsx` to `remotion/src/videos/<Name>.tsx`, keep the components and styling, and replace only:
- the timings and the cut list
- the keyword words and the card content
- the face band (from `tools/facetrack.py track`)

Register it in `Root.tsx`, then render with `python tools/render.py qa|preview|final <edit.json> --composition <Name>`.

## Layout
- Track the face first. Keywords go in the band above the head (9–21% height in 9:16); captions go on the chest just below the face (about 60%). Nothing ever covers the face.
- Big beats (a rule, a "don't", a list) become **full-screen cards**: dark teal radial background and a circle-wipe in and out (0.22 s). Keep them 1.5–2.3 s while the voice continues.

## Type
- Keywords: **Anton**, 96–136 px, 1–4 words, white with one word in accent. Per-letter mask reveal (spring, 1.2-frame stagger); exit is fade + rise over 0.25 s.
- Captions: **Montserrat 900**, 78 px, 1–3 words per page.
  - The active word is accent yellow with a small pop; unsaid words sit at 72% opacity.
  - Borderless, with a double soft shadow for readability.
- Labels and pills: Montserrat 800 with wide tracking.

## Colour
- Accent `#FFD23F` (warm yellow)
- Negative `#FF3B3B` (stamps, strikes)
- Positive `#3DDC84` (checks, "good to go")
- Ink `#0B1416`

## Motion
- Jump-zoom at every cut (alternate ~1.00 / ~1.12) plus a slow 3–6% push within each segment.
- Punch-in of 5–10% on emphasis words.
- Camera shake only on a stamp moment.
- Easing `cubic-bezier(0.16,1,0.3,1)` out and `(0.65,0,0.35,1)` in-out. Never linear.
- Something changes every 1–2.5 s.
- Signature pieces to reuse:
  - wobble word + speech bubbles
  - A → B with a drawn arrow and a highlighted pill
  - growing bars
  - red stamp with shake
  - checklist with drawn ticks
  - bobbing arrow "HERE"
  - green "GOOD TO GO" pill
  - final three-word stack in the accent colour

## Texture and grade
- Vignette and fractal film grain (opacity 0.07, overlay), so it reads as filmed and not as AI.
- Gentle grade: contrast 1.05, small mid lift, saturation 1.06. Adjust per footage; no colour shifts.

## Sound
- Music: a royalty-safe bed (editing-pack tracks) at ~0.085, fading in and out. No commercial songs (copyright claims).
- About 10 SFX per 30 s, each tied to a visible event and attack-compensated:
  - whoosh on cuts
  - pop on bubbles
  - whip on a reveal
  - impact on stamps
  - clicks on ticks
  - ding on positives
  - "wrong" on negatives
- Master Reels at -11 to -12 LUFS with true peak ≤ -1.4 dB.

## Edit feel
- Later take wins. Cut only in real silence. Keep 1.0× speed so it feels natural.

## Rules learned from corrections

<!-- "Save this rule in the my-style skill." → append here -->
