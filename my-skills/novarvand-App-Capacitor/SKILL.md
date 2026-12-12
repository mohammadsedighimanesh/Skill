---
name: novarvand-App-Capacitor
description: "نوآروند، اپلیکیشن چندسکویی با Capacitor: یک کد وب برای اندروید، آیفون و PWA، و تبدیل سایت موجود به اپ. Web-code route of the Novarvand app line: decides if Capacitor fits, wraps React, Vue or plain web, adds plugins, offline data, secure storage, native feel, and runs it on a phone. Triggers: نوآروند اپلیکیشن، نوآور اپ، کپسیتور، سایت را اپ کن، یک کد برای اندروید و آیفون، اپ از روی سایت؛ Novarvand app, Capacitor, web to app, hybrid app, Ionic. Not for Flutter, React Native, Python or desktop apps (novarvand-App-Native) or store upload (novarvand-App-Release)."
---

# Novarvand - App - Capacitor

## Show first (Persian, one line)
«نوآروند، اپ: ۱ ساخت با Capacitor (الان) یا `novarvand-App-Native` ← ۲ انتشار `novarvand-App-Release`»

## Step 1 - Is it the right route?
Good: there is a site or a web team, forms, content, shop, booking, dashboards, one code for Android, iPhone and web. Not good: heavy 3D or games, long background work, deep system features → `novarvand-App-Native`. Only needs «نصب روی صفحهٔ گوشی» → a PWA from `novarvand-Frontend-Build` is cheaper. Say the choice and the reason.

**Build machine:** Android builds on Windows with Android Studio. iPhone builds need a Mac with Xcode or a cloud build service (account, usually paid, needs a yes). Say it at the start, not at the end.

## Step 2 - Open what is needed

| Job | Skill |
|---|---|
| New app | `capacitor-app-creation` |
| Existing site to app | `webapp-to-capacitor` |
| Daily work, setup, problems | `capacitor-app-development`, `capacitor-expert` |
| React | `capacitor-react` |
| Camera, files, notifications and others | `capacitor-plugins` |
| Offline data and sync | `capacitor-offline-first` |
| Storage, links, WebView safety | `capacitor-security` |
| Look | `novarvand-Frontend-Design`, `apple-liquid-glass`, `material-design-3`, `mobile-native` |

Read the current docs at https://capacitorjs.com/docs for the version, minimum Node, Android and iOS before running a command.

## Step 3 - Build
1. The web app must build and work on a 390 px screen first. Output is local files in `webDir`; do not point the released app at a live site address: it breaks offline and stores often refuse plain site wrappers.
2. Choose the app id once (`com.company.app`); changing it after release makes a new app.
3. Add platforms, then build and sync after each web change. Keep the `android/` and `ios/` folders in git; keep keys and `.env` out.
4. Native feel: safe areas, Android back button, keyboard that does not cover the field, status bar, touch targets of 44-48 px, no hover-only actions, right-to-left.
5. Ask for a permission at the moment of use, with a reason, and work without it if refused.
6. Tokens go to secure storage, not `localStorage` or Preferences. All traffic on HTTPS. Check every link that opens the app.
7. Server calls come from the app's own origin: allow exactly the origins Capacitor uses, not `*`.

## Step 4 - Prove it on a phone
An emulator is the minimum, a real phone is the test: first open, back button, rotate, flight mode, return after an hour, permission refused, Persian keyboard, big font, small old phone. Show pictures from the device and say which platforms were **not** run. Then `novarvand-App-Release`.
