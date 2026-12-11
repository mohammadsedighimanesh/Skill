# Higgsfield video — practical notes

## Happy Wan (references mode) — default for Blender-driven shots
- Inputs: `image_references` = start frame (PNG, approved PASS); `video_references` = Blender previz mp4 (same duration, 24 fps, 1280x720).
- Resolution 720p only (owner rule; higher costs more and was not needed).
- Do NOT pass audio references in References mode.
- Cost ≈ 2 credits per second → 5 s ≈ 10, 8 s ≈ 16, 9 s ≈ 18. Always call the cost-estimate tool and quote it before generating.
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
