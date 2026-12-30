---
name: cinatech-03-assets
description: "سیناتک، مرحلهٔ ۳ از ۱۱: شخصیت، لباس و مکان. CinaTech hub (assets). Builds and locks the platform-independent visual references of a film - look, characters, costumes, locations, props - as versioned, hashed assets with a bible, a look book and an image order package. Open after script lock and cinatech-02-route (feasibility); runs in parallel with cinatech-04-voice and previs layout; followed by cinatech-05-previs (board). Triggers - دارایی، شیت شخصیت، کتاب نگاه، لوک‌بوک، مودبورد، طراحی شخصیت، مرجع مکان، شیت لباس، قفل دارایی."
---

## مکمل‌های سیناتک | مرحلهٔ 03

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `style-cinematography-director` (اصلی) زبان بصری فیلم
- `unrender` (اختیاری) تطبیق چندزاویهٔ Blender


## پوشش الزامی تمام صحنه‌ها

پیش از طراحی استوری‌بورد، [دفتر شخصیت و نما](scene-coverage.md) را بررسی کن. چرخش بدن، حالات صورت، دست در تماس با شیء، نسخه‌های لباس و مقیاس گروه را از منابع مصوب همان سبک استخراج کن. اگر شیت به بازبینی نیاز دارد، ابتدا همان کسری را مشخص کن.

برای هر شخصیت، شیت مستقل با شناسهٔ ثابت نگه دار. اگر نما به زاویه‌های تکی نیاز دارد، فایل‌های همان شخص را با زاویه و نسخهٔ مشخص جدا ثبت کن. کلاژ گروهی فقط برای بازبینی است.

فهرست حضور و شیت‌ها را در 03_assets/scene_sheets.json ثبت و با دستور sheets بررسی کن. هر شخصیت حاضر شیت معتبر و هر نما استوری‌بورد تصویری لازم دارد. برای نمای بدون شخصیت علت را ثبت کن. از شیت مصوب موجود دوباره استفاده کن. کسری یا تغییر مدرک، تولید نهایی را تا بازبینی متوقف می‌کند. [قواعد و نمونهٔ ثبت](scene-coverage.md)

[۱۷ قاعدهٔ کارگردانی و راکورد سیناتک](../shot-reconstruction/references/directing-17.md) را بخوان. بندهای ۲، ۷، ۸، ۱۲ و ۱۴ تا ۱۶ را به پروندهٔ نقش، وسیله و مکان وصل کن.


طبق [کارگردانی حرکت زنده](../shot-reconstruction/references/live-action.md)، برای هر وسیله تکیه‌گاه، بند، ناحیهٔ تماس و تغییر مالکیت را مشخص کن. زمین و دکور ثابت را از بدن‌ها و لوازم متحرک جدا نگه دار.

## ادامهٔ پروژه و کنترل حرکت دوربین
برای هر عابر قابل تشخیص، شناسه، مرجع جدا، سن ظاهری، فرم صورت، مو، اندام، رنگ و جنس لباس، وضعیت بار، بند، دست‌ها و سمت حرکت ثبت کن. ابتدا از تصاویر موجود و برش واضح و مجاز همان فرد استفاده کن. از تکرار صورت و لباس میان افراد جلوگیری کن. همان فرد باید در نماهای بعد ثابت بماند. هویتِ پنهان یا پشت‌به‌دوربین را از روی حدس تأیید نکن. استثنای مالک را فقط برای همان نما ثبت کن.

## قرارداد مشترک راهنمای حرکت و راکورد
دارایی واحد، نقش هر مرجع و وضعیت بار و لباس را به شناسه متصل کن. مدارک تصویری هر وضعیت و ناحیهٔ فرد روی شیت گروهی را نگهدار. [دستور کار](../shot-reconstruction/references/madame-routing.md)


## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# دارایی — cinatech-03-assets

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep skill names, file names, IDs and statuses in English.

This hub says "what this person, this costume, this place and this object look like", as a measurable spec (body size, face, finger count, hex colours, every object of a place) that later frames are checked against. Part 1 of the episode image lock: `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md`. It produces reference images that do not depend on any one platform, proves they hold from another angle, and gets each one locked by the owner. Every later frame and clip consumes these assets by ID, version and hash.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۳ از ۱۱: شخصیت، لباس و مکان** | قبلی: ۲ انتخاب مدل و بودجه | بعدی: ۴ گفتار

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Consumable video frames (start, end, bridge) and clean room plates: `cinatech-06-image`.
- Storyboard drafts, layout renders, camera placement: `cinatech-05-previs`.
- Choosing the model, interface or mode of a shot: `cinatech-02-route`.
- Changing the script or the shot list: `cinatech-01-development`.
- Upscaling. This hub adds no upscale step. An image may be enlarged only before its approval, and the enlarged file is then reviewed again as a new version. A locked asset is never enlarged, regenerated or overwritten.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub:
  - Script lock (text lock and shot list). Missing: go to `cinatech-01-development`; do not invent characters or locations from an unlocked draft.
  - Output of `cinatech-02-route` entry `feasibility` (candidate routes, which interface each shot family may use). Missing: go to `cinatech-02-route`; without it you cannot know whether a tool ID (Element, Soul ID) is needed.
  - Initial rows of `state/rights.csv`. Missing: `cinatech-01-development` provides them.

## Steps

Open one or two skills per step. Start at the first step whose input is missing; do not redo a step whose output is already recorded in state.

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 1 | Asset bible as an identity spec: body and size (also next to every other main character), face (eyes, nose, mouth, ears), hands with finger count, hair, every costume part with hex colour, one section per costume state, hand-held objects, things that must never appear; for places every object with count, size, colour and fixed place | `character-location-prop-bible` + part 1 of `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md` | always | `bible.md` per asset, `assets.csv` rows with IDs, `03_assets/palette.csv` |
| 2 | Look: light, palette, lens feel, texture; one anchor frame description | `camera-lighting` | always | look section of `lookbook_vNN.docx` |
| 3 | Sheet prompts: turnaround (front, side, back, three-quarter), expression sheet, hand sheet with fingers counted, one costume sheet per costume state, size line-up of all main characters side by side, location reference from every planned camera side, prop sheet, anchor frame | `cinematic-image-prompting` | always | English prompt per image in `images_manifest.csv` |
| 4 | Order: build the image package | internal method A | always | `image_order_vNN.docx` and `HANDOFF_IMG_YYYY-MM-DD_NN/` |
| 5 | Generation of the approved rows | the worker or tool named in the manifest | decisions 3 and 4 given for these rows | `out/output_vN.png` per image |
| 6 | Acceptance: sameness test and review of every returned image, item by item against the spec of `bible.md`, colours with `check_continuity.py colors` against `palette.csv` | `frame-continuity-review` | always; reviewer is not the maker | PASS / FAIL / UNVERIFIED per image with evidence |
| 7 | Asset lock by the owner, one asset at a time | internal method B | image is PASS | `ASSET-<TYPE>-NN/vN/` with image, `bible.md`, hash |
| 8 | Registration in the tool (Element, Soul ID) | `higgsfield-soul` | only if the chosen route needs a tool ID | mapping asset version → tool ID |

### Internal method A — image package ("one list, two deliveries")

1. Write `03_assets/images_manifest.csv`. The coordinator owns the original. Columns: image id, ordering hub, purpose, Persian description, English prompt, references with hash, dimensions and aspect ratio, acceptance criteria, suggested tool, estimated cost, status, version, output hash.
2. From that list build the Word order sheet `03_assets/image_order_vNN.docx`: one section per image with the same columns and thumbnails of the references. The owner marks which rows may be ordered.
3. From the same list build the worker folder (only approved rows):
   ```
   HANDOFF_IMG_YYYY-MM-DD_NN/
     AGENTS.md              rules for the worker (English)
     00_INDEX.md            table: folder, image id, purpose, status
     images_manifest.csv    copy of the shared list
     NN_<image-id>/
       prompt.txt           full English prompt
       ACCEPT.md            acceptance criteria (Persian)
       ref_01_<name>.png    reference images
       out/                 output_v1.png, output_v2.png ... never overwritten
     REPORT_codex.md        what was made, what is uncertain, self-check result
   ```
   If the project already uses the Persian file names of the existing template (`۰۰ فهرست`, `پذیرش.md`, `گزارش_codex.md`), keep them; do not rename. General folder rules: `~/.claude/skills/blender-higgsfield-film/references/codex-handoff-folder.md`.
4. `AGENTS.md` must say: change nothing outside this folder; output exactly at the requested dimensions; every version is a new file; self-check against `ACCEPT.md`; write the report file.
5. On return, the coordinator reviews every output independently, records the result in the original manifest, and writes the exact defect for the next version into that image's folder.

### Internal method B — locking one asset

1. Confirm the image is PASS in step 6 and that the owner has seen it (decision 2).
2. Create `03_assets/ASSET-<TYPE>-NN/vN/`; copy the accepted image(s) and the final `bible.md` there. Types follow the design IDs, e.g. `ASSET-CHR-01@v2`.
3. Compute the hash with `state_check.py hash` and put it in `assets.csv`.
4. Ask the coordinator to record the lock. From now on this version is immutable; a correction becomes `v(N+1)` and the previous version stays.

## Conditional skills

| Skill | Open only when |
|---|---|
| `higgsfield-character-design` | a character must be designed before any prompt is written |
| `higgsfield-moodboard` | the owner wants several look options to choose from |
| `short-drama-image-prompts` | the format is short drama only |
| `higgsfield-soul` | the route uses Higgsfield sheets or Elements (also step 8) |
| `higgsfield-soul-id` | the face of a real person is used, with written consent in `state/rights.csv` and decision 3; training is paid (decision 4) |
| `style-cinematography-director` | use the installed copy for the approved look sheet if available, otherwise retain the existing locked look |

## Ask the owner

- Style, period, visual references.
- Whether the face of a real person appears in the film (and, if yes, where the written consent is).
- Which look option is chosen; which image of each asset is the one to lock.

## Never ask

Anything already in `state/project_state.json`: film type, destination, total budget, available tools, script version, candidate routes, audio strategy.

## Outputs

- `03_assets/lookbook_vNN.docx`
- `03_assets/ASSET-<TYPE>-NN/vN/` with the image(s), `bible.md` and hash
- `03_assets/assets.csv`, `03_assets/palette.csv` (asset, state, part, hex, tolerance)
- `03_assets/images_manifest.csv`, `03_assets/image_order_vNN.docx`, `HANDOFF_IMG_YYYY-MM-DD_NN/`

Image types owned by this hub: moodboard, look book, character / expression / costume sheet, location reference, prop sheet, anchor frame.

## What to record in state

Through the coordinator, using `state_check.py write` — never by editing `state/` files directly from the hub:

- asset ID, version, hash, type, path;
- lock status of each asset and the owner decision it rests on;
- mapping to a tool ID (Element or Soul ID) if registered, per interface;
- review evidence (who reviewed, which test frames, result);
- any new consent row needed in `state/rights.csv` (the coordinator writes it).

## Acceptance

Gate: FilmGuard Gate C applied to reference images, with a sameness test proportional to risk.

- Every main character: at least one fresh frame from a different angle that still reads as the same person (face, hair, build, costume).
- Every item of the identity spec holds on every sheet: finger count on each visible hand, eyes, nose, mouth, ears, size relative to the other characters, every costume part; each listed colour within its ΔE2000 tolerance in `palette.csv` (default 5).
- Every costume state planned in the script has its own locked sheet; a costume state with no sheet blocks the frames of the shots that use it.
- Every multi-person scene: one group frame, with a head count that matches the script.
- Location and prop references agree with their `bible.md` (materials, colours, marks, scale).
- No extra element, no unreadable or invented text, dimensions as ordered.
- The reviewer is never the maker of the image. A worker's self-check in `REPORT_codex.md` is input, not a verdict.
- Results of these reviews apply to the reference image only; they do not transfer to any frame or video made from it.

## Owner decisions

- (1) Technical result: the independent reviewer, with evidence, bound to the file hash.
- (2) Artistic choice: the owner chooses the look and locks each asset.
- (3) Permission to send to an external service: needed for every generation outside this machine, including free ones and Codex working on its own subscription; always for a real person's face.
- (4) Permission to spend: needed per request for paid generation and for Soul ID training.
- (5) Permission to publish: not used here.

One decision never implies another. Locking an asset is not permission to generate with it.

## On FAIL / UNVERIFIED / BLOCKED

- FAIL: write the exact defect in that image's folder; fix the same asset as a new version; the old version stays. A new attempt needs a new decision 4 (and 3 if the data sent changes). No automatic paid retry.
- UNVERIFIED: not enough evidence (for example no second angle yet). Do not lock, do not reject; request the missing review.
- BLOCKED: missing consent, missing script lock or missing permission. Name who must supply it and stop that asset only.
- A changed asset after lock makes STALE only the consumers of the replaced version; see `~/.claude/skills/cinatech-tool-state/references/stale-table.md`. Report them; do not regenerate them here.

## N/A cases

The hub is never N/A as a whole. Step 8 (registration in the tool) is N/A when the chosen route needs no tool ID; record the reason.

## Next hub

`cinatech-05-previs`, entry `board` (a board may start with draft assets or stand-ins). `cinatech-04-voice` and previs `layout` run in parallel with this hub.

## Cost and context

- Steps 1-4, 6, 7 cost nothing. Step 5 costs credits or sends data out; Soul ID training is paid. Show an estimate before every paid request and follow `~/.claude/skills/cinatech-tool-state/references/paid-requests.md` (an UNKNOWN request blocks resubmission until the owner decides).
- Capabilities and prices are per interface (web, API, MCP); never carry one over to another. Anything not tested on this project stays UNVERIFIED.
- Read the bible of the asset in hand, not all assets. Owner reports are Word only, in `گزارش‌ها`; the manifest, `prompt.txt` and `AGENTS.md` are tools, not reports.

## اول تمام تصاویر حرکت قسمت، سپس ویدیو
برای هر قسمت، راهنمای ../shot-reconstruction/references/motion.md را پیش از کار بخوان و بخش متناظر با مرحله را اجرا کن. این قاعده در تعارض با استثنای پایلوت یا سفارش صرفاً ابتدا و انتها برای همان قسمت اولویت دارد. شیت‌های کاراکتر و دکور، وضعیت تمام وسایل، مسیر و زمان کنش‌ها، عکس‌های میانی گویای هر حرکت و مرز کلیپ‌ها را برای کل قسمت کامل کن. تا بازبینی مستقل، تأیید صریح مالک روی برگهٔ تصویری Word کل قسمت، قفل قبلی و موفقیت ../shot-reconstruction/scripts/motion_gate.py هیچ کلیپ تولیدی نساز. در مرحلهٔ ویدیو تمام لحظه‌های مصوب و پیوستگی بین کلیپ‌ها را کنترل کن. VACE اختیاری است.

## بافت اختیاری SAM 2 و Unlimited-SVG
فقط برای نقش دوبعدی در صورت درخواست یا بهبود قابل‌بررسی، راهنمای [../shot-reconstruction/references/masked-svg.md](../shot-reconstruction/references/masked-svg.md) را اجرا کن. پیش‌فرض خاموش است و تأیید راکورد و قفل لازم است.

## کاربرد ابزارها در نمای سه‌بعدی کامل
برای ساخت دارایی از عکس، SAM2 و TripoSR و Unlimited-SVG را طبق کاربرد بررسی کن و خروجی تأییدشده را به نماهای مربوط پیوند بده. [راهنمای شش ابزار و ثبت شواهد](../shot-reconstruction/references/shot-tools.md)

## راکورد در پروژهٔ سیناتک
[مسیر مشترک Blender و Higgsfield](../blender-higgsfield-film/references/cinatech-review.md) را در مرحلهٔ مربوط بخوان. اولویت با نسخهٔ قفل‌شدهٔ پروژه و دروازهٔ جاری سیناتک است. اتود، سبک نمونه، مدل پیش‌فرض و هزینهٔ آموزشی جای تصمیم مصوب را نمی‌گیرند.

## مرجع‌ها در روش راهنمای حرکت (به‌روز ۲۰۲۶-۱۲-۲۴)
قدم‌های ۳ و ۱۰ [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md):
- برای شیت تازه بند ۱۵ و برای نمای خالی مکان بند ۱۶ را اجرا کن. برش لباس بدون چهره فقط در صورت نیاز و بدون تغییر مرجع اصلی مجاز است.
- هر مرجع فقط یک کار دارد و همان کار در `owns` بسته نوشته می‌شود. دوربین، قاب، زمان و جای آدم‌ها مال هیچ عکسی نیست.
- رنگ لباس و پوست با رنگ مکان سنجیده شود؛ لباسِ هم‌رنگ پس‌زمینه گم می‌شود (بیرونی، آزموده‌نشده).
- عکسی که صحنه را با آدم نشان می‌دهد دارایی نیست: در `cinatech-06-image` از یک فریم شماره‌دارِ راهنما ساخته می‌شود و با هر تغییر راهنما کهنه می‌شود.
- برای اصلاح، به اصل برگرد: عکسِ ویرایش‌شده دوباره ویرایش نمی‌شود و قاب‌گرفته از یک برداشت جای مرجعِ اصلی را نمی‌گیرد (بیرونی، آزموده‌نشده).
