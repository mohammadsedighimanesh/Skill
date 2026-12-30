---
name: cinatech-11-export
description: "سیناتک، مرحلهٔ ۱۱ از ۱۱: تیتراژ، خروجی‌ها و پاک‌سازی قسمت. خروجی نهایی فیلم‌های سیناتک (CinaTech final export). Use when a CinaTech film or episode is final, or when the owner gives the folder of an older film: adds the opening title (series, season and episode) and end credits, checks the film, then makes the outputs the owner chooses (site/YouTube, Instagram or all) in the episode's own 11_export folder: full film without watermark (always), site/YouTube group (smallest watermarked film without visible loss, 1280×720 cover, horizontal site teaser under 10 MB, YouTube and site Word forms), Instagram group (720p watermarked film, parts under 3 minutes for a longer film, vertical cover, vertical teaser under 10 MB, Instagram Word form), full-quality watermarked film only on request; finally audits storage and deletes only proven obsolete versions while preserving original sources and approved finals. No backup anywhere else and nothing extra. Triggers: /cinatech-11-export، /cinatech-11-export اینستاگرام، /cinatech-11-export یوتیوب و سایت، خروجی اینستاگرام، خروجی یوتیوب و سایت، خروجی نهایی، تیتراژ، واترمارک، تیزر، کاور، پاک‌سازی نسخه‌ها; final export, titles, credits, watermark, teaser, cover, clean-up."
---

برای [کارگردانی حرکت زنده](../shot-reconstruction/references/live-action.md) هنگام بازخوانی خروجی، تعداد فریم، دو سر آخرین عبارت و رویدادهای مرزی را با پنجرهٔ تدوین پذیرفته‌شده تطبیق بده.

# CinaTech export (خروجی نهایی سیناتک)

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Owner's rule (2026-12-15, changed 2026-12-30): this hub makes **only** the outputs of the list below that the owner
chose for this film (see «Which outputs»), and nothing else. Speak Persian to the
owner; file names, commands and technical terms stay in English. Also follow `filmguard` and `video-qa`.
Scripts are in `scripts/` (Python 3 + ffmpeg with libvmaf; Pillow, arabic_reshaper, python-bidi,
faster-whisper). Run them with `PYTHONIOENCODING=utf-8`. No script overwrites a file.

## Font of all brand text (owner's rule 2026-12-21)

Every text on the opening card, the end card, the credits, the part cards («بخش k از N»), the teaser cards and the
covers is **IRANSans** (Persian and Latin, address line included), in films and in motion graphics alike.
`scripts/overlays.py` picks IRANSans first (IRANSansX, IRANSans, IRANSansWeb, with or without FaNum). IRANSans is a
paid font and is not in the repository: each computer installs its own copy. If it is missing the scripts print
`WARNING: IRANSans is not installed` and fall back to Vazirmatn; then `check_exports.py` fails, so nothing is
published with the wrong font.

## Stage line (always show first)

> **سیناتک، مرحلهٔ ۱۱ از ۱۱: تیتراژ، خروجی‌ها و پاک‌سازی** | قبلی: ۱۰ کنترل کیفیت | بعدی: پایان قسمت

Add ✓ after the previous stage only if state records its acceptance.

## What this hub delivers (the whole list)

All files go into the episode's own folder `<episode>\11_export\`. Nothing is saved or copied anywhere else
and no backup is made elsewhere.

| # | Output | File | Rule |
|---|---|---|---|
| 0 | opening title + end credits added to the film, then a quality check | (inside output 1) | series name, «فصل n · قسمت n», episode name; credits at the end («ساخت: سیناتک» by default); both cards carry `www.cinatech.ir · YouTube @CinatechTV · Instagram @cinatech.ir` |
| 1 | full film without watermark | `CODE_S01_E01_FINAL_vNNN.mp4` | best quality, -14 LUFS |
| 2 | full film with watermark | `..._FINAL_vNNN_WM.mp4` | full quality (CRF 16) |
| 3 | full film with watermark, small file, for site and YouTube | `..._WEB_vNNN_WM.mp4` | smallest file without visible loss (VMAF ≥ 97) |
| 4 | full film for Instagram with watermark, small file | `..._INSTAGRAM_vNNN_WM.mp4` | 720p, phone VMAF ≥ 93; film of 3 minutes or less: under 20 MB; longer: never over 48 MB |
| 4b | only for a film longer than 3 minutes: Instagram parts, each a finished Reel | `..._INSTAGRAM_P01of05_vNNN_WM.mp4` + `..._COVER_INSTAGRAM_P01of05_vNNN.jpg` per part | consecutive, nothing repeated or left out; each under 3 minutes (2:58 at most) with its own opening card («بخش k از N») and end card, 720p, under 20 MB, own cover |
| 5 | covers | `..._COVER_INSTAGRAM_vNNN.jpg` (1080×1920) · `..._COVER_YOUTUBE_SITE_vNNN.jpg` (1280×720, under 2 MB) | made from film frames, no paid generation |
| 6 | teasers | `..._TEASER_INSTAGRAM_vNNN_WM.mp4` (vertical 1080×1920) · `..._TEASER_SITE_vNNN_WM.mp4` (horizontal 1280×720) | same cuts and template, 40–65 s, each **under 10 MB** |
| 7 | info forms (Word) | `..._INFO_INSTAGRAM_vNNN.docx` · `..._INFO_YOUTUBE_vNNN.docx` · `..._INFO_SITE_vNNN.docx` | from `references/publish_templates.md` |
| 8 | clean-up | — | retain originals, dependencies and approved finals. Remove verified obsolete versions only |

## Which outputs (owner's choice, 2026-12-30)

Some films need no Instagram output, some only Instagram. The owner picks a group; every step below makes, checks
and protects only what was picked.

| What the owner types | Group | Outputs |
|---|---|---|
| `/cinatech-11-export یوتیوب و سایت` · `site` · `youtube` | `site` | 3 WEB film, 5 YouTube/site cover, 6 site teaser, 7 YouTube and site forms |
| `/cinatech-11-export اینستاگرام` · `instagram` | `instagram` | 4 Instagram film, 4b parts (film over 3 minutes), 5 Instagram cover, 6 Instagram teaser, 7 Instagram form |
| `/cinatech-11-export همه` · `all` · nothing typed and the owner says «همه» | `all` | both groups |
| add `final_wm` | — | 2 full-quality watermarked film (not in any group; only when asked) |
| `-<key>` after a group, e.g. `site -teaser_site` | — | drops one output (keys: `web instagram cover_web cover_instagram teaser teaser_site info_youtube info_site info_instagram`) |

0 (titles) and 1 (FINAL without watermark, the archive master) are always made, and 8 (clean-up) always runs.
When the owner typed nothing after the skill name, ask once in the form (row «خروجی‌ها»); never assume a group.
The choice goes into `form.json` as `"outputs"` (text or list) and into `plan.json` as the resolved list
`plan.outputs`; `export_film.py`, `teaser.py`, `covers.py`, `parts.py`, `check_exports.py` and `cleanup.py` follow it.
**Later another group:** to add Instagram to an episode that already has the site group (or the reverse), fill the
form with `"version": N` (the existing vNNN) and the new group. FINAL, titles and film check of that version are
reused, only the missing outputs are made, and the check covers the whole version. Without `version` a new vNNN starts.

Not made any more (owner's decision): SRT, cover prompts for Codex, publish texts beside the films, archive
copies, a cost retrospective, an export report inside `11_export` (the report goes to `گزارش‌ها` only).

## The episode folder (one folder per episode, everything inside it)

| Part | Folder |
|---|---|
| story, screenplay, shot list and decoupage | `01_development` |
| model and budget choices | `02_route` |
| characters, costumes, locations, props | `03_assets` |
| voice and dialogue | `04_voice` |
| storyboard and Blender previs | `05_previs` |
| images and video clips of each shot | `shots\SCxx-SHyyy\` |
| edit | `08_post` |
| music and sound effects | `09_sound` |
| quality check | `10_qc` |
| outputs | `11_export` |
| project state | `state` |
| reports and the journal | `گزارش‌ها` |

## Step 1 — the input form (always first)

The owner types only `/cinatech-11-export` (or gives a folder). Never ask them to type the fields first.

1. `python scripts/form.py guess "<film file or episode folder>"` fills what it can: newest film, series
   (from `series_codes.json`), season, episode, Persian title, save folder `<episode>\11_export`, film specs.
   Propose the English title.
2. Show the form pre-filled as a neat table, one field per row:

| # | مورد | مقدار پیش‌فرض | توضیح |
|---|---|---|---|
| ۰ | مسیر ذخیرهٔ خروجی‌ها | `...\EP01\11_export` | پوشهٔ خروجی خود همین قسمت |
| ۰ب | خروجی‌ها | (آنچه مالک بعد از نام اسکیل نوشت، وگرنه ؟) | یوتیوب و سایت / اینستاگرام / همه؛ «+ final_wm» برای فیلم کامل باکیفیت با واترمارک؛ «- نام» برای حذف یک مورد |
| ۰ج | کیفیت فیلم سایت و یوتیوب | سخت‌گیر | فقط با «یوتیوب و سایت»: سخت‌گیر = هیچ صحنه‌ای افت دیدنی ندارد / متعادل = حجم خیلی کمتر، صحنهٔ سخت ممکن است کمی افت کند |
| ۱ | فایل فیلم نهایی | `...\<film>.mp4` | آخرین فیلم تأییدشده (۱۹۲۰×۱۰۸۰، مدت) |
| ۲ | نوع اثر | سریال | سریال / فیلم تک |
| ۳ | نام سریال | قصه‌های شب چله | |
| ۴ | کد لاتین سریال | QC | از دفتر کدها |
| ۵ | فصل | ۱ | |
| ۶ | قسمت | ۱ | |
| ۷ | نام قسمت (فارسی) | ... | |
| ۸ | نام قسمت (انگلیسی) | ... | پیشنهاد |
| ۹ | کودکانه است؟ | بله | بله / نه |
| ۱۰ | تیتراژ آغاز و پایان | بساز | بساز / فیلم خودش دارد |
| ۱۱ | عوامل تیتراژ پایانی | ساخت: سیناتک | هر خط «نقش: نام» |
| ۱۲ | صدای تیزر | فیلم | فیلم (رایگان) / لوکال (رایگان) / ElevenLabs (پولی، با تأیید) / فایل خودم |
| ۱۳ | فایل صدای تیزر | — | فقط برای «فایل خودم» |

   Mark guesses with «(حدس)» and empty fields with «؟». Under the table: «اگر همه درست است بنویسید «اوکی». اگر نه، فقط شمارهٔ ردیف و مقدار درست را بنویسید، مثلاً: ۸: The Giggling Pumpkin». Show the whole table again after each correction.
3. A new series code: ask once for code (2–5 capital letters), Persian and English series names and world colour; add it to `series_codes.json`.
4. Save the answers as `form.json` in the scratchpad (`titles`: true/false, `credits`: list of lines,
   `outputs`: row ۰ب, `web_quality`: row ۰ج `strict` or `balanced`, `version`: only when adding a group to an existing version), run
   `python scripts/form.py plan form.json` and show its table (folder, version, every file that will be made and
   the row «ساخته نمی‌شود»). Start after a yes.

Naming: `CODE_S01_E01_<TYPE>_vNNN` (single film: `CODE_FILM_<TYPE>_vNNN`). Version = next free number in `11_export`.

## Step 2 — titles and quality check of the film

1. `python scripts/titles.py form.json` → `11_export\QA_vNNN\titles\titled.mp4`: opening title 5 s (CinaTech mark,
   «سیناتک تقدیم می‌کند», series name, «فصل n · قسمت n», episode name in gold, English names) + film + end credits 8 s
   (series · episode, the credit lines, «قصه، ادامه دارد...», www.cinatech.ir), with the CinaTech sound logo.
   Look at `open.png` and `end.png` before going on (spelling, half-spaces, nothing cut off).
   With row ۱۰ = «فیلم خودش دارد» nothing is added.
2. `python scripts/film_check.py 11_export\QA_vNNN\titles\titles.json` → `film_check.json` and `film_check_sheet.jpg`
   (size, length, sound, loudness, black or frozen picture, long silences, frames at the joins). Look at the sheet.
   FAIL stops the export: report the fault and where it comes from; fixing the film belongs to `cinatech-08-post`
   or `cinatech-09-sound`. Owner and coordinator watch the titled film once before the outputs.

## Step 3 — the films

`python scripts/export_film.py form.json` (long: run in the background). It refuses to start without a passed
`film_check.json`. It writes FINAL and only the chosen films (2 with `final_wm`, 3 with `site`, 4 with `instagram`)
and `QA_vNNN/plan.json`. WEB (site/YouTube) is the smallest file without visible loss: `quality.py` searches CRF
18–28 in 0.5 steps with x264 `preset veryslow` (H.264, plays in every browser) and keeps the highest CRF that passes
the rule of row ۰ج: `strict` (default) = the worst of three samples still has VMAF ≥ 97; `balanced` = average ≥ 97 and
no sample under 95. Measured on QC EP01 (2026-12-30): one hard scene holds `strict` at CRF 18.5 (≈ 591 MB of a
713 MB FINAL; the old search gave CRF 18 ≈ 661 MB); `balanced` reaches CRF 23 (≈ 325 MB). `quality.json` records the rule, CRF, scores, expected MB
and every CRF tried; report them to the owner. The watermark rotates corners every 60 s
(BL→BR→TR→TL, 1.2 s cross-fades) and never covers the title cards (window from `titles.json`).
Only 16:9 at 1080p or 2160p is accepted. Report the chosen CRF and bitrate, sizes and scores
(`QA_vNNN/quality.json`). If the Instagram film cannot reach phone-VMAF 93 under 48 MB (`limited_by_size`), say so
and ask before going below 720p.

## Step 3b — Instagram parts (only with `instagram`, and only when the film is longer than 3 minutes)

Owner's rule (2026-12-19, changed 2026-12-21): a Reel must stay under 3 minutes, so a longer film is also delivered
as parts, each one a whole Reel under 3 minutes. Use as few parts as possible: a 4-minute film becomes 2 parts
(2 + 2 minutes, or 1:30 + 2:30 when the story breaks better there), a 6-minute film 3 parts.

1. `python scripts/parts.py QA_vNNN/plan.json plan` writes `QA_vNNN/parts.json` and prints the table. The film's own
   opening title and end credits are left out; the story is divided into the fewest equal parts that each stay under 3 minutes, 2:58 at most (cards included);
   a cut may move up to 12 s from the even point to land on a better place, so parts need not be equal
   and every cut is moved into a silence, on a shot change when there is one. For a film of 3 minutes or less it
   says no parts are needed; stop here.
2. Look at a frame on both sides of every cut and listen to it. A cut marked `CHECK THIS CUT` fell inside sound:
   move it by hand in `parts.json` (the end of one part and the start of the next must be the same number; never
   cut inside a word or a movement; prefer the end of a scene). Set `cover_t` / `cover_x` of each part to a clear
   face from that part, never from the ending.
3. `python scripts/parts.py QA_vNNN/plan.json build` (long: run in the background). Each part: opening card 3 s
   (mark, «سیناتک تقدیم می‌کند», series, story name, «فصل n · قسمت n · بخش k از N», addresses), the story part with
   the films' watermark, end card 5.5 s (search box with the website, addresses), CinaTech sound logo on both cards,
   1280×720, -14 LUFS, the lowest bitrate with phone-VMAF ≥ 93 and never over 19.5 MB. One 1080×1920 cover per part
   with «بخش k از N». Report `QA_vNNN/parts_quality.json`; if a part is `limited_by_size`, say so.
4. Watch the start and the end of every part and look at every cover.

## Step 4 — teaser voice

| choice | what to do |
|---|---|
| `film` (default) | nothing: the teaser uses the film's own dialogue |
| `local` | run `python scripts/voice_discover.py`. It reads `G:\AI_Tools\MODELS.md`, scans `G:\AI_Tools` and `E:\AI` (names only) and pip packages, keeps Persian-capable TTS and names the best. Tell the user which model and run it exactly as MODELS.md says; one GPU model at a time; never change anything in `G:\AI_Tools`. If `best` is null say so and offer `film`, ElevenLabs or a file. |
| `elevenlabs` | Never hard-code a model. At run time list the models from ElevenLabs itself (the ElevenLabs connector's model guide / list-models tool, or `GET /v1/models`), take the newest text-to-speech model whose languages include Persian (`fa`), and use the character's saved voice from the film (ask if unknown). Write the teaser lines (characters speak themselves, no narrator), add diacritics, spell «فَن‌دُق» and «پیره‌زن» exactly, show text + model + estimated credits, and generate only after a clear yes. One take per yes; no retries without approval. Check pronunciation with faster-whisper. |
| `file` | use the user's file as is. |
Write the model actually used into the report.

## Step 5 — the two teasers (Instagram vertical, site horizontal, each under 10 MB)

Every teaser has the same three parts (template approved by the user):
1. **Opening card, 3 s** — names the story: CinaTech mark, «سیناتک تقدیم می‌کند», series name, story name
   (big, gold), «فصل n · قسمت n», English series · story names, the three addresses; CinaTech sound logo.
2. **Story part, ~32–52 s** — cuts from the film, with the studio watermark (mark + `cinatech.ir`, the same PNG
   as the films) fixed in the bottom-left corner (box ends at y=1600, above Instagram's caption area).
3. **End card, 5.5 s** — mark, series · title, «قصه، ادامه دارد...», `The story goes on.`, a search box
   that always shows the website `www.cinatech.ir` (user rule: wherever there is a search box, it is the
   site address, never a social handle), «لینک‌ها در بایو», the three addresses; CinaTech sound logo.

Steps:
1. Dialogue timeline: `python scripts/transcribe.py <FINAL> dialogue.json` (CPU, a few minutes).
2. Find silences (`ffmpeg ... -af silencedetect=n=-32dB:d=0.25`) and shot changes
   (`select='gt(scene,0.25)'`), look at frames, then write `cuts.json`:
   `{"cuts":[{"start":s,"end":e,"x":0.5,"mode":"crop"}, ...]}` — together 32–56 s (times are seconds of the FINAL film, titles included).
   Rules: strongest moment first (right after the opening card); story set-up, the danger, a funny beat;
   never reveal the ending; every cut point inside a silence (never mid-word); split a cut at each shot
   change so each shot gets its own `x`; `x` keeps faces inside the 9:16 window (check a gridded frame);
   `"mode":"fit"` for wide two-character shots; no AI-broken frames.
3. `python scripts/teaser.py QA_vNNN/plan.json cuts.json [--vo voice.wav --vo-start 0.4] [--chip]`.
   (`--chip` adds a title chip over the first cut; `"chip_y"` in cuts.json moves it off faces.)
   It normalises to -14 LUFS and encodes two-pass at the lowest bitrate with phone-VMAF ≥ 93, never over 9.5 MB
   (owner's limit: under 10 MB), AAC 128k. File: `_TEASER_INSTAGRAM_vNNN_WM.mp4`.
   If the size limit forces the quality down (`limited_by_size`), shorten the cuts (down to ~40 s) rather than going over 10 MB.
4. Check frames (opening, each cut, end) and run `transcribe.py` on the teaser to confirm no clipped words.
   If something is wrong, fix `cuts.json` and rebuild under a new name; the rejected teaser is deleted in the clean-up step.

Make only the teasers of the chosen groups: the Instagram teaser with `instagram`, the site teaser with `site`
(`teaser.py` refuses a teaser that is not in the plan). With `site` alone, write `cuts.json` the same way and run
only the `--site` command below.

**Site teaser (owner's rule 2026-12-16):** after the Instagram teaser is approved (or directly, without `instagram`), run the same command with
`--site` and the same `cuts.json` (and the same voice file, if any):
`python scripts/teaser.py QA_vNNN/plan.json cuts.json --site [--vo ...]` → `_TEASER_SITE_vNNN_WM.mp4`.
Same three parts in 16:9: opening card, the cuts as whole frames (`x` and `mode` are ignored), the films'
watermark in the bottom-left corner, end card with the search box (no «لینک‌ها در بایو»). Encoded at 1280×720,
under 10 MB. Look at its contact sheet too.

## Step 6 — covers

Look at frames of `FINAL` (a clear face, the main character, no motion blur, no AI fault, nothing from the ending),
then `python scripts/covers.py QA_vNNN/plan.json --ig-t <s> --ig-x <0..1> --web-t <s>` (give `--ig-t/--ig-x` only
with `instagram` and `--web-t` only with `site`; only the covers in the plan are made):
- `_COVER_INSTAGRAM_vNNN.jpg` 1080×1920 (Reels cover); the title block stays inside the middle 4:5 so the grid crop shows it.
- `_COVER_YOUTUBE_SITE_vNNN.jpg` 1280×720, under 2 MB (YouTube's limit); the same file is used on the site.
Text on both: series name, «فصل n · قسمت n», episode name (gold), CinaTech mark. Look at both; if a face is
covered, pick another second and make them again under the next version name.

## Step 7 — the Word info forms (only those of the chosen groups)

Draft each as Markdown in the scratchpad from `references/publish_templates.md`, then
`python scripts/to_word.py <draft.md> <11_export>\<name>.docx` (names from `plan.json`):
- `_INFO_INSTAGRAM_vNNN.docx`: full film (file, caption, hashtags, AI label, cover), teaser (file, caption, cover) and, when the film was cut into parts, one block per part in posting order (file, cover, its own caption that names «بخش k از N» and never reveals what comes later, hashtags).
- `_INFO_YOUTUBE_vNNN.docx`: title, description, tags, playlist, settings (Made for kids, Altered or synthetic content = Yes), file and cover.
- `_INFO_SITE_vNNN.docx`: page title, summary, full text, length, age group, AI sentence, film, site teaser and cover files.
Kids' content: Made for kids = Yes. Never write «به‌زودی» or how many works exist.

## Step 8 — final check

`python scripts/check_exports.py QA_vNNN/plan.json` → `QA_vNNN/qa.json` (only the outputs in `plan.outputs`; the watermark corners are
checked on FINAL_WM, or on WEB or the Instagram film when there is no FINAL_WM): every output present, sizes and limits
(both teasers under 10 MB, Instagram ≤ 50 MB, WEB smaller than FINAL_WM, cover sizes; for a film longer than 3 minutes every part present, consecutive, each under 3 minutes, under 20 MB, with its cover), loudness, lengths equal,
watermark corners against `assets/samples`, a contact sheet of each teaser, and no extra file of this version in `11_export`.
Look at every image yourself. Tell the owner what to watch and approve. This hub never uploads anything; the owner
publishes by hand.

## Step 9 — مدیریت حافظه و نگهداری اصل و نسخهٔ نهایی
Required for every episode and older episode. Run an inventory even if deletion is deferred.
1. Read state through cinatech-tool-state. Across writing, assets, voices, boards, Blender, images, shots, video, post, sound, QC and exports identify each original and the last approved result by locks, hashes and owner decisions, never by filename order alone. Keep original editable sources, HQ masters, active finals (Instagram parts and their covers included), shot inputs, continuity, permits, reports, costs, state and all dependencies. No external backup.
2. Inspect the actual editor media pool including disabled media and linked projects, edit.json, shot.json, Blender external files, scripts and manifests. Protect unresolved items and unique sources. In scratch keep.json write keep (relative paths/globs), dependencies (exact relative paths, including active masters), dependencies_reviewed (true after audit), remove (object mapping each proven obsolete relative path to an object with replacement path and reason). Use forward slashes. Unknown files stay. Never remove the last usable version.
3. Run python scripts/cleanup.py plan <episode> keep.json <list.csv>. Review totals, replacements and exceptions. After output QA and explicit owner authorization for this scope run python scripts/cleanup.py apply <episode> <list.csv>. If authorization is absent, request it first. Do not delete unapproved delivery candidates or supersede an approved export before acceptance. Changed files require a fresh plan.
4. Verify hashes, state validation, playback and relinking. Record paths, hashes, reasons, storage recovered and exceptions in project history and Word report. Set world_state CANON only after delivery approval.

## An older film folder

When the owner gives the folder of a film made before this rule: list what is there, map each file to the
episode folders above, and with the owner's yes run `python scripts/cleanup.py move <episode folder> moves.json`
(moves only inside the episode folder, never overwrites). Then run Steps 1–9 for the outputs that are missing
or do not meet the rules above (keep valid ones), and finish with the clean-up. When there is no `state/`, decide
what is approved from the final film (the takes and images it uses), the latest version of each document, and the
owner's answers; list what you are unsure about and ask before deleting it.

## Report

Write the Persian report (درخواست / کارهای انجام‌شده / نتیجه و کیفیت / مشکلات و راه‌حل‌ها / کارهای باقی‌مانده /
گام بعدی پیشنهادی) with the measured numbers (LUFS, sizes, lengths, CRF and bitrates, teaser voice model, files
deleted and MB freed) as Word via `scripts/to_word.py` in the episode's `گزارش‌ها` folder only, and add one line to
`گزارش‌ها/پرونده_پروژه.md`.

## Files

`assets/watermark` (approved watermark PNGs 720/1080/2160 + source HTML), `assets/logo` (mark SVGs, sound logo),
`assets/fonts` (Unbounded + OFL licence), `assets/samples` (approved corner samples),
`references/rule_watermark.md`, `references/brand_video_rules.md`, `references/publish_templates.md`,
`series_codes.json`. Scripts: `form.py`, `titles.py`, `film_check.py`, `export_film.py` (+ `watermark.py`,
`wm_window.py`, `quality.py`), `transcribe.py`, `voice_discover.py`, `teaser.py` (+ `overlays.py`), `covers.py`,
`parts.py`, `to_word.py`, `check_exports.py`, `cleanup.py`.
