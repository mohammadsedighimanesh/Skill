---
name: cinatech-06-image
description: "سیناتک، مرحلهٔ ۶ از ۱۱: قاب‌های همهٔ نماهای قسمت و قفل تصویری. CinaTech hub (image). Makes ALL consumable frames of the whole episode first - start, end, bridge for every shot, whatever video model animates it - plus locked-set clean plates and promotional stills, checks identity spec, colours (ΔE2000), objects, Blender match and the end/start pair of neighbouring shots, then gets one episode image lock from the owner before any video is made; through one images_manifest.csv that yields a Word order sheet for the owner and a Codex handoff folder; every frame passes FilmGuard Gate C with an independent reviewer. Open once per episode after cinatech-02-route (final) and the approved shot-state table of cinatech-05-previs (a pilot permit may still make up to 3 clips first); followed by cinatech-05-previs (match) or cinatech-07-video. Triggers - قاب شروع، قاب پایان، قاب پل، قفل تصویری، پیوستگی نما به نما، پرش، رنگ لباس، بستهٔ تصویر، سفارش تصویر، پلیت، تحویل Codex، پوستر."
---

## مکمل‌های سیناتک | مرحلهٔ 06

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `storyboard-prompt-builder` (اصلی) استوری‌بورد متصل به شیت
- `seedance-saga-director` (اختیاری) اتصال پنل‌ها


## پوشش الزامی تمام صحنه‌ها

هر قاب را از شیت‌های همان نقش‌ها و پنل مصوب همان لحظه بساز. اندازهٔ واقعی چهره، سمت بدن، دست و بار و زمان تماس را طبق [دفتر شخصیت و نما](../cinatech-03-assets/scene-coverage.md) بسنج. ورودی مدل تصویر هم باید برای هر مرجع فایل مجزا داشته باشد. اصل واضح را به برش کوچک از دفتر ترجیح بده.

هر قاب مصوب آغاز، میانی و پایان را با شناسهٔ نما و شمارهٔ فریم در یک فایل مستقل نگه دار. شیت‌های هویت را جدا ثبت کن. صفحهٔ مقایسه فقط برای بازبینی است و وارد بستهٔ تولید ویدیو نمی‌شود.

پیش از تولید تصاویر نهایی، تأیید معتبر مرحلهٔ ۵ را با دستور approval بررسی کن. هر شخصیت حاضر شیت معتبر و هر نما استوری‌بورد تصویری لازم دارد. برای نمای بدون شخصیت علت را ثبت کن. از شیت مصوب موجود دوباره استفاده کن. کسری یا تغییر مدرک، تولید نهایی را تا بازبینی متوقف می‌کند. [قواعد و نمونهٔ ثبت](../cinatech-03-assets/scene-coverage.md)

[۱۷ قاعدهٔ کارگردانی و راکورد سیناتک](../shot-reconstruction/references/directing-17.md) را بخوان. بندهای ۷، ۸، ۱۱، ۱۲ و ۱۴ تا ۱۶ را پیش از ساخت یا استفادهٔ دوباره از عکس کنترل کن.


## ادامهٔ پروژه و کنترل حرکت دوربین
از روی فهرست موردنیاز هر نما، نقش‌های آغاز، پایان، میانی، پل، محیط، لباس و شخصیت را با قفل معتبر و دستور مدل تطبیق بده. scripts/reuse_review.py ROOT EXPECTED.csv NEW.csv فایل‌های دارای ستون file و در صورت وجود sha256 و size را بدون تغییر اصل با Pillow بررسی می‌کند. نبود ردیف را جداگانه با برنامهٔ نما تطبیق بده. فهرست موجودی به‌تنهایی کامل بودن را اثبات نمی‌کند.
برای هر ردیف سالم، هویت، دست، پوشش و بار، خط نگاه، هندسه، وضوح، نور، جهت حرکت و دو سمت برش را ببین. در صورت تأیید همان فایل را استفاده کن. برای فایل گمشده ابتدا نسخهٔ معتبر جایگزین را در دارایی‌ها جستجو کن. هش متفاوت یا وضعیت نامعلوم نیازمند بازبینی است. فقط نقص تأییدشده یا فقدان واقعی را به تولید بفرست. در پروژهٔ تازه همهٔ تصاویر لازم با جزئیات طبیعی مطابق سبک مصوب پیش از ویدیو آماده و قفل شوند. تغییر قفل تابع درخواست تغییر است.

## قرارداد مشترک راهنمای حرکت و راکورد
برای هر سکانس فقط یک اشاره‌گر فعال، تطبیق دو قاب با هش و بررسی برش مجاور. از نتیجهٔ مراحل ۳ و ۵ استفاده کن. [دستور کار](../shot-reconstruction/references/madame-routing.md)


## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# تصویر — cinatech-06-image

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep skill names, file names, IDs and statuses in English.

This hub says "these are exactly the pixels that go to the video model". For the whole episode at once it orders, receives and reviews the frames every shot's mode needs, checks that each shot ends exactly where the next one starts, and records each accepted frame with path, hash, version and source. It ends with the episode image lock: after it, no costume, colour, finger, eye, body size, object or position changes silently. The full rule: `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md`. It also makes the clean plates of a locked set and, on request of `cinatech-11-export`, promotional stills.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۶ از ۱۱: قاب‌های همهٔ نماها و قفل تصویری** | قبلی: ۵ استوری‌برد و چیدمان Blender | بعدی: ۷ ساخت ویدیو

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Character, costume, location design and reference sheets: `cinatech-03-assets`.
- Changing the shot plan, the model or the mode: `cinatech-02-route`.
- Generating or reviewing video; extracting the last frame of a take: `cinatech-07-video`.
- Cameras, layout, storyboard: `cinatech-05-previs`.
- Upscaling approved frames. See the upscale rule below.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub:
  - `route` of the clip from `cinatech-02-route` entry `final`, or the temporary pilot permit (at most 3 clips). Missing: go to `cinatech-02-route`; do not choose a mode here.
  - Locked assets with version and hash. Missing or STALE: go to `cinatech-03-assets`.
  - The board frame and its prompt from `cinatech-05-previs` entry `board`. Missing: go to `cinatech-05-previs`.
  - Locked set only: cameras (`matrix_world`, `lens`) from previs `layout`. Missing: no plate may be made.
  - The owner-approved `05_previs/shot_states.csv` that passes `check_continuity.py states`. Missing: go to `cinatech-05-previs` entry `board`; no frame is ordered without it.
  - Every costume state used in the episode has a locked sheet, and `03_assets/palette.csv` exists. Missing: go to `cinatech-03-assets`.

## Rules of this hub

1. Only needed inputs. Make only the frames the chosen mode requires. In a reference-driven or continuation mode an end frame is not mandatory; do not order it "just in case".
2. Continuous chain. Inside one continuous move, the start frame of the next clip is also planned, made and locked here like every other frame (it equals the end frame of the previous clip). After video, `cinatech-07-video` compares the real last used frame of the selected take with this locked frame; the locked frame never drifts. The older practice of using the real last frame itself as the source (`last_frame_of:SC01-SH003-C01-T02`) is kept only for the pilot and for projects made before the episode image lock. Never an upscaled, retouched or regenerated copy. This holds until the next cut.
3. Upscale. Upscaling an image is allowed only before its approval, and the upscaled frame is reviewed again from zero as a new version. The frame sent to the video model is the approved file itself, byte for byte (same hash).
4. Review does not transfer. A PASS on an image says nothing about the video made from it. Gate C is run again on the clip in `cinatech-07-video`; never copy an image verdict into a take.
5. Board prompt is the base. Only technical changes are made to it, and each change is versioned.

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 1 | Order list for EVERY shot of the episode from the shot plan and `shot_states.csv`: which frames each shot's mode needs, with source; the end of shot N and the start of shot N+1 as a pair | internal method A + part 3 of `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md` | always | rows in `images_manifest.csv` for the whole episode |
| 2 | Prompt per frame, from the board prompt and that shot's row of `shot_states.csv` (who, where, which costume state, pose, holding what) | `cinematic-image-prompting` | frame source is `generated` | English prompt in the manifest, versioned |
| 3 | Image package: Word order sheet and handoff folder | internal method B | at least one row to generate | `image_order_vNN.docx`, `HANDOFF_IMG_YYYY-MM-DD_NN/` |
| 4 | Generation of the approved rows | the worker or tool named in the manifest | decisions 3 and 4 for these rows; FilmGuard Gate B before each clip's production | `out/output_vN.png` |
| 5 | Acceptance of every frame: identity spec item by item (fingers, eyes, nose, size, every costume part), colours with `~/.claude/skills/cinatech-06-image/scripts/check_continuity.py` `colors` against `palette.csv`, every object of the place, Blender match, neighbour pair end N / start N+1; fix stiff or broken images as new versions | `frame-continuity-review` + part 4 of `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md` | always; reviewer is not the maker | PASS / FAIL / UNVERIFIED with evidence, acceptance report per frame |
| 6 | Promotion of accepted files to the shot folder | internal method C | frame is PASS | `shots/SC01-SH003/C01/frames/start_v1.png` etc. |
| 7 | Episode board for the owner: all shots in edit order, start and end frames side by side, costume state and sheet thumbnails | part 5 of `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md` | every frame of the episode PASS | `06_image/episode_board_vNN.docx` |
| 8 | Episode image lock on the owner's yes: hash every frame, record `episode_image_lock` (version, date, frame count, manifest hash) | part 5 of `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md` | step 7 approved | lock recorded in state; from now on changes only by change request |

### Internal method A — order list

1. Read the clip's `route` (model, interface, mode) from its `shot.json`.
2. From the mode list the required inputs: start only; start and end; references only; continuation.
3. For each required frame set the source: `generated`, `storyboard_promoted`, or `last_frame_of:<take id>`.
4. `last_frame_of`: only for the pilot or an older project made before the episode image lock; otherwise the frame is planned and generated like any other (rule 2). No order row for generation; take the file `cinatech-07-video` extracted, verify take ID, frame number and hash, and go straight to step 5 (the review still runs).
5. `storyboard_promoted`: allowed if the board frame matches in dimensions, identity and geometry; it still needs Gate C in step 5, and then the same file becomes the consumable frame.
6. Write the remaining rows into `images_manifest.csv` with exact output dimensions of the video input.

### Internal method B — image package ("one list, two deliveries")

The same `images_manifest.csv` produces both deliveries; the coordinator owns the original. Columns: image id, ordering hub, purpose, Persian description, English prompt, references with hash, dimensions and aspect ratio, acceptance criteria, suggested tool, estimated cost, status, version, output hash.

1. Delivery for the owner: `<hub>/image_order_vNN.docx` — one section per image with the same columns and thumbnails of the references. The owner approves which rows are ordered.
2. Delivery for Codex (approved rows only):
   ```
   HANDOFF_IMG_YYYY-MM-DD_NN/
     AGENTS.md              rules for the worker (English)
     00_INDEX.md            table: folder, image id, purpose, status
     images_manifest.csv    the shared list (copy; coordinator owns the original)
     NN_<image-id>/
       prompt.txt           full English prompt
       ACCEPT.md            acceptance criteria (Persian)
       ref_01_<name>.png    reference images
       out/                 output_v1.png, output_v2.png ... never overwritten
     REPORT_codex.md        what was made, what is uncertain, self-check result
   ```
   In the owner's existing template three files carry Persian names (`۰۰ فهرست`, `پذیرش.md`, `گزارش_codex.md`); keep those names where the project already uses them.
3. `AGENTS.md` rules: nothing outside this folder is changed; output exactly at the requested dimensions; every version is a new file; self-check against `ACCEPT.md`; write the report file. General folder rules: `~/.claude/skills/blender-higgsfield-film/references/codex-handoff-folder.md`.
4. Locked set only, added to the package: "the plate's pixels are the final canvas; only the character, the hand-held object and the light change" (`~/.claude/skills/locked-set-studio/references/codex-AGENTS-template.md`), folders `PLATES/`, `BLENDER/`, `BIBLE/objects.md`, and the self-check of section C of `locked-set-keyframes` (zero-pixel shift of the room).
5. Return: the coordinator reviews each output independently, records the result in the original manifest and in `shot.json`, and writes the exact defect for the next version in that image's folder. The worker's self-check is input, not a verdict.

These folder files are working tools; the "Word only" rule covers what the owner reads (the order sheet and the result report).

### Internal method C — promotion to the shot folder

1. Copy the PASS file unchanged to `shots/SC01-SH003/C01/frames/` as `start_vN.png`, `end_vN.png` or `bridge_vN.png`. No resize, no re-encode, no upscale.
2. Compute the hash (`state_check.py hash`); it must equal the hash of the reviewed file.
3. Ask the coordinator to record path, hash, version, source and review evidence.

## Conditional skills

| Skill | Open only when |
|---|---|
| `locked-set-keyframes` | locked set: one clean plate per framing and keys painted on the plate |
| `higgsfield-image-shots` | a reference for shot size is needed |
| `higgsfield-gpt-image-2` | that model is the tool; for its prompt format |
| `higgsfield-generate` | generation is executed in Higgsfield |

## Ask the owner

- Which rows of the order sheet may be ordered (decisions 3 and 4).
- Artistic choice between acceptable versions of a frame.
- For a promotional still: text, destination and size, if the requesting hub did not give them.

## Never ask

Anything already in state: the clip's mode and model, output dimensions, asset versions, the board prompt, budget ceiling.

## Outputs

- `shots/SC01-SH003/C01/frames/start_v1.png`, `end_v1.png` (and bridge frames), with an acceptance report per frame
- `images_manifest.csv`, `<hub>/image_order_vNN.docx`, `HANDOFF_IMG_YYYY-MM-DD_NN/`
- Locked set: one clean plate per framing. Promotional stills, poster, thumbnail on request of `cinatech-11-export`.

## What to record in state

Through the coordinator, using `state_check.py write` — never by editing `state/` files directly from the hub:

- per frame: path, hash, version, source (`generated`, `storyboard_promoted`, `last_frame_of`), review evidence and reviewer;
- the asset versions and reference hashes the frame consumed;
- the paid request record of each generation (`intent_id`, estimate, result);
- manifest status per image.

## Acceptance

FilmGuard Gate B before the production of each clip; FilmGuard Gate C for every frame, by a reviewer independent of the maker:

- identity of each character against the locked asset version, item by item of the identity spec (finger count, eyes, nose, mouth, ears, hair, body size next to the others, every costume part); colours within tolerance of `palette.csv`; location with every object of its bible, count, size and place;
- the shot's row in `shot_states.csv`: mark, pose, costume state, what is held; end of shot N equals start of shot N+1 unless the table says `time_jump`;
- framing, camera and scale against the Blender layout render of that shot;
- exact output dimensions of the video input (pixel count, aspect ratio);
- no extra element, no extra person or limb, no stray text; correct screen direction;
- locked set: room pixels unchanged against the plate; same matrix and lens for all keys of one framing;
- `last_frame_of`: hash and frame number equal the record of the selected take;
- promotional stills: additionally a legibility check of the text.

## Owner decisions

- (1) Technical result: the independent reviewer, bound to the file hash.
- (2) Artistic choice: the owner, between versions that passed.
- (3) Permission to send to an external service: needed for every generation outside this machine — also when Codex generates on its own subscription at no credit cost.
- (4) Permission to spend: per request, after an estimate.
- (5) Permission to publish: not here (the owner publishes a poster by hand).

One decision never implies another. A PASS frame is not permission to generate its video.

## On FAIL / UNVERIFIED / BLOCKED

- FAIL: write the exact defect in that image's folder. The next version needs a new permission; it is a new file with a new number. No automatic paid retry. A failed frame keeps the whole episode from being locked.
- After the episode image lock a change is a change request only: list from `shot_states.csv` every shot that shows the changed thing, regenerate and re-review all of them, mark takes made from the old frames STALE, lock a new version. Never change one shot alone.
- UNVERIFIED: evidence is insufficient (no independent reviewer, dimensions not measured, upscaled copy not re-reviewed). The frame does not go to video.
- BLOCKED: previous clip has no selected take, asset not locked, permission missing. Name the hub that supplies it.
- An UNKNOWN paid request blocks resubmission until the owner decides (`~/.claude/skills/cinatech-tool-state/references/paid-requests.md`).
- A changed start or end frame after acceptance makes the takes of that clip and the real frame chain after it STALE (`~/.claude/skills/cinatech-tool-state/references/stale-table.md`). Review first; regenerate only if the review fails and the owner allows.

## N/A cases

- End frame: N/A in reference-driven or continuation modes. Clean plate: N/A outside a locked set.
- A clip whose start frame is `last_frame_of` needs no generation; steps 2-4 are N/A, step 5 still runs.

## Next hub

After the episode image lock: `cinatech-05-previs` entry `match` (only for a complex camera or body move on the older start-frame-first route; with the motion-guide method the guide of every shot already exists before the stills), otherwise `cinatech-07-video`, clip by clip. Cover and still requests come back here from `cinatech-11-export`.

## Cost and context

- Show an estimate before every paid request and follow `~/.claude/skills/cinatech-tool-state/references/paid-requests.md`. Codex on its own subscription costs no credits but still needs decision 3.
- Capabilities and prices are per interface; anything not tested on this project stays UNVERIFIED.
- Plan and review the whole episode, but read one shot's `shot.json` and its assets at a time. Owner reports are Word only, in `گزارش‌ها`.

## اول تمام تصاویر حرکت قسمت، سپس ویدیو
برای هر قسمت، راهنمای ../shot-reconstruction/references/motion.md را پیش از کار بخوان و بخش متناظر با مرحله را اجرا کن. این قاعده در تعارض با استثنای پایلوت یا سفارش صرفاً ابتدا و انتها برای همان قسمت اولویت دارد. شیت‌های کاراکتر و دکور، وضعیت تمام وسایل، مسیر و زمان کنش‌ها، عکس‌های میانی گویای هر حرکت و مرز کلیپ‌ها را برای کل قسمت کامل کن. تا بازبینی مستقل، تأیید صریح مالک روی برگهٔ تصویری Word کل قسمت، قفل قبلی و موفقیت ../shot-reconstruction/scripts/motion_gate.py هیچ کلیپ تولیدی نساز. در مرحلهٔ ویدیو تمام لحظه‌های مصوب و پیوستگی بین کلیپ‌ها را کنترل کن. VACE اختیاری است.

## قانون: تصویرها از روی Blender و زیر پالت
[قانون پیش‌تولید](../cinatech-tool-state/references/preproduction-law.md) گام ۶ را اجرا کن. هر تصویر از روی رندر Blender همان نما ساخته می‌شود و ستون `camera` در `motion_frames.csv` نام دوربین Blender همان نما است. جعبه‌های رنگ در `06_image/color_boxes.csv` ثبت می‌شوند. اگر حالت قسمت `full3d` است (`05_previs/blender_mode.json`)، تصویرهای هر نما از روی پنج عکس `05_previs/layout/ref3d/<نما>_ref3d_01..05.png` و به همان ترتیب ساخته می‌شوند تا نما به هم نریزد. پیش از تیک 06.02 اجرا کن:

    python -B scripts/image_gate.py EPISODE

اندازه و نسبت تصویر، دوربین، وجود جعبهٔ رنگ برای هر تصویر و هر شخصیت یا وسیلهٔ داخل قاب، و فاصلهٔ رنگ با `palette.csv` سنجیده می‌شود. چهره، انگشت‌ها و اندام را بازبینِ غیر از سازنده می‌بیند (تیک 06.03 با `--reviewer`). برگهٔ 06.04 باید فایل Word واقعی باشد.

## راکورد در پروژهٔ سیناتک
[مسیر مشترک Blender و Higgsfield](../blender-higgsfield-film/references/cinatech-review.md) را در مرحلهٔ مربوط بخوان. اولویت با نسخهٔ قفل‌شدهٔ پروژه و دروازهٔ جاری سیناتک است. اتود، سبک نمونه، مدل پیش‌فرض و هزینهٔ آموزشی جای تصمیم مصوب را نمی‌گیرند.


## عکس برای راهنمای حرکت
قدم ۱۰ [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md) را اجرا کن. همهٔ عکس‌های یک نما یک وقت روز و یک آسمان داشته باشند و عکس هر نما همان آدم‌هایی را نشان بدهد که راهنما در آن نما نشان می‌دهد. عکس از روی فریم همان راهنما ساخته شود و کسی را که باید در حرکت باشد ایستاده نشان ندهد؛ اگر نشان می‌دهد، آن بخش بریده شود. سفارش عکس پس از تأیید نقشهٔ حرکت به دست مالک است.

(به‌روز ۲۰۲۶-۱۲-۲۴) هر عکسی که صحنه یا آدم دارد از یک فریم شماره‌دارِ همان نسخه از راهنما ساخته می‌شود که فرستاده خواهد شد، و شمارهٔ فریم و هش راهنما در `package.json` می‌آید (`guide_frame`، `guide_sha256`). اگر راهنما بعد از آن عوض شد، این عکس‌ها کهنه‌اند و دروازه ردشان می‌کند. بازبین جای هر آدم را در عکس کنار عدد `motion.json` همان فریم می‌نویسد؛ بیش از ۰٫۰۸ پهنای قاب فاصله رد است (عدد پیشنهادی، همان `GAP` در `motion_map.py`). هر عکس فقط یک کار دارد (`owns`) و هیچ عکسی صاحب دوربین، قاب یا جای آدم‌ها نیست. برای جابه‌جاکردن آدم‌ها عکس از نو از فریم راهنما ساخته می‌شود، نه با ویرایش دوبارهٔ عکس قبلی (بیرونی، آزموده‌نشده).
