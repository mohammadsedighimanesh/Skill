---
name: novarvand-Frontend-Design
description: "نوآروند، فرانت، طراحی: رابط و تجربهٔ کاربری با انتخاب سبک (اپلی، شیشه‌ای و Liquid Glass، متریال ۳، مینیمال، بروتالیست، نئومورفیسم، بنتو، سایبرپانک و ده‌ها سبک دیگر)، سیستم طراحی و پروتوتایپ. Design half of the Novarvand frontend pair: users, flow, style choice from a catalogue, tokens, real screens in HTML, critique; Persian right-to-left first. Triggers: نوآروند فرانت، نوآور فرانت، طراحی UI، طراحی UX، طرح اپل، طراحی شیشه‌ای، گلس، سبک سایت، زیبا کردن سایت، سیستم طراحی؛ Novarvand frontend design, Apple style UI, glassmorphism, liquid glass, design system, landing design. Not for production code (novarvand-Frontend-Build) or motion videos (novarvand-Motion-02-Storyboard)."
---

# Novarvand - Frontend - Design

Output in `design/`: `01_brief.md`, `02_style.md`, `tokens.css`, `screens/*.html`, `03_review.md`. The result must look chosen, not generated. Talk to the owner in Persian.

## Show first (Persian, one line)
«نوآروند، فرانت: ۱ طراحی (الان) ← ۲ ساخت `novarvand-Frontend-Build`»

## Step 1 - Brief
Read the project first: an existing design system wins over any new style. Ask in one message only what is missing: who uses it, the one main task, platform (site, PWA, phone, desktop), brand material, languages and direction, light/dark. Write the main task as a path of screens; cut every screen that does not serve it. For real user research open `design:user-research`; for a new flow draw a grey wireframe first (`od-tpl-wireframe-sketch`).

## Step 2 - Style
If the owner named a style or a site, go to its row in [references/styles.md](references/styles.md). If not, show the Persian list and recommend **three** with a reason tied to the audience. If the owner is unsure, render the same screen in those three styles, side by side, with real text, and let them choose by eye.

A landing page that should feel like an experience (scrolling plays a film, a layered hero, Apple-like product page): use `scroll-craft` for the plan — visitor journey, one emotional peak, at least four different motion devices and never the same one twice in a row, a hero built from separate depth layers, a separate mobile composition. Its picture and video generation through kie.ai is paid: use the owner's photos first, and generate only after a clear yes with the cost.

Open **one** main style skill, not several: two style skills together pull the design apart.

A named brand ("like Apple") means its manner: space, type, depth, movement. Do not copy its logo, pictures, texts or licensed fonts (SF Pro may not be served on the web; use the system font stack, with a Persian font such as Vazirmatn).

## Step 3 - Tokens
Free fonts for Latin text (Persian keeps Vazirmatn or the brand font): Mona Sans (GitHub, OFL, variable) for interface and titles, Maple Mono (OFL) for code, Departure Mono for a pixel/retro accent. For a palette or gradient that should mix like paint, compute the steps with `spectral.js` (MIT) instead of a straight RGB blend.

Write `tokens.css`: colours by role (background, surface, text, muted, line, accent, danger, success) for light and dark; type scale; spacing steps; radius; shadow; blur; durations and easing. Screens use tokens only. Check text contrast: 4.5:1 for normal text, 3:1 for large text and controls, also over glass and pictures.

## Step 4 - Screens
Make the main screen first in plain HTML/CSS with **real content**, then the rest. Every screen has its empty, loading, error and long-text state. Persian: `dir="rtl"`, logical properties (`margin-inline`), mirrored arrows but not mirrored logos or media controls, Persian digits by default, line height 1.7-1.9 for text.

## Step 5 - Look, then judge
Open it in a browser at 390, 768 and 1440 px, light and dark, take pictures and read them. Check with `impeccable` or `design:design-critique`, then `design:accessibility-review`. Typical generated-look faults to remove: purple gradient by habit, three identical cards, an icon over every title, everything centred, glass over a plain background, empty slogans.

## Gate
Show the pictures and the list of decisions. Ask: «طراحی تأیید است؟» Then hand over tokens, screens, states and behaviour notes to `novarvand-Frontend-Build`.
