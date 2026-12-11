---
name: locked-set-studio
description: Hub for making AI films with a LOCKED set — the room, window, furniture and props never move, grow, shrink, appear or disappear. Three parts, callable separately: locked-set-plan (script → shot list → object bible → Blender room/camera map), locked-set-keyframes (room plate + characters, frame-by-frame self-check; for Codex or any image tool), locked-set-vivix (5 s first/last-frame clips in Vivix with stretch fix and object tracking). Use for any first/last-keyframe image-to-video film where continuity of the set matters.
---

# Locked Set Studio

Goal: images that need no later correction, and clips in which still objects stay at the same pixel position and size.

| Part | Folder | Who runs it | Output |
|---|---|---|---|
| 1. Plan | `skills/locked-set-plan` | director / Claude | shot list, `BIBLE/objects.md`, Blender layout renders |
| 2. Keyframes | `skills/locked-set-keyframes` | Codex or any image tool | `PLATES/*_ROOM.png`, PASS keyframes + `QA/REPORT.md` |
| 3. Film | `skills/locked-set-vivix` | Claude (paid: needs owner's yes) | accepted clips + QA sheets |

Run in order for a new film (full map: `references/from-scratch-pipeline.md`). Call a single part when the earlier ones already exist. A FAIL at any gate stops the next part.

Shared tools in `scripts/` (Python 3, Pillow, numpy; `roomfit.py`/`objtrack.py` need `opencv-python-headless`; `fixstretch.py` needs ffmpeg):
- `overlay.py A B out.jpg` — A red, B cyan; grey = aligned, double edges = moved.
- `roomfit.py A B …` — room scale and shift between images (target: scale 1.000, 0 px; trust only with many inliers).
- `diffchk.py ref img out.jpg` — % pixels changed.
- `fixstretch.py in.mp4 out.mp4` — undo the gradual horizontal stretch some generators add.
- `objtrack.py clip.mp4` — movement of still objects through a clip.

Global rules: never print API keys; every paid generation needs an explicit yes for that item; never auto-retry; never overwrite or delete originals (new names); report to the owner in their language, prompts in English.

Works together with `filmguard` and `frame-continuity-review` if installed.
