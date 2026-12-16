---
name: novarvand-Frontend-Build
description: "نوآروند، فرانت، ساخت: پیاده‌سازی طراحی با React، Next.js، Tailwind و shadcn، ساخت PWA نصب‌شدنی و آفلاین، انیمیشن، راست‌چین، دسترس‌پذیری، سرعت و تست. Code half of the Novarvand frontend pair: reads the project, builds components and pages from tokens, adds PWA, motion, RTL, then proves it in a browser with tests and Core Web Vitals. Triggers: نوآروند فرانت ساخت، کد فرانت، ساخت سایت، ری‌اکت، نکست، PWA، وب‌اپ نصب‌شدنی، سرعت سایت، انیمیشن سایت؛ Novarvand frontend build, React, Next.js, Tailwind, PWA, offline web app, Core Web Vitals. Not for choosing the look (novarvand-Frontend-Design) or the server (novarvand-Backend-Build)."
---

# Novarvand - Frontend - Build

## Show first (Persian, one line)
«نوآروند، فرانت: ۱ طراحی `novarvand-Frontend-Design` ← ۲ ساخت (الان) | سرور: `novarvand-Backend-Build` | اپ: `novarvand-App-Capacitor`»

## Step 1 - Read before writing
Find framework, version, styling, component library, state, tests and scripts. Keep them. No second UI library. If there is no design, make a short one first with `novarvand-Frontend-Design`, or say that the default look is being used.

New project: plain site → static HTML or Astro; app behind login → React with Vite; pages that need search engines or server data → Next.js. Say which and why in one sentence. Check current versions in the official docs, not from memory.

## Step 2 - Open only what the job needs

| Job | Skill |
|---|---|
| Components and theme | `shadcn`, `tailwind-design-system`, `building-components` |
| React and Next.js patterns | `vercel-react-best-practices`, `vercel-composition-patterns` |
| Server data, shared state | `mr-tanstack-query`, `mr-zustand-state-management` |
| **PWA** | `offline-first-pwa` for the rules; `mr-pwa-development` for manifest, worker, push (the first one wins if they differ) |
| Ready animated components (copied into the project through the shadcn CLI, so the code is ours) | **SmoothUI** (MIT; React, Tailwind, Motion), **UI Layouts** (MIT; layouts and sections, needs `motion clsx tailwind-merge`), **Canvas UI** (WebGL/WebGPU effects over real HTML; licence MIT + Commons Clause: fine inside a site, but its components may not be resold or redistributed as a kit). Copy one component, read it, adapt it to the tokens; never add a whole second UI library |
| Scroll-driven page | `scroll-craft` (engine, device kit, desktop/mobile/reduced-motion screenshots); `gsap-scrolltrigger` for single effects |
| Motion | `framer-motion`; `gsap-core` with `gsap-react` and `gsap-performance`; `vercel-react-view-transitions` |
| Persian and other languages | `mr-rtl-internationalization`, `mr-internationalization-i18n` |
| Accessibility, speed | `frontend-a11y`, `web-quality-audit`, `core-web-vitals`, `fix-layout-shift` |
| Tests | `react-testing`, `e2e-testing`, `break-ui` |
| Safe browser code | `owasp-security` |
| Vue, Nuxt, Svelte | `mr-vue-pinia`, `mr-nuxtjs-vue-typescript`, `mr-svelte` |

## Step 3 - Build
Tokens → small parts → one full page with real data → the rest. Each data view has loading, empty, error and slow-network states. Forms keep what was typed after an error. Nothing secret in browser code: every variable sent to the browser is public. Check permission on the server; hiding a button protects nothing. No raw HTML from users without a sanitizer.

## Step 4 - PWA (when asked, or the app must work offline)
1. HTTPS, `manifest.webmanifest` with name, short name, `start_url`, `display`, theme colours, 192 and 512 px icons plus one maskable, `dir: "rtl"` and `lang: "fa"` for Persian.
2. A service worker that stores what the app needs to open; versioned cache; old caches removed; a visible «نسخهٔ جدید آماده است» instead of a silent swap.
3. Never keep one person's private answers for another: clear on sign-out. Payments and sign-in always go to the network.
4. Offline: say what works, queue writes with an id so a repeat does not save twice.
5. iPhone: no automatic install prompt, so show short instructions; web push works only for the installed app. Check current platform limits before promising.
6. Test for real: install it, turn the network off, reload, publish a new version, reload again.

Stores need a shell: continue with `novarvand-App-Capacitor`.

## Step 5 - Prove it
Run type check, lint, tests and the production build. Open the built version in a browser at 390, 768 and 1440 px: click through the main path, read the console, take pictures. Measure Lighthouse or Web Vitals on that build; targets LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (INP needs real use, so a lab number is only a hint). Try keyboard only, zoom 200%, reduced motion, very long Persian text. A scroll-driven page also gets screenshots at several scroll positions on desktop and phone, and once with reduced motion (the story must still read without movement).

Report numbers and pictures, what was not tested, and the files changed. Publishing needs a clear yes.
