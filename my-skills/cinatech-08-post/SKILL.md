---
name: cinatech-08-post
description: "سیناتک، مرحلهٔ ۸ از ۱۱: تدوین، رنگ و مستر. CinaTech hub, post-production with three entries - edit (cut to picture lock, edit.json contract), finish (lip sync, VFX, upscaling, colour, Persian titles, on path A FFmpeg or path B DaVinci Resolve via cinatech-tool-resolve) and master (final picture plus locked mix, sha256, Gate D). Open after cinatech-07-video; cinatech-09-sound runs beside finish; cinatech-10-qc follows master. Triggers - تدوین، قفل تصویر، پس‌تولید، اصلاح رنگ، بزرگ‌نمایی، زیرنویس، مستر، بازسازی تصویر ویدیوی موجود با Kling 4.0 فقط به درخواست مالک"
---

## مکمل‌های سیناتک | مرحلهٔ 08

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `hyperframes-core` (اصلی) زمان‌بندی پیش‌نمایش
- `hyperframes-media` (اصلی) هماهنگی رسانه و زیرنویس
- `edit-video` (اختیاری) تدوین گفتار
- `hyperframes-animation` (اختیاری) حرکت لایه‌ها
- `madamefx-reference-style-editor` (اختیاری) سبک تدوین از مرجع
- `openmontage` (اختیاری) مونتاژ پیشنهادی
- `chat-motion-overlay` (اختیاری) گفتگو روی تصویر
- `music-to-video` (اختیاری) برش روی ضرب


در [کارگردانی حرکت زنده](../shot-reconstruction/references/live-action.md) با FFmpeg Skill و trim_window.py پنجرهٔ تدوین را از تعداد واقعی فریم و حدود گفتار و عمل انتخاب کن. برش را در سرعت اصلی با دو همسایه کنترل کن.

## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# پس‌تولید: تدوین، پایان تصویر و مستر نامزد — cinatech-08-post

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep technical names, file names and statuses in English.

Purpose: cut the selected takes to a picture lock, finish the picture in a fixed conditional order on one of two paths, and build a candidate master with its hash. Everything here is tied to one `edit_rev`.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۸ از ۱۱: تدوین، رنگ و مستر** | قبلی: ۷ ساخت ویدیو | بعدی: ۹ افکت، موسیقی و میکس

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Sound mix (`cinatech-09-sound`), master approval (`cinatech-10-qc`), destination versions (`cinatech-11-export`).
- Making new takes or frames. A rejected shot goes back to `cinatech-07-video` or `cinatech-06-image`, for that shot only.
- Choosing the delivery spec. `master_spec` is locked in `cinatech-02-route` entry `feasibility`.
- Driving Resolve directly. Every Resolve action goes through `cinatech-tool-resolve`.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites per entry:

| Entry | Needs | If missing |
|---|---|---|
| `edit` | takes that are PASS and selected, with sha256 (`cinatech-07-video`); `master_spec` time group (`cinatech-02-route`) | BLOCKED. An edit may not reference a missing, rejected or unselected take. |
| `finish` | locked `edit.json`; `finish_profile` with candidates (`cinatech-02-route` entry `feasibility`); real file properties of the takes measured with `ffprobe` | BLOCKED. Do not guess a path, a codec or "all 8-bit". |
| `master` | finished picture without audio; locked mix with `edit_rev` (`cinatech-09-sound`) | BLOCKED. |

## Entries

| Entry | When | Ends with |
|---|---|---|
| `edit` | as selected takes arrive | `edit.json` locked, `picture_lock_vNN.mp4`, owner's picture lock, Gate D |
| `finish` | after picture lock, in parallel with `cinatech-09-sound` | `finish_vNN.mov` (picture only) |
| `master` | after sound lock and finished picture | `master_candidate_vNN.mov` + sha256, Gate D |

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| E1 | Cut and assemble on the original takes | `video-edit` | entry `edit` | `08_post/edit.json` draft |
| E2 | Check every join | `continuity-check` | each neighbour pair | result per pair |
| E3 | Before lock: test retime, cut handles and whether lip repair is possible (finish order step 0) | internal method | always before lock | notes in the edit report |
| E4 | Picture lock by the owner, Gate D | `filmguard` | all joins PASS | `locked: true`, `picture_lock_vNN.mp4` |
| 10-b | Finishing test | internal method + `references/upscale.md` | first time a finishing path is used | `finish_profile` approved by the owner |
| F1-F3 | Retime and face-changing effects; lip sync; VFX and compositing, all at original resolution | `ffmpeg` | entry `finish`, each only if the film needs it | corrected ranges, kept apart from raw takes |
| F-B | Build Resolve project, import media and timeline, verify | `cinatech-tool-resolve` | path B only | seven-field match confirmed |
| F4 | Frame-rate conform | internal method | measured take fps differs from `timebase` | `time_map` honoured |
| F5 | Upscaling | `references/upscale.md` (+ `cinatech-tool-resolve` if the tool is Super Scale) | `finish_profile.upscale` is not `none` | derived assets, four checks |
| F6-F7 | Colour, then titles and Persian subtitles | path A `ffmpeg`; path B `cinatech-tool-resolve` | always (titles if any) | `08_post/finish_vNN.mov` |
| M1 | Join picture and mix, Gate D, hash | `ffmpeg` | entry `master` | `master_candidate_vNN.mov` + sha256 |

### Edit contract (`08_post/edit.json`)

Top fields: `schema`, `edit_rev`, `base_rev`, `cut_authority`, `locked`, `timebase` {`fps_num`, `fps_den`, `drop_frame`}, `timeline_start_f`, `range_convention` (`half_open`), `items`. Each item: `edit_id`, `track`, `take_id`, `take_sha256`, `src_fps_num`, `src_fps_den`, `time_map`, `src_in_f`, `src_out_f`, `rec_in_f`, `rec_out_f`.

1. Ranges are half-open: `out` itself is not used. Timeline start and the fractional rate are written explicitly.
2. Every use names the take by id AND sha256. A file name is not identity.
3. `time_map` is `1:1`, `conform` (rate reinterpreted, no new frames) or `retime` (with a factor). It is mandatory when the take rate differs from `timebase`; the base is this file's `timebase`.
4. `cut_authority` is `edit_json` or `resolve`, only one at a time; a transfer is recorded explicitly. While it is `resolve`, the coordinator does not cut in `edit.json`.
5. Every new revision carries `base_rev`. A revision whose base is not the current revision is not recorded.
6. Two edits match only if, for every `edit_id`, seven things are equal: take, hash, track, source range, record range, source rate, `time_map`. Equal cut count and equal total length prove nothing: a use slipped by one frame keeps its length and shows different pictures.
7. A timeline exported from Resolve is only a candidate. Convert it, compare it semantically with the current edit using `state_check.py edit-diff`, show the differences to the owner, and record a new `edit_rev` only after the owner agrees. Until then the master is BLOCKED. Byte equality of two timeline files is not the test either.
8. After the picture enters Resolve for finishing, the cut is not changed there. A change of `edit.json` after import makes the Resolve timeline STALE.
9. No final upscaling in `edit`. Exception: if a mask or track for an effect fails at original resolution, a limited trial at higher resolution is allowed; it never replaces the take.

### بازسازی تصویر ویدیوی موجود با Kling 4.0 | اختیاری در F1

- فقط وقتی مالک صریحاً بازسازی تصویر یا ترمیم چهرهٔ یک نمای ویدیویی موجود را خواست، Kling 4.0 را گزینهٔ ترجیحی بازسازی در Higgsfield قرار بده. اگر روش دیگری تعیین کرد همان روش را دنبال کن. درخواست کلی «کیفیت را بررسی کن»، تدوین معمول، تولید اولیه، عکس ثابت یا افزایش وضوح به‌تنهایی این مسیر را فعال نمی‌کند. اگر درخواست مبهم است فقط محلی بررسی کن.
- پیش از هماهنگی نهایی لب، از نسخهٔ اصل و بازهٔ مشخص کپی بگیر. کادر کامل، نرخ و تعداد فریم، صدای مصوب و راکورد دو سر برش را ثبت کن. شیت مصوب و مراجع هم‌هویت موجود را بازبینی و دوباره استفاده کن. در آزمون B018 از فیلم، تصویر اصلاح‌شده و دو مرجع روبه‌رو و سه‌رخ استفاده شد. آن آزمون فقط برای مقایسهٔ چهره بود و دو سوی کادر تغییر کرد. برای نمای کامل از ورودی هم‌نسبت استفاده کن.
- درخواست بازسازی فقط اجازهٔ آماده‌سازی است. طبق [رویهٔ درخواست پولی](../cinatech-tool-state/references/paid-requests.md) برای ارسال داده مجوز جداگانه بگیر. پشتیبانی زندهٔ ویرایش ویدیو و مراجع را بررسی کن. پیش از اجرا مدل دقیق، مدت، وضوح، تعداد برداشت و قیمت زنده را اعلام کن و برای یک برداشت با سقف اعتبار تأیید مستقل بگیر. در صورت ابهام، نبود مسیر یا تغییر هزینه توقف کن. تکرار، تعویض مدل و هزینهٔ خودکار ممنوع است.
- در دستور ویرایش فقط بازیابی جزئیات طبیعی ناحیهٔ معیوب را بخواه. هویت، بازی، لب و پلک، نگاه، حرکت و محوی طبیعی، لباس، نور، محیط، هندسه، کادر و حرکت دوربین را ثابت نگه دار. صدای مصوب و زمان تدوین را حفظ کن.
- خروجی را جدا از اصل با هش هر دو و مشخصات بازه ثبت کن. با ffprobe نرخ، مدت، ابعاد و تعداد فریم واقعی را بسنج. اصل و نتیجه را هم‌زمان در قاب کامل و بزرگ‌نمایی چهره، با سرعت عادی و فریم‌به‌فریم بررسی کن. تغییر هویت یا قاب، لغزش چشم یا لب، لرزش بافت، پرش، کمبود یا اضافهٔ فریم در بازهٔ تحویل را گزارش کن و نسخهٔ معیوب را وارد مستر نکن. نقص زمانی را با کشش یا تکرار پنهان نکن. اگر فقط بافت بهتر است، ترکیب موضعی با چشم و دهان اصلی را جداگانه بسنج. پس از کنترل دوبارهٔ لب، راکورد و تأیید مالک نسخهٔ منتخب را به تدوین بده. اصل را حفظ کن.

### Conditional finish order

The order is fixed; each step runs only if the film needs it.

0. Before picture lock: test retime, cut handles and lip-repair feasibility. After lock, time must not change.
1. Time changes and any effect that changes a face. They must settle before lip sync.
2. Lip sync, only on used ranges. First choice when the model says the same words as the approved line: leave the picture alone and fit the approved voice to the model's lips (`../shot-reconstruction/scripts/voice_fit.py`, method in its `references/video-guide.md` step 15; accepted by the owner on B018 T08, 2026-12-24). Do it before sound lock and hand the fitted file to `cinatech-09-sound`. Only if the words differ or the mouth is wrong: local LatentSync (needs a large, front-facing, uncovered face; on T08 it damaged small bearded and turning mouths and the owner refused it) or `sync_so` in Higgsfield (cloud, paid, decisions 3 and 4). After any later change to a face, lip and identity are reviewed again.
3. VFX and background compositing. May run in parallel with 2 if it does not touch a face.
4. Frame-rate conform. A separate decision. Interpolation only if needed, with the invented frames checked.
5. Upscaling. A separate decision. Before final colour, so grain and sharpness are uniform. Only on used ranges plus handles. Tool as approved in `finish_profile`.
6. Colour: match shots first, then the final look. Colour management starts at ingest: the input space of each model is recorded from the measured file. Skin tone is preserved.
7. Titles and Persian subtitles, last, on the final picture: right-to-left, joined letters, display time and title-safe area are checked, with a human Persian read. Persian text rendering inside Resolve is UNVERIFIED until tested.

### Two finishing paths

Read `finish_profile.finishing_path` first and open only one path.

| | Path A: FFmpeg | Path B: DaVinci Resolve |
|---|---|---|
| Fits | short simple film, one model, no shot-by-shot colour | several models, shot matching, grain and look, owner's manual grading |
| Upscaling | Real-ESRGAN, plain resize or none | Real-ESRGAN, or Super Scale (Studio only), plain resize or none |
| Colour | one LUT or curve for the whole film | shot matching, LUT, manual grade by the owner |
| Who runs it | the agent, fully | agent prepares and repeats; owner grades and approves |
| Skill | `ffmpeg` | `cinatech-tool-resolve` |

Path B order (do not reorder):

1. Build a timeline file from the locked `edit.json` and record its `edit_rev`. Simple path: straight cuts only; speed changes, transitions and multiple tracks are either supported or refused with a reason.
2. If the upscaler is external (for example Real-ESRGAN), upscale the used ranges with handles now, following `references/upscale.md`.
3. Create the Resolve project with explicit settings. On timeline import set the option that would overwrite project settings explicitly, then read the effective settings back. Import media and timeline.
4. Verify: for every use compare take, hash, track, source range and record range, then source rate and `time_map` (the seven fields). Look at the frame on both sides of every join. Missing media or any difference means stop.
5. Only now, and only if the approved tool is Super Scale, set it. It is a media-pool property and affects every use of that take. Super Scale and an external upscaler are never both active on the same clip.
6. Agent work: base LUT, repeated settings, QC markers. Owner: final colour on the Color page (decision 2).
7. Queue the render: final picture without audio. Then entry `master`.

With the free Resolve there is no scripted connection: path B runs by file exchange and the owner's manual work, and Super Scale is not available.

### Step 10-b: finishing test (first time a path is used)

1. Use existing selected takes; buy nothing.
2. Test 1, upscaling quality: run it as written in `references/upscale.md`. "No upscaling" is a valid result.
3. Path B only, through `cinatech-tool-resolve`: test 2 (import; seven fields equal; must reject two equal-length cuts with different content, a same-name file with other content, missing media) and test 3 (round trip; must reject a one-frame slip and a file based on an old revision).
4. Test 4, a short complete output: first and last frame, skin tone, colour tags, no audio in the intermediate, mix match, right-to-left subtitles; it must survive one failed render, one repeat without a double render, one return to the previous version.
5. Each test includes its deliberately broken sample; a method that does not reject it has failed.
6. Show the results to the owner. Only the owner changes `finish_profile` items from `candidate` to `approved`. Until then everything in it is UNVERIFIED.

### Upscaled files are derived assets

- An upscaled file never replaces a take. It is a derived asset with its own sha256 and the sha256 of its parent take, plus tool, model, factor and range.
- If the parent take changes, the derived asset is STALE. If a `finish_profile` parameter changes, the derived assets that used it are STALE.
- Four checks for every upscaled range, in playback: (1) the face is the same as in the original take; (2) texture does not flicker between frames; (3) text and edges are intact; (4) frame count and fps are exactly identical. Without all four answers the range stays UNVERIFIED and does not enter the master.

### Master (entry `master`)

1. Confirm the finished picture and the locked mix carry the same `edit_rev`. If not: BLOCKED.
2. Check channel layout and sample rate against `master_spec`, the start point (first frame and first sample on the same sync point), and length (mix length equals picture length in frames).
3. Join them with `ffmpeg` without re-encoding the picture when the container allows; codec and container come from `master_spec`.
4. Verify the result with `ffprobe`; watch the whole file once: Gate D again.
5. Compute sha256 with `state_check.py hash`. The file is a candidate; approval belongs to `cinatech-10-qc` and is tied to this hash.

## Conditional skills

| Skill | Open only when |
|---|---|
| `short-drama-edit` | the film is in short-drama format |
| `cinatech-tool-resolve` in entry `edit` | the owner cuts by hand in Resolve (`cut_authority: resolve`) |
| `higgsfield-seedance-vfx` | writing a video-to-video repair prompt (cloud, paid) |
| `object-separation` | a local mask is needed (SAM 2) |
| `video-understand` | transcription for subtitles |
| `kinetic-typography` | animated titles (output is HTML and needs conversion) |
| `remotion-captions` | animated subtitles |

## Ask the owner

Picture lock; reopening a lock (with the reason); agreement to a Resolve candidate cut; the finishing path and upscale choice after the test; final colour; decisions 3 and 4 for any cloud lip, VFX or upscale request; permission to install any tool.

## Never ask

Anything in state: delivery size, fps, codec, colour space, loudness targets, selected takes, handle length.

## Outputs

`08_post/edit.json`, `08_post/picture_lock_vNN.mp4`, `08_post/finish_vNN.mov`, `08_post/master_candidate_vNN.mov` with `sha256`. Derived assets (corrected or upscaled ranges) live in their own subfolder of `08_post/`, never beside or over the takes. Names are unique, without Persian letters or spaces.

## What to record in state

Through the coordinator, using `state_check.py write`; never edit `state/` files from this hub.

- Each `edit_rev` with `base_rev`, `cut_authority` and lock; transfers of cut authority.
- `finish_profile`: path, upscale {tool, model, factor, scope, `handles_f`} with `candidate` or `approved`, measured inputs, requested and really available handles per cut, Resolve version and `IsStudio()` result or `UNKNOWN`, exchange format, limits, approver.
- Derived assets: path, sha256, parent take sha256, range, tool settings, the four check results.
- Finished picture and master candidate: path, sha256, `edit_rev`, frames, fps, size, codec, colour tags from `ffprobe`.

## Acceptance

FilmGuard Gate D, at picture lock and again at master: no jump, no repeated boundary frame, no join with a FAIL left; every use points to a PASS, selected take with the right hash; every upscaled range has its four checks; picture and mix share `edit_rev`, start and length. The reviewer is not the maker.

## Owner decisions

(1) technical result. (2) artistic choice: picture lock, colour, look. (3) and (4) for cloud lip sync, VFX or upscaling. Decision 5 does not apply. One never implies another.

## On FAIL / UNVERIFIED / BLOCKED

FAIL: return to `cinatech-06-image` or `cinatech-07-video` for that shot only. UNVERIFIED: not watched, or a tool not yet tested; it does not enter the master. BLOCKED: name the supplying hub. STALE: follow `~/.claude/skills/cinatech-tool-state/references/stale-table.md`; a changed selected take makes its uses, both boundaries, lip, VFX, colour, upscaled ranges and the master STALE.

## N/A cases

Any finish step the film does not need is N/A with a reason. Upscaling `none` is a valid profile. Path B is N/A when the profile says FFmpeg.

## Next hub

After `edit`: `cinatech-09-sound` and entry `finish`. After `master`: `cinatech-10-qc`.

## Cost and context

Mostly local and free. Cloud lip repair, VFX and upscaling need decisions 3 and 4 and the paid-request procedure (`~/.claude/skills/cinatech-tool-state/references/paid-requests.md`). Open one entry per session and one path only.

## برداشت‌های ساخته‌شده با راهنمای حرکت (به‌روز ۲۰۲۶-۱۲-۲۴)
- برداشتی که کُندتر از راهنماست در `take_qc.py` رد می‌شود و ساخت دوباره «بله»ی جدای مالک می‌خواهد؛ زمانش این‌جا کش نمی‌آید، مگر در نمای بی لب (L0) و با «بله»ی مالک.
- لب درستِ مدل دوباره نقاشی نمی‌شود؛ صدای تأییدشده با آن تنظیم می‌شود (قدم ۱۵ راهنما، `voice_fit.py`).
- اصلاح از ارزان به گران: وصلهٔ محلی (`../cinatech-tool-resolve/scripts/examples_B018/clean.py`)، ویرایش یک تکه با خود مدل، ساخت دوبارهٔ همان یک نما، ساخت دوبارهٔ کل. نمای جدا ساخته‌شده فقط وقتی وارد تدوین می‌شود که فریم‌های دو طرف هر اتصال برای چهره، لباس، آسمان، جهت نور و رنگ کنار هم دیده شده باشد.
- برداشت‌های مدل‌های مختلف کدگذاری یکسان ندارند؛ تنظیم ورودی رنگ برای هر منبع از برچسب خود فایل (`ffprobe`) گذاشته شود.
- حس دوربین روی دست فقط این‌جا و روی برداشتِ قبول‌شده امتحان می‌شود، پس از مرحلهٔ لب و پیش از دانه؛ در راهنمای Blender ساخته نمی‌شود.
- آنچه در Resolve اجرا شده و ایده‌های بیرونیِ آزموده‌نشدهٔ صدا و رنگ: [finish-lessons.md](../cinatech-tool-resolve/references/finish-lessons.md). روش کامل: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md)، قدم‌های ۱۳ تا ۱۵.
