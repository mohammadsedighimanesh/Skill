# قالب پرامپت کاور — `CODE_S01_E01_COVER_PROMPTS_vNNN.docx`

کاورها را Codex (یا ابزار تصویر دیگر) می‌سازد. این فایل فقط پرامپت و دستور کار است. پرامپت‌ها انگلیسی‌اند.

## دستور آماده برای Codex (اول فایل)
خروجی `python scripts/codex_job.py QA_vNNN/plan.json` را بدون تغییر این‌جا در یک بلوک کد بگذارید. همان بلوک در گزارش
خروجی و پیام آخر هم می‌آید. کاربر فقط آن را کپی می‌کند و به Codex می‌دهد؛ مسیرها همه کامل‌اند.

## مرجع‌ها
- ۲ تا ۳ قاب واقعی از فیلم در `QA_vNNN/cover_refs/` (چهرهٔ شخصیت اصلی، صحنهٔ شاخص). Codex باید چهره، لباس و سبک را دقیقاً از همین‌ها بگیرد.
- نشان سیناتک: `cinatech-mark-white.svg` (در صورت نیاز روی کاور، کوچک، گوشهٔ پایین).

## ۱. کاور فیلم (یوتیوب، 16:9، 1280×720 یا 1920×1080، JPG زیر ۲MB)
```
YouTube thumbnail, 16:9. [Main character(s) exactly as in the reference frames: face, hair,
clothes, art style]. [The single most intriguing moment of the story, no ending spoiler].
Big clear faces, strong expression, one focal point, warm cinematic light, high contrast,
[world colour] accent. Leave clean space on the [left/right] third for a Persian title.
Title text (render exactly, Persian, bold, readable at small size): «[نام قسمت]».
Small subtitle: «[نام سریال]». No other text, no watermark, no frame, no extra characters,
keep anatomy and hands correct.
```

## ۲. کاور تیزر (ریلز/شورتز، 9:16، 1080×1920)
```
Vertical 9:16 cover for Instagram Reels. Same characters and style as the reference frames.
Faces between y=300 and y=1100 px; keep the top 220 px and bottom 320 px free of important
content (Instagram interface). Title «[نام قسمت]» in bold Persian near y≈1060, short and legible.
Small «@CinatechTV» tag at top centre is added later — do not draw it. No other text.
```

## ۳. دستور کار Codex
```
Read this file. Using the reference frames in QA_vNNN/cover_refs, generate:
1) CODE_S01_E01_COVER_FILM_vNNN.jpg  (16:9, 1280x720, < 2 MB)
2) CODE_S01_E01_COVER_TEASER_vNNN.jpg (9:16, 1080x1920)
Save both in this same folder. Check the Persian title is spelled exactly (with ZWNJ) and the
faces match the references. Never overwrite: if a file exists use the next version letter (_b, _c).
Report in Persian which prompt and tool you used.
```
