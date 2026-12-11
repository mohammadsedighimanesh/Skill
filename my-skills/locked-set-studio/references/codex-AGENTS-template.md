# AGENTS.md — image package (copy and fill)

Use skill `locked-set-keyframes` (in locked-set-studio). Also `frame-continuity-review` if installed.

Inputs: `PLATES/<framing>_ROOM.png` (canvas, exact size W×H) · `BLENDER/<shot>_layout.png` (character place/scale) · `BIBLE/objects.md` (counts, shapes) · `SHOTS/NN_<shot>/00_BASE_IMAGE_edit_this.png` (pose, identity).
Output: `OUTPUT/<name from OUTPUT_NAME.txt>`, exactly W×H.

Use the plate pixels as the final canvas. Change only characters, held props, light, bedding under a character. Nothing added, nothing removed.
Run the self-check of locked-set-keyframes section C on every image and write `QA/REPORT.md`. Deliver only PASS.
