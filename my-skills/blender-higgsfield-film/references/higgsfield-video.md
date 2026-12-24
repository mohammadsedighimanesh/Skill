# Higgsfield video — practical notes

## Happy Wan (references mode) — default for Blender-driven shots
- Inputs: `image_references` = start frame (PNG, approved PASS); `video_references` = Blender previz mp4 (same duration, 24 fps, 1280x720).
- Resolution: the owner chooses it at the yes for each take; a 720p first take for a new method or model is an option, not a default, and no 480p draft is made (720p and 1080p takes were made on 2026-12-23 and 24). The limits of each model are kept, with the date they were read, in `../../shot-reconstruction/scripts/models.json`; read the live record again when that date is older than 30 days.
- Audio references: the model accepts them (up to 10, 2 to 45 s each, live record of 2026-12-24), but we never tested them on Happy Wan, and no model kept the timing of an approved voice in a wide shot with two speakers. Lip plan per line: `../../shot-reconstruction/references/video-guide.md`, step 6.
- `start_image` cannot be combined with reference media on `happy_wan`.
- Owner decision, 2026-12-24: until new models arrive, build with Seedance 2.6 Flash or Happy Wan; Happy Wan Prime is not used.
- Cost on 2026-12-24 with guide video and images: about 2 credits per second at 720p and 4 at 1080p. Prices change: always call the cost-estimate tool with the real inputs and quote it before generating.
- Prompt (English): describe the look, the action beat by beat with timing, camera ("camera follows the reference video motion exactly"), and negatives (no extra people, no new props, keep costume, keep set objects, no morphing, no camera shake).
- Upload media → confirm → generate → wait for job → download to the shot folder as `04_ویدئو_v1.mp4`.
- Lip sync: Happy Wan Edit (Lip Edit) only for mouths seen up close; voice made first.

## Other models (choose by need)
- Seedance 2.x: strong multi-shot/cinematic, start+end frame; use when no Blender motion is needed.
- Kling: good start/end frame interpolation.
- Local free option first if the project has one (e.g. MiniMax H3 on local GPU).

## QC after each clip
Extract frames at 0/25/50/75/100% (ffmpeg `-vf select`), contact sheet, compare to start frame and Blender. Check: identity drift, extra limbs/people, props appearing, set objects moving, direction of walk vs Blender. FAIL → report with cost of a retry; wait for yes.

## ffmpeg
- Encode Blender frames: `ffmpeg -framerate 24 -i f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 out.mp4`
- Last frame: `ffmpeg -sseof -0.05 -i clip.mp4 -frames:v 1 last.png`
