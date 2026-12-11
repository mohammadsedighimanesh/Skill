# From zero: a new film with Vivix, locked room (for Claude AND Codex)

Every stage ends with a gate. A FAIL stops the next stage. Paid Vivix runs need the owner's yes, one clip at a time.

## Stage 1 — Screenplay to shot list (FilmGuard)
- Split the story into 5 s clips. For each clip write: start state, end state, action timeline, camera (LOCKED unless the script says otherwise).
- Every change of place gets a bridge clip (walk, crawl, turn). No teleport.
- Object bible: every still object with count, size and shape (e.g. ONE small single window with two panes; ONE wicker basket; LOW rounded shelf with short feet). Save as `BIBLE/objects.md`.

## Stage 2 — Blender room map (layout only, never final look)
- Build the room in Blender from the bible: walls, window, bed, shelf, rug, door, at real sizes. One camera per locked framing, fixed focal length, saved in the .blend.
- Characters as simple proxies at their positions for every keyframe (start/end of each clip).
- Render per keyframe: `BLENDER/<clip>_<start|end>_layout.png` + a depth/outline pass. These fix WHERE things are, not how they look.
- Check: same camera matrix for all keyframes of one framing (print `cam.matrix_world` and `lens`; must be identical).
- Do NOT copy Blender object shapes into the final art (the tall-shelf mistake). Shape comes from the bible.

## Stage 3 — One master room plate per framing
- Make ONE finished, empty room image per camera framing (`PLATES/<framing>_ROOM.png`), exactly the video size (e.g. 1920×1072), aligned to the Blender layout render.
- Gate: overlay the plate on the Blender outline; window, bed, shelf edges coincide. Object counts match the bible.

## Stage 4 — Keyframes = plate + characters (Codex does this)
- Every keyframe of that framing uses the plate PIXELS as canvas; only characters, held props, light beams and quilt folds under a character are painted on top. Character position/scale from the Blender proxy render.
- Output exactly the plate size. No extra rows, no resize.
- Codex self-check before delivery, for every image (scripts in `scripts/`):
  1. `python roomfit.py PLATE IMG` → scale 1.000, dx 0, dy 0.
  2. `python overlay.py PLATE IMG out.jpg` → room grey, no double edges.
  3. crops at 100 % of window, shelf, basket, slippers, door, plus character seams.
  4. one strip per object across ALL keyframes (same shape every time).
  5. `python overlay.py PREV_KEYFRAME IMG` for continuity of characters (pose jumps need a bridge).
  Record PASS/FAIL/UNVERIFIED per image in `QA/REPORT.md` with the numbers. Do not deliver a FAIL.
- Claude repeats the same checks independently before any clip.

## Stage 5 — Clips (Claude, with the owner's yes)
- first = real last frame of previous accepted clip; last = PASS keyframe on the same plate.
- Prompt: LOCKED CAMERA block + exact object list/counts + timed action + no morph.
- After: fixstretch, raw-vs-zoomfix diff, gridded 20-frame sheet, object crops, objtrack. Report; wait for yes.
- If the real last frame drifts from the plate (>0 px room shift), the NEXT keyframes are rebuilt on that real frame before continuing.

## Stage 6 — Assembly
- Joins checked frame by frame; then narrator, dialogue, music, SFX last.
