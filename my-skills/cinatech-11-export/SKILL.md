---
name: cinatech-11-export
description: "سیناتک، مرحلهٔ ۱۱ از ۱۱: نسخه‌های خروجی. خروجی نهایی فیلم‌های سیناتک (CinaTech final export). Use at the end of every CinaTech film or episode: clean archive film, rotating-watermark YouTube/site film, Instagram film, ~60 s vertical teaser, two Persian publish texts (film + teaser), cover prompts for Codex, QA, a Persian report, then project close: series world_state.json set to CANON, archive with a one-scene restore test, real cost versus estimate. It is the last CinaTech hub; publishing is done by hand by the owner. Triggers: /cinatech-11-export، خروجی نهایی، واترمارک، تیزر، متن انتشار، کاور، قاعده خروجی; final export, watermark, teaser, publish text, cover."
---

# CinaTech export (خروجی نهایی سیناتک)

Studio rule: no film counts as delivered without this set. Speak Persian to the user, keep file names,
commands and technical terms in English. Also follow `filmguard` and `video-qa`.
Scripts are in `scripts/` (Python 3 + ffmpeg; Pillow, arabic_reshaper, python-bidi, faster-whisper).
Run them with `PYTHONIOENCODING=utf-8`. Nothing ever overwrites a file; versions go up instead.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۱۱ از ۱۱: نسخه‌های خروجی** | قبلی: ۱۰ کنترل کیفیت | بعدی: پایان پروژه

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Step 1 — the input form (always first; this is the default way)

The user types only `/cinatech-11-export`. Never ask them to type the fields themselves first.

1. Run `python scripts/form.py guess "<film file or folder>"` (no path: the project folder / current folder).
   It finds the newest film, the series (from `series_codes.json`), season/episode, Persian title, the save
   folder and the film specs. Fill every field you can; for the English title propose one.
2. Show the form **pre-filled, as a neat table — one field per row, never run together on one line**:

| # | مورد | مقدار پیش‌فرض | توضیح |
|---|---|---|---|
| ۰ | مسیر ذخیرهٔ خروجی‌ها | `G:\...\11_EXPORTS\S01E01` | همهٔ فایل‌ها همین‌جا ذخیره می‌شوند |
| ۱ | فایل فیلم نهایی | `...\<film>.mp4` | آخرین فیلم پوشه (۱۹۲۰×۱۰۸۰، مدت) |
| ۲ | نوع اثر | سریال | سریال / فیلم تک |
| ۳ | نام سریال | قصه‌های شب چله | |
| ۴ | کد لاتین سریال | QC | از دفتر کدها |
| ۵ | فصل | ۱ | |
| ۶ | قسمت | ۱ | |
| ۷ | نام قسمت (فارسی) | ... | |
| ۸ | نام قسمت (انگلیسی) | ... | پیشنهاد |
| ۹ | کودکانه است؟ | بله | بله / نه |
| ۱۰ | صدای تیزر | فیلم | فیلم (رایگان) / لوکال (رایگان) / ElevenLabs (پولی، با تأیید) / فایل خودم |
| ۱۱ | فایل صدای تیزر | — | فقط برای «فایل خودم» |
| ۱۲ | زیرنویس SRT فارسی | نه | بله / نه |
| ۱۳ | پنجرهٔ واترمارک | از ۷.۶ تا ۴۴۹.۹ ثانیه | خودکار: روی لوگوی آغاز و کارت پایانی واترمارک نمی‌آید |

   Mark guessed values with «(حدس)» and empty ones with «؟». Under the table write in Persian:
   «اگر همه درست است بنویسید «اوکی». اگر نه، فقط شمارهٔ ردیف و مقدار درست را بنویسید، مثلاً: ۸: The Giggling Pumpkin».
   After each correction show the whole table again, the same neat way, until the user says OK.
   If the user already wrote values in the same message, put them in the table and still show it.
3. A new series code: ask once for code (2–5 capital letters), Persian and English series names and world
   colour, then add it to `series_codes.json`.
4. Save the answers as `form.json` (keys in the `form.py` docstring) in the scratchpad, run
   `python scripts/form.py plan form.json` and show its Persian table (folder, version, every file name)
   plus any cost. Start only after the user says yes.

Naming: `CODE_S01_E01_<TYPE>_vNNN` (single film: `CODE_FILM_<TYPE>_vNNN`). Save folder = row ۰ of the form
(`out_dir`): always show it and let the user change it; the guess is `<series root>\11_EXPORTS\S01E01\`
(single film: `...\11_EXPORTS\FILM\`). It must be a full path. Version = next free number in that folder.

## Step 2 — the three films

**Size rule (user, 2026-12):** every film as small as it can be without visible loss. `scripts/quality.py` measures
it: it cuts 3 lossless samples (skipping the logo and end card), test-encodes them and scores them with VMAF
(ffmpeg's libvmaf; the phone model for Instagram and the teaser). Choices and scores go to `QA_vNNN/quality.json`
and `teaser_work/teaser_quality.json`; `check_exports.py` fails Instagram over 50 MB or a teaser over 20 MB.
Report the chosen CRF/bitrate, sizes and scores. If a film is so long that 48 MB cannot reach phone-VMAF 93
(`limited_by_size: true`), say so and ask before going lower than 720p.

`python scripts/export_film.py form.json` (long: run in the background). It writes
- `_FINAL_vNNN.mp4` clean archive: picture copied untouched when H.264 yuv420p, audio -14 LUFS / TP ≤ -1, AAC 320k 48 kHz;
- `_FINAL_vNNN_WM.mp4` YouTube + site: rotating watermark (BL→BR→TR→TL every 60 s, 1.2 s cross-fades),
  at the highest CRF (smallest file) whose samples keep VMAF ≥ 97 — no visible loss (EP01: CRF 20, ~40 % smaller than CRF 16).
  Watermark window (brand guide: never on the logo or the end card): `scripts/wm_window.py` finds it by itself —
  a CinaTech logo intro (compared with `assets/logo/cinatech-logo-sting.mp4`) → start 0.8 s after the logo, else 0.8 s;
  a still dark end card running to the end (freezedetect) → watermark fades out 1 s before it, else at the end.
  Shown as row ۱۳ of the form; `wm_start` / `wm_end` in form.json override it;
- `_INSTAGRAM_vNNN_WM.mp4`: same watermark, 1280×720, two-pass at the lowest bitrate whose samples keep
  phone-VMAF ≥ 93, never over 48 MB (hard limit 50 MB), AAC 96k. Short films fall under 20 MB by themselves;
  a 7–8 min film lands around 30 MB;
- `QA_vNNN/plan.json`: the locked plan; every later step reads it.
Only 16:9 at 1080p/2160p is accepted (the watermark rule covers nothing else). Old names such as
`SL_EP01_FINAL_v002.mp4` still work with `python scripts/watermark.py <FINAL>`.

## Step 3 — teaser voice

| choice | what to do |
|---|---|
| `film` (default) | nothing: the teaser uses the film's own dialogue |
| `local` | run `python scripts/voice_discover.py`. It reads `G:\AI_Tools\MODELS.md`, scans `G:\AI_Tools` and `E:\AI` (names only) and pip packages, keeps Persian-capable TTS and names the best. Tell the user which model and run it exactly as MODELS.md says; one GPU model at a time; never change anything in `G:\AI_Tools`. If `best` is null say so and offer `film`, ElevenLabs or a file. |
| `elevenlabs` | Never hard-code a model. At run time list the models from ElevenLabs itself (the ElevenLabs connector's model guide / list-models tool, or `GET /v1/models`), take the newest text-to-speech model whose languages include Persian (`fa`), and use the character's saved voice from the film (ask if unknown). Write the teaser lines (characters speak themselves, no narrator), add diacritics, spell «فَن‌دُق» and «پیره‌زن» exactly, show text + model + estimated credits, and generate only after a clear yes. One take per yes; no retries without approval. Check pronunciation with faster-whisper. |
| `file` | use the user's file as is. |
Write the model actually used into the report.

## Step 4 — the teaser (~60 s, vertical, fixed template)

Every teaser has the same three parts (template approved by the user):
1. **Opening card, 3 s** — names the story: CinaTech mark, «سیناتک تقدیم می‌کند», series name, story name
   (big, gold), «فصل n · قسمت n», English series · story names, the three addresses; CinaTech sound logo.
2. **Story part, ~51–52 s** — cuts from the film, with the studio watermark (mark + `cinatech.ir`, the same PNG
   as the films) fixed in the bottom-left corner (box ends at y=1600, above Instagram's caption area).
3. **End card, 5.5 s** — mark, series · title, «قصه، ادامه دارد...», `The story goes on.`, a search box
   that always shows the website `www.cinatech.ir` (user rule: wherever there is a search box, it is the
   site address, never a social handle), «لینک‌ها در بایو», the three addresses; CinaTech sound logo.

Steps:
1. Dialogue timeline: `python scripts/transcribe.py <FINAL> dialogue.json` (CPU, a few minutes).
2. Find silences (`ffmpeg ... -af silencedetect=n=-32dB:d=0.25`) and shot changes
   (`select='gt(scene,0.25)'`), look at frames, then write `cuts.json`:
   `{"cuts":[{"start":s,"end":e,"x":0.5,"mode":"crop"}, ...]}` — together 51–52 s.
   Rules: strongest moment first (right after the opening card); story set-up, the danger, a funny beat;
   never reveal the ending; every cut point inside a silence (never mid-word); split a cut at each shot
   change so each shot gets its own `x`; `x` keeps faces inside the 9:16 window (check a gridded frame);
   `"mode":"fit"` for wide two-character shots; no AI-broken frames.
3. `python scripts/teaser.py QA_vNNN/plan.json cuts.json [--vo voice.wav --vo-start 0.4] [--chip]`.
   (`--chip` adds a title chip over the first cut; `"chip_y"` in cuts.json moves it off faces.)
   It normalises to -14 LUFS and encodes two-pass at the lowest bitrate with phone-VMAF ≥ 93, never over 18 MB
   (hard limit 20 MB), AAC 128k. File: `_TEASER_vNNN_WM.mp4`.
4. Check frames (opening, each cut, end) and run `transcribe.py` on the teaser to confirm no clipped words.
   If something is wrong, fix `cuts.json`, move the old teaser to `QA_vNNN/rejected/` (never delete) and rebuild.

## Step 5 — texts and covers (write them yourself, in Persian)

**Word only (user rule, 2026-12):** the export folder holds Word files only — no `.md` beside the films.
Draft each text as Markdown in the scratchpad, then `python scripts/to_word.py <draft.md> <out_dir>\<name>.docx`
(names come from `plan.json`). Using `references/publish_templates.md` write:
- `_PUBLISH_FILM_vNNN.docx`: YouTube title/description/settings, Instagram caption, site text.
- `_PUBLISH_TEASER_vNNN.docx`: teaser caption for Instagram/Reels and YouTube Shorts.
- `_COVER_PROMPTS_vNNN.docx` from `references/cover_prompt_template.md`: one English prompt for the
  16:9 film cover and one for the 9:16 teaser cover, based on real frames (attach 2–3 frame grabs saved in
  `QA_vNNN/cover_refs/`), plus a short job for Codex telling it to save `_COVER_FILM_vNNN.jpg` and
  `_COVER_TEASER_vNNN.jpg` in the same folder. Covers are made by Codex or another tool, not by this skill.
- **Ready Codex job (user rule):** the user must never open a file to look for cover prompts. Run
  `python scripts/codex_job.py QA_vNNN/plan.json`; it prints one block with absolute paths that tells Codex to
  read the cover-prompt Word file itself, use the reference frames, make both covers and save them beside the films.
  Put that block, unchanged, at the top of `_COVER_PROMPTS_vNNN.docx`, in the export report and in the final reply.
Kids' content: Made for kids = Yes. Altered or synthetic content = Yes. Never mention how many works exist or «به‌زودی» in brand texts.

## Step 6 — QA and report

1. `python scripts/check_exports.py QA_vNNN/plan.json` → `QA_vNNN/qa.json`, corner frames next to the approved
   samples (`assets/samples`), teaser contact sheet. Look at every image yourself (watermark on faces? crops?).
2. Write `_EXPORT_REPORT_vNNN.docx` (Word only, via `to_word.py`) in Persian with: درخواست / کارهای انجام‌شده / نتیجه و کیفیت /
   مشکلات و راه‌حل‌ها / کارهای باقی‌مانده / گام بعدی پیشنهادی — measured LUFS, sizes, durations, the voice model,
   anything not verified. Also save the same report in the project's `گزارش‌ها` folder and add a line to `پرونده_پروژه.md`
   (the journal itself stays a text file because it is append-only).
3. Tell the user what to watch and approve. Nothing is uploaded anywhere by this skill.
4. Then run Step 7 (project close) before the final reply.
5. End the final reply with the Codex cover job from `codex_job.py` in one fenced block, introduced by one line:
   «این را کامل کپی کنید و به Codex بدهید؛ خودش فایل پرامپت را می‌خواند و کاورها را کنار فیلم‌ها ذخیره می‌کند».
6. Old versions: never delete them by yourself. When the user approves a new version and asks to clean up,
   list every old file and folder with its size, ask once, then send them to the Recycle Bin (not a hard delete).

## Step 7 — project close (last step of CinaTech)

This skill never publishes. The owner uploads the files by hand; nothing is sent anywhere without a clear yes per destination and file.
Write the results in `11_EXPORTS/CLOSE_vNNN/` (Word only for the documents; csv for the lists) and through `cinatech-tool-state` (`state_check.py write`), never by editing `state/` directly.

1. **Series continuity (series only, else N/A with reason).** Confirm the approved master hash equals the hash the exports were made from. Propose to the coordinator the end state of the episode: version of each asset, each character's costume, injury and carried object, changed locations, and set `state/world_state.json` from `WIP` to `CANON`. The next episode starts at `cinatech-00-studio` and reads this file; a later change to this episode makes the facts used by the next episode `STALE`.
2. **Archive and restore test (never N/A).** List master, exports, `08_post/edit.json`, `state/`, every `shot.json`, selected takes, locked assets, sound stems and mix, rights evidence, reports and prompts in `archive_manifest.csv` (relative path, size, `sha256`, location of each copy). Target: three copies on two kinds of media, one outside this machine; record only the copies that really exist. An off-machine cloud copy is an upload and needs the owner's yes (and a cost yes if paid). Restore test: copy one scene from an archive copy (not the working folder) into an empty folder, check every hash against the manifest and rebuild that scene's cut from `edit.json`; compare frame count with the master. Failed or skipped means the archive is `UNVERIFIED`. Never delete working files here.
3. **Real cost versus estimate (never N/A).** From `state/cost.csv` and `state/requests.csv`: real cost per hub, per model and per usable second against the `route:final` estimate, failed attempts and open `UNKNOWN` requests included; accepted versus generated takes per model; where rejections clustered; what to change next time, each lesson with its evidence. Save `retrospective_vNNN.docx` via `scripts/to_word.py`.
4. If the owner asks for help publishing: give file path, text, settings and disclosure flags to set by hand. If the owner wants the agent to upload through a connected tool, ask first (service, files, cost); never sign in or accept terms for the owner. If a festival is planned, check its current rules before any public showing and mark rules not read now as `UNVERIFIED`.

Acceptance of CinaTech: exports QA passed, restore test passed, retrospective written, and for a series `world_state.json` is `CANON`. Record each `N/A` with its reason.

## Files

`assets/watermark` (approved watermark PNGs 720/1080/2160 + source HTML), `assets/logo` (mark SVGs),
`assets/fonts` (Unbounded + OFL licence), `assets/samples` (approved corner samples),
`references/rule_watermark.md` (the studio rule), `references/brand_video_rules.md`,
`references/publish_templates.md`, `references/cover_prompt_template.md`, `series_codes.json`.
