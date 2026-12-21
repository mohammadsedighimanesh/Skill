---
name: novarvand-Motion-04-Build
description: "نوآروند، موشن‌گرافیک، مرحلهٔ ۴: ساخت کامل موشن روی زمان صدا، موسیقی و افکت، زیرنویس، کنترل کیفیت و خروجی نهایی. Builds the animation from the approved storyboard and voice timing with HyperFrames (or Remotion, Manim), adds sound and captions, checks frames, renders and exports. Triggers: موشن را بساز، رندر موشن، خروجی موشن، ساخت نهایی موشن، زیرنویس موشن؛ build motion graphics, render explainer, HyperFrames build. Not for web page animation (novarvand-Frontend-Build) or editing filmed footage (edit-studio)."
---

# Novarvand - Motion - 04 - Build

Input: approved `02_storyboard.md`, `03_voice/narration.wav`, `timing.json`. Output: `04_build/` (editable project) and `05_output/`.

## Show first (Persian, one line)
«نوآروند، موشن، مرحلهٔ ۴ از ۴: ساخت و خروجی | قبلی: `novarvand-Motion-03-Voice`»

## Step 1 - One engine

| Engine | Use when | Skills |
|---|---|---|
| **HyperFrames** (default) | almost everything: text, glass, shapes, charts, 3D scene | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`; copy a look: `style-sampling`, `reverse-any-video` |
| Remotion | the owner already has a Remotion project, or many versions from data | `remotion-create`, `remotion-official-best-practices`, `remotion-render` |
| Manim | formulas, proofs, geometry | `manim`, `manimce-best-practices` |
| animate-canvas | a hand-made look (cut paper, crosshatch ink, riso, sketchbook, pixel, isometric line, math) or a story told in one canvas with a score made in code | `animate-canvas`: follow its three check-ins; its `review` tool measures cut-off and overlapping text, the loudest moment and LUFS |

HyperFrames rules for this line:
- Use the official version (plugin `hyperframes:*`, or the same-named installed skills). Read its SKILL.md before writing a scene; its contract and commands win over older notes.
- It asks to send a usage note to its maker. Default here is **do not send**; send only if the owner says yes. No cloud render or publish without a yes.
- Its tool is downloaded on first use: tell the owner what is downloaded and check Node and FFmpeg with its `doctor` command first.
- Search its registry before hand-writing an effect: ready glass panels, charts, captions and transitions exist.

## Step 2 - Build on the voice
1. Copy fonts, voice and pictures into the project (local files only, no web links at render time).
2. Every frame is a pure function of time: no `Math.random()` or clock time; use a seeded random so a re-render is identical.
3. Scene lengths come from `timing.json`, never from guesses. One scene a file; timings live in one place so a new voice line only moves numbers.
4. Animate to the **meaning**: the thing appears on, or 2-4 frames before, the word that names it. Enter 0.3-0.6 s, leave faster than entering, then hold still long enough to read. One hero movement at a time.
5. Persian: set right-to-left on the text box, animate whole words or lines, never single letters. Put mixed Persian and Latin text in separate direction-isolated pieces. Use Persian digits unless the owner wants Latin.
6. Build the turn (the key moment) first, then the opening, then the rest. If the key moment is weak, more effects elsewhere will not save it.

## Step 3 - Sound and captions
- Music from a licence-free source or the owner's file; write the source and licence in `04_build/credits.md`. Keep it 12-18 dB under the voice, lower during speech, and let it end on purpose.
- Effects only for visible actions, few and quiet (`earshot` makes them offline; `openverse-sfx` finds CC0). Useful pairs: card or paper enters → paper or whoosh; underline → marker; badge → pop or chime; verdict → stamp or low drop; typing → keys; before a reveal → riser. Put the payoff hit in a pause, not under a spoken word.
- Captions from the approved script text with the times of `timing.json`, at most 2 lines, not over the main picture. Always also write a separate `.srt`.

## Step 4 - Check before the owner sees it
Run the engine's own checks, then look at pictures: at least one frame in the middle of every shot and one around every transition, in a contact sheet. Pass only if:

- [ ] Persian letters joined, right order, correct words, no missing glyphs
- [ ] nothing cut, overlapping or outside the safe area; text readable on its brightest frame. Do not trust the eye on a small contact sheet: measure the text boxes (the engine's check, or `animate-canvas` `review`) against the safe area and against each other
- [ ] each shot matches its voice line; text stays long enough to read
- [ ] no empty or frozen stretch that was not planned; end frame held at least 1 s
- [ ] style values (colours, radius, easing) are the same across shots
- [ ] sound: voice clear over music, no click, −14 LUFS for social or −16 otherwise, peak at most −1 dBTP

Fix, then make a low-size preview with sound. Ask: «پیش‌نمایش تأیید است؟»

## Step 5 - Final
Render after approval: MP4 H.264, yuv420p, 30 fps, AAC 48 kHz, faststart. Check the file with `ffprobe` (size, length, sound) and view frames decoded from the file itself. Another shape (9:16, 1:1) means placing the elements again, not cropping; check the text of every shape separately, since a caption that fits 16:9 can run off 9:16. Deliver: video, `.srt`, cover picture, credits, project folder; set `approved.preview` and the output path in `state.json`. Report which checks were done by machine, and that movement and listening must be judged by the owner.

CinaTech rules for a finished motion video (owner's rule 2026-12-21):
- The CinaTech opening card, end card and credits are written in **IRANSans** (Persian and Latin). If IRANSans is not installed on this computer, stop and tell the owner; do not fall back to another font.
- A video longer than 3 minutes is also delivered for Instagram as parts, each a whole Reel **under 3 minutes** (2:58 at most with its cards), with the fewest parts: 4 minutes becomes 2 parts (2 + 2, or 1:30 + 2:30 where the story breaks better). Parts follow each other with nothing repeated or left out, every cut falls in a pause of the voice at the end of a scene, and each part has its own card «بخش k از N», end card and cover. Follow Step 3b and the part checks of `cinatech-11-export`.

## Free fonts and colour (Latin text only)
Persian text keeps its Persian font (IRANSans for CinaTech, otherwise the brand's). For Latin words, code or numbers on screen:
Mona Sans (GitHub, OFL, variable width and weight) for clean titles; Maple Mono (OFL, rounded, ligatures) for code;
Departure Mono (pixel, retro) for a tech or nostalgic look. Copy the font file into the project and note its licence in
`credits.md`. For gradients that must look like real paint mixing (blue and yellow give green, not grey), use
`spectral.js` (MIT) to compute the in-between colours.
