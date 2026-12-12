---
name: novarvand-App-Native
description: "نوآروند، اپلیکیشن چندسکویی با ابزارهای دیگر: پایتون (Flet، BeeWare، Kivy، PySide)، Flutter، React Native و Expo، Kotlin Multiplatform، و دسکتاپ با Tauri و Electron. Picks one stack from the owner's language, target platforms and features, then builds and tests it. Triggers: اپ با پایتون، اپلیکیشن پایتون، فلت، فلاتر، ری‌اکت نیتیو، اکسپو، اپ دسکتاپ، نرم‌افزار ویندوز، چندسکویی؛ Python mobile app, Flet, BeeWare, Kivy, PySide6, Flutter, React Native, Expo, Tauri, Electron, cross-platform desktop. Not for wrapping a web site (novarvand-App-Capacitor) or store upload (novarvand-App-Release)."
---

# Novarvand - App - Native

## Show first (Persian, one line)
«نوآروند، اپ: ۱ ساخت (الان) یا `novarvand-App-Capacitor` ← ۲ انتشار `novarvand-App-Release`»

## Step 1 - One stack
Keep the stack of an existing project. Otherwise ask what is missing (platforms, the language they know, offline, special device features) and recommend **one**:

| وضعیت | پیشنهاد | Skills |
|---|---|---|
| پایتون می‌دانم، اپ برای گوشی و دسکتاپ و وب | **Flet** | [references/python-apps.md](references/python-apps.md), `uv`, `python-patterns` |
| پایتون، نرم‌افزار جدی ویندوز، مک، لینوکس | **PySide6 (Qt)** | [references/python-apps.md](references/python-apps.md) |
| پایتون با ظاهر بومی هر سیستم | BeeWare (Toga) | [references/python-apps.md](references/python-apps.md) |
| بهترین ظاهر یکسان روی اندروید و آیفون | **Flutter** | `flutter-apply-architecture-best-practices`, `flutter-build-responsive-layout`, `flutter-fix-layout-issues`, `flutter-setup-localization` |
| تیم React | **Expo / React Native** | `expo-overview`, `expo-router`, `expo-native-ui`, `react-native-best-practices` |
| تیم Kotlin | Compose Multiplatform | `compose`, `compose-platform`, `compose-architecture` |
| سایت دارم، نرم‌افزار سبک دسکتاپ | **Tauri** | `tauri-v2` |
| دسکتاپ با امکانات کامل Node | Electron | `electron-dev` |
| فقط اندروید / فقط اپل | native | `edge-to-edge` / `swiftui-pro`, `write-swift` |

**Build machine:** on Windows, Android, Windows and web can be built. macOS and iPhone need a Mac or a cloud build (account, usually paid, needs a yes).

## Step 2 - Skeleton first
Check current versions in the official docs. Make an empty app and run it on **every** target platform before adding features; a platform that does not build on day one will not build on the last day. Then: screens → local data → server → device features.

- Logic and data apart from screens, so it can be tested without a phone.
- Sign-in tokens in the system's secure storage. A key inside an app can be taken out: secrets stay on the server (`novarvand-Backend-Build`).
- Persian from the first screen: right-to-left, bundled Persian font, Persian digits, long words, mixed Latin.
- Offline: say what works, save locally, send later without doubles.
- Desktop: ask only for the folders and rights that are needed; signed updates only.

## Step 3 - Look
`novarvand-Frontend-Design` for the style; follow the platform's habits: `material-design-3` on Android, `apple-hig-design` on iPhone.

## Step 4 - Prove it
Logic tests, screen tests (`flutter-add-widget-test`, `flutter-add-integration-test`), then the app itself on an emulator or device with pictures: first open, back, rotate, no network, return later, big font. Say which platforms were not run. Next: `novarvand-App-Release`.
