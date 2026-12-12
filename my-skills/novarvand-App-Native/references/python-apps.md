# اپ چندسکویی با پایتون

The Flet part was read from its official docs on 2026-12-12; open the linked page again before starting, versions move fast. The BeeWare, Kivy and PySide parts are short pointers from general knowledge: read their own docs first.

| Tool | Runs on | Best for | Weak point |
|---|---|---|---|
| **Flet** | Android, iOS, Windows, macOS, Linux, web | forms, dashboards, business and AI tools by a Python person; Flutter look | packages with C code need ready mobile builds |
| **PySide6 (Qt)** | Windows, macOS, Linux | serious desktop software, tables, charts, engineering | not the choice for phones; LGPL terms must be followed |
| **BeeWare: Toga + Briefcase** | desktop, Android, iOS, web | controls that look native on each system | fewer ready controls |
| **Kivy** | desktop, Android, iOS | drawing, touch, simple games | look is not native; Android packing is done on Linux or WSL |

## Flet
Docs: https://flet.dev/docs/ , publishing: https://flet.dev/docs/publish/

- Needs Python 3.10 or newer. New project with uv: `uvx --with flet-cli flet create my-app`, then inside it `uv run flet run`. Check the setup: `uvx --with flet-cli flet doctor`.
- Try on a phone without building: install the Flet app on the phone, same Wi-Fi, `uv run flet run --android` (or `--ios`), scan the QR code.
- Build: `flet build apk`, `aab`, `ipa`, `windows`, `macos`, `linux`, `web`.

| Output | Build on | Needs |
|---|---|---|
| Android | Windows, macOS, Linux | JDK 17 and Android SDK (fetched at the first build if missing) |
| iPhone | macOS only | Xcode 15+, CocoaPods 1.16+, Apple developer account for a real device file |
| Windows | Windows only | Visual Studio 2022 or 2026 with "Desktop development with C++", Developer Mode |
| Web | any | static site, Python runs in the browser (large first load) |

Flutter is downloaded at the first build if it is not there: a big download, so tell the owner first.

- Before choosing Flet for a phone, list every package and check each one with native code (numpy, cryptography, opencv…) in Flet's list of mobile packages, then make a real test build with them.
- A built app may end at once: save state when it changes, not in an exit handler.
- Flet's API has changed between versions and old examples often fail: follow the docs of the installed version.
- Right-to-left support was not confirmed in the pages read: test the first Persian screen on a real phone before building the rest.

## PySide6
- Long work never runs in the window's thread: use `QThread` or `QThreadPool` and signals, and touch widgets only from the main thread.
- Persian: `app.setLayoutDirection(Qt.RightToLeft)`, bundled font through `QFontDatabase`.
- Packing: `pyside6-deploy` or PyInstaller in one-folder form; test on a clean Windows without Python. Unsigned files show a warning to users.
- Docs: https://doc.qt.io/qtforpython-6/

## BeeWare and Kivy
- Briefcase makes installers for desktop, an Android Gradle project and an iOS Xcode project: https://briefcase.beeware.org/en/stable/
- Kivy docs: https://kivy.org/doc/stable/ . Persian text needs shaping support; test joined letters first.

## Structure for all

```
app/        screens only
core/       logic, no import of the interface library
data/       storage and server calls
tests/      tests for core and data
assets/     fonts, pictures
```

`uv` for packages, `ruff` for style, `pytest` for `core/`. Server secrets never go inside the app: a packed Python app can be opened and read.
