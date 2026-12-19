---
name: locked-set-keyframes
description: Part 2 of locked-set-studio, written for Codex or any image tool. Make one empty room plate per camera framing, then every keyframe as plate pixels + characters only, at the exact video size, and self-check each image frame by frame (room shift 0 px, overlays, 100% crops, object strips, Blender camera) before delivery. Deliver only PASS images.
---

# Locked Set — Keyframes

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Shared tools: `../../scripts/` (inside locked-set-studio). Inputs from Part 1: shot list, `BIBLE/objects.md`, `BLENDER/*_layout.png`.

## 0. Episode image lock (always, before any plate or keyframe)
Make the plates and the keyframes of EVERY shot of the episode first, before any clip is made in Vivix or any other model, following `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md`:
- Each keyframe shows exactly its row of `05_previs/shot_states.csv` (who, mark, pose, costume state, what is held). Run `python ~/.claude/skills/cinatech-06-image/scripts/check_continuity.py` `states 05_previs/shot_states.csv` first; any JUMP or TELEPORT is fixed in the table (or by a planned bridge shot where the character walks) before painting.
- The end keyframe of shot N and the start keyframe of shot N+1 are painted as a pair and compared side by side.
- Identity spec of every character on every keyframe: finger count, eyes, nose, mouth, ears, body size next to the others, every costume part; colours with `python ~/.claude/skills/cinatech-06-image/scripts/check_continuity.py` `colors` against `03_assets/palette.csv` (ΔE2000 ≤ tolerance). Every object of `BIBLE/objects.md` in place, same count and size.
- The owner approves the whole episode board; then every keyframe is hashed and locked. After the lock a change is a change request for every shot that shows it, never one shot alone.

## A. Room plate (once per framing)
- Paint one finished EMPTY room `PLATES/<framing>_ROOM.png`, exactly the video frame size (e.g. 1920×1072 — ask/measure; never 1080 if the video is 1072).
- Align to the Blender layout: window, bed, shelf, door edges on the outline.
- Gate: `overlay.py BLENDER_outline PLATE`; object counts and shapes = bible.
- If a clip already exists, the plate for the next keyframes is the REAL last frame of the last accepted clip.

## B. Keyframes (every image of that framing)
- Canvas = plate pixels. Change only: characters, what they hold, light/beam, bedding under a character.
- Character place and scale from the Blender proxy render; identity and pose from the character references.
- Output exactly plate size; no padding, no resize, no crop.
- No new object, none removed, counts as the bible.

## C. Self-check before delivery (each image)
1. `python roomfit.py PLATE IMG` → scale 1.000, dx 0, dy 0.
2. `python overlay.py PLATE IMG out.jpg` → whole room grey.
3. 100 % crops: window, shelf + feet, basket, slippers, door, every character edge (no seams, no jog in window frame).
4. Object strip: same object cropped from ALL keyframes side by side → identical shape.
5. `python overlay.py PREV_KEYFRAME IMG` → character jumps need a bridge keyframe, else FAIL.
6. If Blender is available: camera matrix and lens unchanged.
Write `QA/REPORT.md`: per image PASS/FAIL/UNVERIFIED with numbers and repaired areas. Fix FAILs locally (only the faulty region) before delivery. Deliver only PASS.

## Handoff template
Use `../../references/codex-AGENTS-template.md` as the AGENTS.md of every image package.

## اول تمام تصاویر حرکت قسمت، سپس ویدیو
برای هر قسمت، راهنمای ../shot-reconstruction/references/motion.md را پیش از کار بخوان و بخش متناظر با مرحله را اجرا کن. این قاعده در تعارض با استثنای پایلوت یا سفارش صرفاً ابتدا و انتها برای همان قسمت اولویت دارد. شیت‌های کاراکتر و دکور، وضعیت تمام وسایل، مسیر و زمان کنش‌ها، عکس‌های میانی گویای هر حرکت و مرز کلیپ‌ها را برای کل قسمت کامل کن. تا بازبینی مستقل، تأیید صریح مالک روی برگهٔ تصویری Word کل قسمت، قفل قبلی و موفقیت ../shot-reconstruction/scripts/motion_gate.py هیچ کلیپ تولیدی نساز. در مرحلهٔ ویدیو تمام لحظه‌های مصوب و پیوستگی بین کلیپ‌ها را کنترل کن. VACE اختیاری است.

## قانون پیش‌تولید
این اسکیل زیر [قانون پیش‌تولید](../cinatech-tool-state/references/preproduction-law.md) کار می‌کند: اتاق و دوربین‌ها در Blender، همهٔ تصویرهای قسمت قفل، و ساخت هر کلیپ فقط از راه `python -B ../cinatech-07-video/scripts/gated_run.py EPISODE -- <فرمان>`.
