# Style bible — رنگ، فونت، نماد، زیرنویس

## Palettes (pick one per book, store in 00_series_bible.md)
- **glass-dark** (default): background deep navy gradient #0B1026 → #141B3D with soft colour blobs; glass cards rgba(255,255,255,0.08) + 1px border rgba(255,255,255,0.18) + blur; text #F4F6FF; accents: sky #5EC8FF, violet #8B7CFF, amber #FFB547, coral #FF6B6B, mint #3DDC97.
- **clean-light**: background #F7F8FC, cards white with soft shadow, text #1B2340, accents #3366FF, #FF8A3D, #18B87A.
- **blueprint**: background #0E2A47 with 40px grid lines rgba(255,255,255,0.06), white line art, accent #FFD166.
- **chalkboard**: background #1F2A24 with noise, chalk-white strokes, accents #F6E58D, #7ED6DF.

Use one accent per concept family and keep it for the whole series (e.g. "blue light" is always sky).

## Typography
- Persian: Vazirmatn (default, OFL, `@remotion/google-fonts/Vazirmatn`), alternative Estedad. Titles 800–900 weight, body 500–600.
- Sizes at 1080p: episode title 96–120, shot heading 64–76, labels 36–44, small notes 28. Never below 26.
- Always `direction: rtl`; numbers in Persian digits on screen (۰–۹) unless a formula.
- Latin terms smaller (0.7×) under the Persian term.

## Icons and shapes
- Prefer simple filled + line icons drawn in SVG in code (sun, eye, molecule, wave, arrow, book, check, question). Consistent 3px stroke, rounded caps.
- One hero element per shot, ≥ 180 px tall, with a soft glow in its accent colour; secondary elements no glow.

## Motion language
- Entrances: spring scale 0.85→1 + fade, 12–18 frames; text by word stagger 2–3 frames.
- Continuous life: slow drift/rotation/pulse on the hero, flowing particles along paths, waves that move.
- Exits: fade + slight move, 8–12 frames; carry elements across shots when they continue.
- Camera: slow push-in (scale 1→1.04) over a shot; no shake.
- Transitions between shots: soft wipe or cross-fade 10–15 frames; chapter cards between sections.

## Subtitles
- Enabled/size/position from settings. Font Vazirmatn 700, white, with a dark rounded pill rgba(5,8,20,0.62) and padding 14×28, max width 80% of frame, max 2 lines, centered, RTL.
- Bottom margin 70 px (bottom) or 22% (lower-middle). Size medium 46 / large 58 / xlarge 70 px at 1080p.
- Split narration lines into chunks of ≤ 9 words aligned with the audio timing; highlight option colours the current word with the amber accent.
- Content keep-out zone: bottom 22% of the frame when subtitles are on.

## Intro / outro
- Intro 3–4 s: series title + chapter number + episode title on glass card over animated background.
- Outro 3–4 s: recap line + next episode title + credit.
