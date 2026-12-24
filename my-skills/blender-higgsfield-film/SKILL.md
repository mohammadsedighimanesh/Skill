---
name: blender-higgsfield-film
description: End-to-end method for making an AI film shot by shot with a matched Blender 3D previz plus a start-frame image, then generating each clip on Higgsfield (Happy Wan references mode, Seedance, Kling…). Use for any film/series/short where video is generated from image + motion reference, when the owner says "با بلندر و هیگزفیلد بساز", "Blender previz", "Happy Wan", "فیلم با هیگزفیلد", or asks how to plan, check and generate shots so nothing jumps between shots. Orchestrates blender-matched-previz, frame-continuity-review and filmguard.
---

## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# Blender + Higgsfield film pipeline

Lessons from a full episode (216 shots). Order matters: **story → shot list → Blender layout → start frames that match Blender → frame-by-frame check → video one shot at a time → assembly check.** Never skip a gate. Activate `filmguard` for the whole run and `frame-continuity-review` for every image.

Report to the owner in their language (Persian if they write Persian). Prompts for image/video models in English.

## Stage 0 — Project rules file (once)
Write `00_قواعد_پروژه.md` (or English equivalent) with: resolution (e.g. 720p only), fps 24, look/clothing rules, forbidden things (e.g. a character never shown, a child never speaks, no close-up of a creature's hand), voice language and model, cost rules. Every prompt and every check reads this file. Template: `references/folder-layout.md`.

## Stage 1 — Script and shot list (FilmGuard Gate A)
- Lock the screenplay. Break into scenes → shots with stable IDs `Sxx-SHyyy`, duration (model-supported: 5/8/10 s), start state, end state, action beats, camera, dialogue owner.
- Record **film order** separately from shot numbers (edits reorder shots). Every continuity check uses film order, never numeric order.
- Keep a bible per location (fixed objects: seat stone shape, paths, rocks), per character (hair, hides, which shoulder a skin is on, scars, held props), per prop (who holds it, when it changes hands).

## Stage 2 — Blender layout and matched motion previz
Use skill `blender-matched-previz`. Output per shot: `03_بلندر_حرکت_همقاب.mp4` (animated, same duration as the shot) and `03_بلندر_همقاب_روی_عکس.png` (frame 1 overlaid 50/50 on the start frame).
- Blender decides **geography and blocking** (who stands where, walk directions, 180° axis, camera height/lens). Images must follow Blender, not the other way round — when an image disagrees with the locked blocking, fix the image.
- If a start frame already exists, build the shot camera-relative so Blender frame 1 lines up with it; mark each shot ✅ matched / تقریبی approximate / ❌ failed.

## Stage 3 — Start frames (keyframes)
- Generate or fix one start frame per shot (Codex, GPT-image, Higgsfield image…). Feed: Blender frame-1 render as layout, location reference, character turnaround/face refs, previous shot's last state.
- Hand-off package per shot for an external tool (Codex): folder with `image1_اصلی.png`, references `image2…`, `prompt.txt`, `پذیرش.md` (acceptance criteria), root `AGENTS.md` telling it to save `خروجی_v1.png`, never overwrite, never edit outside the folder, write a report. See `references/codex-handoff-folder.md`.

## Stage 4 — Frame-by-frame image gate (frame-continuity-review)
For **every** shot, in film order: start frame vs location ref, vs character refs, vs previous shot end state, vs Blender frame 1. Check people count, faces, hair, costume side (left/right shoulder), props and who holds them, set objects shape, light/time of day, screen direction. Result PASS / FAIL / UNVERIFIED written into `00_وضعیت.md`. FAIL never goes to video. Compare at equal scale (a wrong-scale comparison once wasted paid credits). Typical FAILs found: missing people, wrong count in crowds, props already in hand before being picked up, kneeling vs standing across a cut, round vs flat stone, mirrored hide.

## Stage 5 — Video generation on Higgsfield (one shot at a time, paid)
Details and parameters: `references/higgsfield-video.md`.
- For CinaTech only as the policy block at the top says (owner decision 2026-12-24: Seedance 2.6 Flash or Happy Wan, a separate yes for every take): **Happy Wan references mode** — `image_references` = approved start frame, `video_references` = Blender mp4 → motion and blocking follow Blender, look follows the image. 720p. Cost ≈ 2 credits/second (check with the estimate tool every time).
- Before each generation: quote cost, get a clear yes. No automatic retry; each retry needs a new yes.
- After each clip: extract frames (start, 25%, 50%, 75%, end) and review; for continuous action, the next shot's start must match this clip's real last frame.
- Dialogue close-ups: generate voice first (e.g. ElevenLabs), then lip sync only for mouths seen up close.

## Stage 6 — Assembly (FilmGuard Gate D)
Cut in film order, check every join, colour-grade known jumps (light jump between scenes, skin tone drift) instead of regenerating. Save each report in `گزارش‌ها/` and append to the project journal.

## Hard rules learned
- One source of truth per decision: locked decisions file; never let an image silently change blocking.
- Never overwrite originals: new names (`_v2`), archive replaced start frames in `_بایگانی`.
- Status file per shot (`00_وضعیت.md`) with lines for: Blender, continuity, video, voice.
- Verify outputs by actually looking (contact sheets with 10% grid). Agent reports are not proof.
- Parallel agents: give each its own scratch subfolder.

## راکورد در پروژهٔ سیناتک
[مسیر مشترک Blender و Higgsfield](references/cinatech-review.md) را در مرحلهٔ مربوط بخوان. اولویت با نسخهٔ قفل‌شدهٔ پروژه و دروازهٔ جاری سیناتک است. اتود، سبک نمونه، مدل پیش‌فرض و هزینهٔ آموزشی جای تصمیم مصوب را نمی‌گیرند.
