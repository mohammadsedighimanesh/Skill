---
name: locked-set-vivix
description: Part 3 of locked-set-studio. Make 5 s clips in Vivix (or another first/last-frame video model) from PASS keyframes, one clip at a time with the owner's explicit yes, then fix horizontal stretch, compare raw vs fixed, and track still objects frame by frame. Use when turning locked-set keyframes into video.
---

# Locked Set — Film (Vivix)

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Shared tools: `../../scripts/` (inside locked-set-studio). Paid: each clip needs a clear yes for that clip. Never auto-retry. Never print the API key.

## 0. Episode image lock (always)
No clip is made until the episode image lock exists (`~/.claude/skills/cinatech-06-image/references/episode-image-lock.md`): all keyframes of all shots made, checked and approved by the owner. The locked end keyframe of the previous clip is the planned first frame of this one. The REAL last frame of the accepted previous clip is compared with it before use: `roomfit.py` 1.000 / 0 px, identity spec (fingers, eyes, size, costume), colours with `python ~/.claude/skills/cinatech-06-image/scripts/check_continuity.py` `colors`, same mark, pose and held object. Match: use the real frame as below. No match: stop; the take is rejected or the owner decides; the locked keyframe is never replaced by a drifted frame.
After each clip, check start, middle and end frames for costume colour and identity drift with the same script; drift is FAIL.

## Before each clip
- first frame = REAL last frame of the previous accepted clip (extract: `ffmpeg -sseof -0.1 -i prev.mp4 -update 1 last.png`); last frame = PASS keyframe.
- `roomfit.py first last` must be scale 1.000 / 0 px. If not, stop: rebuild the keyframe on that real frame (Part 2).
- Check the prompt text for outdated objects (old window type, wrong counts).

## Prompt skeleton (English)
"LOCKED CAMERA FOR ALL 5 SECONDS: no zoom, no push-in, no pan, no stretch, no cut. The <window, curtains, bed, drawings, shelf, basket, door> stay at exactly the same pixel position and size in every frame. <object shape lines from the bible>. 0–1.5 s: … 1.5–3.5 s: … 3.5–5 s: … No dissolve, no morph, nothing appears or disappears."
Always give BOTH first and last frame (first only = automatic zoom). Example runner: `../../scripts/vivix_run_example.py`.

## After each clip
1. `fixstretch.py clip.mp4 clip_zoomfix.mp4`.
2. Last frame of BOTH versions vs keyframe with `diffchk.py`; keep the lower (an intentional camera move makes the fix worse).
3. First frame vs previous last frame: 0 %.
4. Grid sheet: `ffmpeg -i clip.mp4 -vf "fps=4,scale=480:-2,drawgrid=w=48:h=54:t=1:c=red@0.5,tile=5x4" -frames:v 1 sheet.jpg` — still objects stay in the same cells.
5. Crops of sensitive objects at 10 moments (`fps=2,crop=…,tile=5x2`).
6. `objtrack.py` numbers (large values while a character passes in front may be false — confirm on the sheet).
7. Report cost, numbers, any small fault; send clip + sheet; wait for yes before the next clip. Keep rejected clips.

## Lessons
- Different room framing in first and last image → the whole room slides/grows inside the clip.
- Image tools sometimes add rows (1072→1080) or keep a Blender block shape; catch it in Part 2.
- Whole-frame % change does not prove the set is still; measure per object.
- Voice, dialogue, music and SFX go in at final assembly.

## اول تمام تصاویر حرکت قسمت، سپس ویدیو
برای هر قسمت، راهنمای ../shot-reconstruction/references/motion.md را پیش از کار بخوان و بخش متناظر با مرحله را اجرا کن. این قاعده در تعارض با استثنای پایلوت یا سفارش صرفاً ابتدا و انتها برای همان قسمت اولویت دارد. شیت‌های کاراکتر و دکور، وضعیت تمام وسایل، مسیر و زمان کنش‌ها، عکس‌های میانی گویای هر حرکت و مرز کلیپ‌ها را برای کل قسمت کامل کن. تا بازبینی مستقل، تأیید صریح مالک روی برگهٔ تصویری Word کل قسمت، قفل قبلی و موفقیت ../shot-reconstruction/scripts/motion_gate.py هیچ کلیپ تولیدی نساز. در مرحلهٔ ویدیو تمام لحظه‌های مصوب و پیوستگی بین کلیپ‌ها را کنترل کن. VACE اختیاری است.

## قانون پیش‌تولید
این اسکیل زیر [قانون پیش‌تولید](../cinatech-tool-state/references/preproduction-law.md) کار می‌کند: اتاق و دوربین‌ها در Blender، همهٔ تصویرهای قسمت قفل، و ساخت هر کلیپ فقط از راه `python -B ../cinatech-07-video/scripts/gated_run.py EPISODE -- <فرمان>`.
