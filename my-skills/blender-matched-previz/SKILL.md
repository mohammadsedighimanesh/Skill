---
name: blender-matched-previz
description: Build an animated Blender 3D previz for every shot of a film so that frame 1 lines up with the shot's start frame and the motion follows the script, then export an mp4 to use as the motion/video reference for Higgsfield (Happy Wan etc.). Use for "بلندر سه‌بعدی صحنه‌ها", "Blender previz", "هم‌قاب کردن بلندر با عکس", blocking, camera layout or motion reference for AI video. Headless Blender CLI with Python; no GUI needed.
---

# Blender matched previz

Goal per shot: `03_بلندر_حرکت_همقاب.mp4` (1280x720, 24 fps, exact shot duration) + `03_بلندر_همقاب_روی_عکس.png` (50/50 overlay of frame 1 on the start frame, 10% grid). Simple blockout (coloured capsules for people, boxes for props, planes/boxes for rocks, ground, sky) is enough — the video model takes look from the image and only motion/blocking from Blender.

## Setup
- Blender CLI: `blender -b --factory-startup --python build.py -- <SCENE> <still|anim> <tmpdir> [SH001,SH002]` (Windows path e.g. `C:/Program Files/Blender Foundation/Blender 5.x/blender.exe`).
- EEVEE, 1280x720, 24 fps, Standard view transform, 8 samples → fast.
- Python helpers need Pillow (overlay, contact sheet). Set `PYTHONUTF8=1` for non-Latin paths.
- Example code from a real episode in `scripts/` (adapt paths/names): `motion_lib_example.py` (Shot class, actors, walk/turn/kneel keys), `shots_example.py` (per-shot definitions), `build_motion_example.py` (runner), `overlay_on_frame.py`, `contact_sheet.py`.

## Method
1. **Read** the script beats, shot list, duration (from shot settings), film order, location bible.
2. **Location set** per location: fixed objects at fixed world positions (seat stone, paths, rocks, fire). Save one .blend per location/scene.
3. **Camera-relative build when a start frame exists** (most reliable): camera at origin looking +Y, lens/pitch from the image horizon (`pitch = atan((horizon_v-0.5)*sensor_h/lens)`); place each actor/prop by screen position (u,v 0..1) of its feet in the start frame plus a depth → frame 1 matches by construction. Limitation: no shared world between shots — record it.
4. **Animate** with keyframes per beat: move (dx,dy,0 — never negative z unless intended; a leopard once sank into the ground), turn, kneel/stand, pick up/hand over props (exactly one instance), camera push/pan/tilt as the shot says. Ease in/out. Durations from settings.
5. **Render still** (frame 1) → overlay 50/50 on start frame → look at the contact sheet. Adjust until people, props and horizon line up. Mark ✅ matched / تقریبی (approximate, say what differs) / ❌.
6. **Render anim** → ffmpeg encode → view a contact sheet of 5–8 frames across the clip (not only frame 1): check feet on ground, no pass-through, walk direction, axis, nobody appears/disappears.
7. Write status line in the shot's `00_وضعیت.md`, a per-scene report, keep scripts + .blend next to the episode.

## Gates
- If Blender blocking and the start frame disagree, decide which is right from the script/film order; the wrong one is fixed (image → re-make; Blender → re-key). Never send a shot to video while they disagree.
- Missing body/prop in the start frame (e.g. a character absent) → flag the image as FAIL for frame-continuity-review too.
- Parallel agents per scene/location are fine; give each its own scratch folder and script folder.
