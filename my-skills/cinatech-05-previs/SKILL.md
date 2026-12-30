---
name: cinatech-05-previs
description: "سیناتک، مرحلهٔ ۵ از ۱۱: استوری‌برد و چیدمان Blender. CinaTech hub (previsualization). Designs every shot before money is spent - 3D layout and cameras in Blender, storyboard, animatic, and camera matching to an approved start frame. Three entries - layout (after cinatech-02-route feasibility, conditional), board (after cinatech-03-assets and cinatech-04-voice), match (after a PASS start frame from cinatech-06-image, conditional). Followed by cinatech-02-route (pilot or final), or cinatech-07-video after match. Triggers - پیش‌نمایش، چیدمان، استوری‌برد، انیماتیک، تطبیق دوربین، پریویز، اتاق ثابت، بلندر."
---

## مکمل‌های سیناتک | مرحلهٔ 05

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `threejs-world-generation` (اصلی) ثبات زمین و کوه‌ها
- `path-control-camera` (اصلی) ترسیم مسیر دوربین
- `cinatech-madame-library` (اصلی) بازی و کنترل پایان نما
- `madmae-plate-to-video` (اصلی) سنجش پیش‌نمایش و شرح نما
- `style-cinematography-director` (اصلی) زبان بصری فیلم
- `storyboard-prompt-builder` (اصلی) استوری‌بورد متصل به شیت
- `hyperframes-core` (اصلی) زمان‌بندی پیش‌نمایش
- `claymation-explainer-director` (اختیاری) استوری‌بورد سبک خمیری
- `hyperframes-animation` (اختیاری) حرکت لایه‌ها
- `unrender` (اختیاری) تطبیق چندزاویهٔ Blender


## پوشش الزامی تمام صحنه‌ها

از شیت مصوب هر فرد و لباس همان لحظه شروع کن. در [دفتر شخصیت و نما](../cinatech-03-assets/scene-coverage.md) ترتیب پنل‌ها، فریم و لنز، وضعیت دست و بار، مسیر نگاه، زمان صدا و اتصال دو طرف کات را مشخص کن. نمای کلی گروه برای کنترل داخلی است.

در هر دو حالت layout و full3d پنل مستقل هر نما را در 05_previs/board ثبت کن. پیش از تأیید دستور coverage را اجرا کن. هر شخصیت حاضر شیت معتبر و هر نما استوری‌بورد تصویری لازم دارد. برای نمای بدون شخصیت علت را ثبت کن. از شیت مصوب موجود دوباره استفاده کن. کسری یا تغییر مدرک، تولید نهایی را تا بازبینی متوقف می‌کند. [قواعد و نمونهٔ ثبت](../cinatech-03-assets/scene-coverage.md)

[۱۷ قاعدهٔ کارگردانی و راکورد سیناتک](../shot-reconstruction/references/directing-17.md) را بخوان. بندهای ۱ تا ۶، ۱۱، ۱۲ و ۱۶ را در دوربین، زمان تماس و خوانایی حجم‌ها اجرا کن.


## قرارداد حرکت انسانی و دوربین

در [کارگردانی حرکت زنده](../shot-reconstruction/references/live-action.md)، گام را با Gait Motion و تماس را با Conceptual Smooth Rigging در صورت دسترسی بررسی کن. راهنمای بازی داخلی و راهنمای سادهٔ مدل را جدا تحویل بده.
در راهنمای ساده فقط کادر، هندسه، مسیر و زمان جای‌گیری را دنبال کن. بازی انسان و جانور را از آدمک تقلید نکن. [روش و کنترل](../shot-reconstruction/references/video-guide.md#performance)
دو خروجی جدا نگه دار. در Blender چیدمان کامل و تماس‌ها را محلی بررسی کن. برای مدل، بسته به بندهای ۱ تا ۶ راهنمای محیط خالی یا حجم‌های رنگی بساز. فقط حالت خالی باید فاقد نقش و بار متحرک باشد.


## ادامهٔ پروژه و کنترل حرکت دوربین
در صورت وجود قفل سرعت، پیش از تحویل هر راهنمای تک‌نما، scripts/camera_pace.py VIDEO NEW.csv --episode EPISODE --stage guide را اجرا کن. با مرجع راهنما و با مقیاس یکسان عرض و زمان بسنج. از روی صدک ۹۵ و اوج حرکت، گذرهای تند را جدا ببین. نماهای ثابت را ثابت نگه دار. برای نماهای آرام و نزدیک، سرعت کمتر مجاز است. نزدیک شدن به سقف هدف نیست. در صورت هشدار، حرکت بازیگر را از دوربین تفکیک کن، در اندازهٔ تحویل وضوح را بررسی کن و قبل از ارسال سرعت را اصلاح یا دلیل تفاوت را ثبت کن. مرجع را بدون تأیید مالک عوض نکن.
در حرکت صعودی، سرعت روی تصویر را علاوه بر سرعت جهان اندازه بگیر. مسیر سه‌بعدی و لنز و دو سر قفل‌شده را نگه دار. اوج تند را با توزیع دوبارهٔ زمان روی همان مسیر کم کن، شروع و ترمز را تدریجی کن و قبل از رسیدن به سوژه سرعت را کاهش بده. زمان ریگ، صدا و قدم‌ها را با دوربین نکش. ریتم، طول گام، تماس و انتقال وزن هر باربر مستقل باشد. فاصلهٔ بارها، برگشت دست‌خالی، گذر از پیچ و هم‌پوشانی را کنترل کن. سنگ، خط کوه و هندسهٔ دور را با دو عمق مجزا و مرجع ثابت بسنج.
راهنمای واضح بدون محوشدگی مصنوعی را در Blender و در صورت استفاده Three.js با ماتریس و زمان مشترک بگیر. scripts/camera_pace.py VIDEO NEW.csv با OpenCV و NumPy روی هر دو نسخهٔ هم‌اندازه اجرا شود. اوج و صدک ۹۵ جابه‌جایی، وضوح لبه و قاب‌های بحرانی را کنار هم ببین. حرکت بازیگر و بافت روی شاخص اثر دارند. نتیجهٔ عددی به‌تنهایی مجوز تولید نیست.

## قرارداد مشترک راهنمای حرکت و راکورد
دوربین و حرکت در Blender. برای کنترل تماس --contacts و برای پیش‌نمایش اختیاری از three_cache.py و three_preview.cjs استفاده کن. Path-Controlled Camera روی کپی. باززمان‌بندی قفل تازه نمی‌سازد. [دستور کار](../shot-reconstruction/references/madame-routing.md)


## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# پیش‌نمایش — cinatech-05-previs

برای ریگ شخصیت، انتقال حرکت، Kimodo یا راهنمای متحرک Blender، [روال ریگ و آزمون حرکت](../shot-reconstruction/references/kimodo-rig.md) را اجرا کن. وضعیت پل، موتور، متن‌خوان، کنترل اسکلت و رندر را جدا ثبت کن. آزمون فنی مجوز تولید قسمت نیست.


در بازسازی یا ادامهٔ پروژه با Blender، [راهنمای ۹ ابزار](../shot-reconstruction/references/blender-nine.md) را بخوان و در مرحلهٔ ۵ با blender_addons_probe.py وضعیت ابزارها و شواهد واقعی هر نما را ثبت کن. نبود ابزار نامرتبط مانع کار نیست.


## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep skill names, file names, IDs and statuses in English.

This hub says "where everyone stands in this shot and where the camera is". It owns scene geometry, cameras and their matrices, layout renders, storyboard drafts, the animatic and the motion reference video. It spends nothing: its purpose is to find problems before a frame or a clip is paid for.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۵ از ۱۱: استوری‌برد و چیدمان Blender** | قبلی: ۴ گفتار | بعدی: ۶ قاب‌های همهٔ نماها و قفل تصویری

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Consumable frames (start, end, bridge) and clean room plates: `cinatech-06-image` (made on this hub's cameras).
- Ordering or generating video: `cinatech-07-video`.
- Character, costume, location design: `cinatech-03-assets`.
- Per-shot model and mode plan: `cinatech-02-route`.
- Final edit, colour, upscale in DaVinci Resolve: `cinatech-08-post`.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub, per entry:
  - `layout`: locked shot list and output of `cinatech-02-route` entry `feasibility`. Missing: `cinatech-01-development` or `cinatech-02-route`.
  - `board`: assets at least in draft (stand-ins are allowed) from `cinatech-03-assets`; locked or guide voice takes from `cinatech-04-voice` unless the film is silent. Missing: open that hub; do not invent a look or a line reading.
  - `match`: a start frame with PASS at Gate C from `cinatech-06-image`. Missing or not PASS: stop; do not match a camera to an unapproved frame.
- Blender tool check: the export and the renders run with Blender in the background (`blender -b`, no MCP needed). For building the scene, Blender is used through the Blender MCP if it is connected. Its connection is UNVERIFIED until you have tried it in this session with a read-only call. If it fails, report BLOCKED for `layout` / `match` and say so; do not claim a layout exists.

## Entries

| Entry | When | Conditional? | Result |
|---|---|---|---|
| `layout` | after `route:feasibility`, in parallel with assets and voice; for a locked set BEFORE any plate | never N/A: every location and every shot | `.blend`, layout renders, `matrix_world` and `lens` of every camera |
| `board` | after assets and voice | never N/A | board frame per shot, `animatic_vNN.mp4`, owner's creative approval |
| `match` | per clip, after the start frame is PASS | yes | motion reference video for that clip |

Blender is mandatory for every shot of the episode: a simple static shot, a face close-up and an exterior too. Each location has one `.blend`; each shot has its own camera and a timeline marker with the shot ID; every character and movable prop stands on a named mark. Detail may be low (proxy geometry), coverage may not: `previs_gate.py` fails for any shot of the locked shot list that has no scene, camera, start and end positions and layout renders. Follow `../cinatech-tool-state/references/preproduction-law.md` step by step.

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| L1 | Locked room: room, one fixed camera per framing, object book | `locked-set-plan` | entry `layout`, fixed location with locked cameras | `05_previs/layout/*.blend`, camera table, object book |
| L2 | Other scene: simple proxy-geometry layout | internal method A; or `blender-higgsfield-film` (its stage 2 only) | entry `layout`, complex scene that is not a locked room | `.blend`, layout renders, `matrix_world` and `lens` per camera |
| B1 | Storyboard frame for every shot | `short-drama-storyboard` + `camera-framing` | entry `board` | `05_previs/board/SC01-SH003_draft.png` |
| B1b | State of everything, shot by shot: for each shot start and end, every character and object with its costume state, mark (named Blender mark or x,y), pose and what it holds; a `path` for every move inside a shot; a planned bridge shot wherever a character would otherwise jump to a new place. Check with `python ~/.claude/skills/cinatech-06-image/scripts/check_continuity.py states 05_previs/shot_states.csv` until PASS | part 2 of `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md` | entry `board`, always | `05_previs/shot_states.csv`, `05_previs/color_boxes.csv` (filled when frames exist), Word summary for the owner |
| B2 | Animatic | internal method B | board frames exist | `05_previs/animatic_vNN.mp4` |
| B3 | Creative approval of the animatic and of the shot-state table (who is where, in what, holding what, in every shot) | — (owner) | B1b PASS and B2 done | approval recorded against both file hashes |
| M1 | Camera built from the final start frame; motion reference video | `blender-matched-previz` | entry `match`, complex camera or body move | `05_previs/match/SC01-SH003-C01_previz.mp4` |

### Internal method A — simple proxy-geometry layout (Blender)

1. Confirm the Blender MCP answers (read-only summary of the open file). Inspect before changing anything; never modify an existing scene destructively without the owner's yes.
2. Set scene units to metres and the project frame rate and output aspect ratio from `master_spec.md`.
3. Block the space with primitives at real scale: floor, walls, door and window openings, main furniture. No materials or detail.
4. Place one stand-in per character (a simple figure about 1.7 m, or as the bible says) at the marks the shot list gives; name objects by asset ID.
5. Add one camera per framing, named by shot ID. Set the lens from the shot list; frame the shot.
6. Read `matrix_world` and `lens` of every camera and save them in `05_previs/layout/cameras.csv`.
7. Render one layout still per camera (viewport or workbench quality is enough) into `05_previs/layout/`.
8. Save as a new `.blend` version; never overwrite an accepted file. Compute hashes.

### Internal method B — animatic

1. Collect one board frame per shot (several for a long move): a drawn draft, a layout render, or a promoted stand-in.
2. Take each shot's duration in frames from the shot list; do not round to seconds.
3. Lay the frames in shot-list order at those durations at the project frame rate.
4. Place the guide audio: locked or guide takes from `04_voice/` at their line positions. Silent film: no voice track.
5. Render locally to `05_previs/animatic_vNN.mp4` (FFmpeg; no cloud, no cost).
6. Check with `ffprobe`: total frames equals the sum of shot durations; frame rate matches. Write a shot/time table beside it.
7. Show the owner. Record timing changes as proposals for `cinatech-01-development`; do not edit the locked shot list here.

### Fusion note

Fusion (inside DaVinci Resolve) is only an optional alternative for a single simple shot: parallax of stills or a simple camera move, and only if the owner asks for it. It does not replace the `.blend` contract: a stable multi-shot set, real scale, rigged stand-ins and the `.blend` file that `locked-set-plan` and `blender-matched-previz` require do not come out of it. Do not open Resolve from this hub.

## Conditional skills

| Skill | Open only when |
|---|---|
| `seedance-storyboard-grid-to-video` | a multi-panel board sheet is wanted; use only its sheet-building part |
| `continuity-check` | a neighbouring shot exists and the join must be checked on the board |
| `blender-higgsfield-film` | a non-locked-room scene needs a layout; only its stage 2 |

## Ask the owner

- Whether a scene is worth a Blender layout (give the cost in time).
- Creative approval of the animatic; any timing change they want.
- Whether a bought (generated) board is wanted instead of layout renders or simple drawings.

## Never ask

Anything already in `state/project_state.json` or the shot list: frame rate, aspect ratio, shot durations, lens notes, routes, which scenes are locked sets.

## Outputs

- `05_previs/board/SC01-SH003_draft.png`
- `05_previs/animatic_vNN.mp4`
- `05_previs/shot_states.csv` (approved) and `05_previs/color_boxes.csv`
- `05_previs/layout/*.blend` (plus layout renders and the camera table)
- `05_previs/match/SC01-SH003-C01_previz.mp4`

Generated board images are ordered with the shared image package of the design ("one list, two deliveries": `images_manifest.csv` → `05_previs/image_order_vNN.docx` and a `HANDOFF_IMG_YYYY-MM-DD_NN/` folder), as written in `~/.claude/skills/cinatech-06-image/SKILL.md`.

## What to record in state

Through the coordinator, using `state_check.py write` — never by editing `state/` files directly from the hub:

- path and hash of each `.blend`, layout render, board frame, animatic version and previz video;
- per camera: shot or framing ID, `matrix_world`, `lens`;
- the owner's creative approval bound to the animatic hash;
- N/A decisions for `match` with the reason (`layout` is never N/A);
- whether the Blender MCP connection was actually verified in this session.

## Acceptance

- `layout` (locked set): matrix and lens are identical for all keys of one framing; one fixed camera per framing. Reviewed by the coordinator.
- `board`: every shot has a frame; animatic timing equals the shot list, frame for frame.
- `board`: `shot_states.csv` passes `check_continuity.py states` (no jump between shots, no teleport, no silent change, no appearing or vanishing, every costume change planned), its marks agree with the Blender layout, and the owner approved it. Without this, `cinatech-06-image` orders no frame.
- `match`: overlay of the first frame on the start frame; one mid-move contact point; the end of the move. If the generated frame has the wrong screen direction, do not match the camera to it — the frame is rejected and goes back to `cinatech-06-image`.
- The reviewer is not the maker of the file under review.
- The creative approval of the animatic does not replace FilmGuard Gate B, which is still run before the production of each clip.

## Owner decisions

- (1) Technical result: coordinator or independent reviewer, with evidence.
- (2) Artistic choice: the owner approves the animatic.
- (3) Permission to send to an external service: only if a board image is generated outside this machine.
- (4) Permission to spend: only for a paid generated board; Blender and local renders cost nothing.
- (5) Permission to publish: not used here.

One decision never implies another. An approved animatic is not permission to generate any frame or clip.

## On FAIL / UNVERIFIED / BLOCKED

- FAIL at `board`: redo that shot's frame or timing as a new version. A shot that cannot be staged goes back to `cinatech-01-development` with the reason.
- FAIL at `match`: fix the camera, or reject the start frame (wrong side, wrong geometry) back to `cinatech-06-image`.
- UNVERIFIED: scripts of `locked-set-studio/scripts` and the corrected `locked-set-*` paths have not been run and tested in the design review; treat their result as UNVERIFIED until checked on this project. The same holds for the Blender MCP connection.
- BLOCKED: Blender unavailable, start frame not PASS, assets or voice missing. Name the hub that supplies it.
- Changed shot duration, dialogue or asset after approval: the animatic becomes STALE (`~/.claude/skills/cinatech-tool-state/references/stale-table.md`); review first, rebuild only if the review fails.

## N/A cases

`match` is N/A for a simple shot; record the reason per clip. `layout` and `board` are never N/A.

## Next hub

After `board`: `cinatech-02-route`, entry `pilot` (optional) or `final`. After `layout` alone: back to `board`. After `match`: `cinatech-07-video` for that clip.

## Cost and context

- No credits. Blender is free but slow; a board from layout renders or simple drawings is cheaper than a bought board.
- Read one scene's shots at a time; do not load every `shot.json`. Inspect a Blender scene progressively, not by dumping it.
- Owner reports are Word only, in `گزارش‌ها`; `.blend`, CSV and MP4 files are working files.

## اول تمام تصاویر حرکت قسمت، سپس ویدیو
برای هر قسمت، راهنمای ../shot-reconstruction/references/motion.md را پیش از کار بخوان و بخش متناظر با مرحله را اجرا کن. این قاعده در تعارض با استثنای پایلوت یا سفارش صرفاً ابتدا و انتها برای همان قسمت اولویت دارد. شیت‌های کاراکتر و دکور، وضعیت تمام وسایل، مسیر و زمان کنش‌ها، عکس‌های میانی گویای هر حرکت و مرز کلیپ‌ها را برای کل قسمت کامل کن. تا بازبینی مستقل، تأیید صریح مالک روی برگهٔ تصویری Word کل قسمت، قفل قبلی و موفقیت ../shot-reconstruction/scripts/motion_gate.py هیچ کلیپ تولیدی نساز. در مرحلهٔ ویدیو تمام لحظه‌های مصوب و پیوستگی بین کلیپ‌ها را کنترل کن. VACE اختیاری است.

## بافت اختیاری SAM 2 و Unlimited-SVG
فقط برای نقش دوبعدی در صورت درخواست یا بهبود قابل‌بررسی، راهنمای [../shot-reconstruction/references/masked-svg.md](../shot-reconstruction/references/masked-svg.md) را اجرا کن. پیش‌فرض خاموش است و تأیید راکورد و قفل لازم است.

## قانون: کتاب کارگردانی در Blender برای همهٔ نماها
پیش از هر کار این مرحله [قانون پیش‌تولید](../cinatech-tool-state/references/preproduction-law.md) را بخوان و گام ۵ آن را قدم‌به‌قدم اجرا کن. خلاصه:

1. هر مکان یک `.blend` در `05_previs/layout/` با اندازهٔ واقعی؛ هر جایگاه یک Empty به نام `MARK.<نام>`؛ هر شخصیت و وسیلهٔ متحرک ویژگی `ct_entity`؛ هر نما یک دوربین و یک نشانگر خط زمان هم‌نام شناسهٔ نما.
2. خروجی و رندر آغاز و پایان هر نما: `blender -b FILE.blend --python-exit-code 1 -P scripts/blender_export.py -- EPISODE --render --guides` (رندر آغاز و پایان، ویدیوی پیش‌نمایش و عمق، اندازهٔ نما و حرکت دوربین هر نما)
3. جدول وضعیت از Blender: `python -B scripts/previs_gate.py EPISODE draft`، سپس پر کردن کنش و مسیر و ذخیره با نام `shot_states.csv`. جایگاه دستی نوشته نمی‌شود.
4. `python -B scripts/previs_gate.py EPISODE all` باید PASS شود (صحنه، دوربین، وضعیت، حرکت، رندر و استوری‌برد، انیماتیک).
5. پس از «بله»ی مالک، شناسهٔ `previs_gate.py EPISODE inspect` در `05_previs/previs_approval.json` ثبت می‌شود. عامل به‌جای مالک تأیید نمی‌نویسد.

6. **سه‌بعدی کامل، به انتخاب مالک:** حالت هر قسمت را مالک انتخاب می‌کند؛ آن را در `05_previs/blender_mode.json` ثبت کن (`full3d` یا `layout`). (به‌روز ۲۰۲۶-۱۲-۲۴) اگر مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد (Seedance 2.6 Flash، Happy Wan)، `layout` با راهنمای ساده پیشنهاد کن تا ظاهر سه‌بعدی به ویدیو نرسد؛ اگر مدل ظاهر را از خود رندر می‌گیرد (مثل Vivix)، `full3d`؛ برای بعضی کارتون‌ها `layout`. در `full3d` صحنه و شخصیت‌ها کامل و با متریال و نور ساخته می‌شوند و با `--full3d` روی کارت گرافیک رندر می‌شوند: ویدیوی مرجع هر نما و پنج عکس به ترتیب. جزئیات در بخش «سه‌بعدی کامل» قانون پیش‌تولید. راهنمای کار در Blender: [اسکیل‌های مرجع Blender](references/blender-skills/README.md).

7. **نقشهٔ دوربین:** پیش از ساختن دوربین‌ها `05_previs/camera_plan.csv` از روی دکوپاژ نوشته می‌شود: اندازهٔ نما، زاویه (و کجی)، حرکت دوربین، خط ۱۸۰ درجه و عبور عمدی از آن. دوربین‌های Blender همان را اجرا می‌کنند و `previs_gate.py EPISODE cameras` آن‌ها را با نقشه می‌سنجد. خط کنش در Blender دو Empty به نام `AXIS.<نام>.A` و `.B` است. جزئیات و مقدارهای مجاز: بخش «نقشهٔ دوربین هر نما» در قانون پیش‌تولید.

تیک‌های 05.01 تا 05.07 دفتر قسمت همین بررسی‌ها را در هر بار خواندن دوباره اجرا می‌کنند. هر جا این بخش با متن قدیمی‌تر همین فایل ناسازگار بود، این بخش ملاک است.

## کاربرد ابزارها در نمای سه‌بعدی کامل
در full3d پیش از کار، scripts/previs_gate.py EPISODE tool-plan را اجرا کن. هر شش سطر هر نما را تکمیل کن. کنترل scenes و تأیید 05.07 این دفتر را نیز می‌سنجند. [راهنمای شش ابزار و ثبت شواهد](../shot-reconstruction/references/shot-tools.md)

## راکورد در پروژهٔ سیناتک
[مسیر مشترک Blender و Higgsfield](../blender-higgsfield-film/references/cinatech-review.md) را در مرحلهٔ مربوط بخوان. اولویت با نسخهٔ قفل‌شدهٔ پروژه و دروازهٔ جاری سیناتک است. اتود، سبک نمونه، مدل پیش‌فرض و هزینهٔ آموزشی جای تصمیم مصوب را نمی‌گیرند.


## راهنمای حرکت و نقشهٔ حرکت هر نما
(به‌روز ۲۰۲۶-۱۲-۲۴، قانون مالک) ورودی نقشهٔ حرکت، دفتر حرکت مرحلهٔ ۱ است (`01_development/movement_ledger_vNN.csv`، روش در `../cinatech-01-development/references/purpose-and-movement.md`): هر آدم، گروه، حیوان و وسیله در راهنما همان مبدأ، کار، مسیر و پایانی را دارد که آن‌جا نوشته شده. کسی در راهنما یکهو نمی‌ایستد: هر ایست دلیل دیدنی و کاهش سرعت دارد، و هر پیکر پس‌زمینه یا از قاب بیرون می‌رود یا به جای نام‌داری می‌رسد. اگر راهنما مسیری لازم دارد که دفتر ندارد، ساخته نمی‌شود؛ به مرحلهٔ ۱ برمی‌گردد.
(به‌روز ۲۰۲۶-۱۲-۲۴) این راهنمای متحرک برای هر نما ساخته می‌شود و پیش از عکس‌های همان نما می‌آید، چون عکس‌ها از فریم شماره‌دار آن ساخته می‌شوند. ورودی `match` و واژهٔ «conditional» در جدول‌های بالا فقط دربارهٔ مسیر قدیمی‌اند (اول قاب آغاز، بعد ویدیوی مرجع حرکت) و در مسیر راهنمای متحرک به کار نمی‌روند. قدم‌های ۱ تا ۹ [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md) را برای هر نما اجرا کن: قرارداد نما، مقصد همهٔ افراد و وسایل، دفتر انتخاب افزونه‌ها با `tool_choice.py`، صحنه و دوربین، صدای تأییدشده روی تایم‌لاین و دستهٔ لب هر گفتار، حرکت، نوع آدمک، و `motion_map.py` روی کل ویدیو با همهٔ برش‌ها به‌همراه `beats.csv`. نقشهٔ متحرک از بالا، جدول زمان و راهنمای متحرک بخشی از کتاب کارگردانی است و پیش از تأیید 05.07 به مالک نشان داده می‌شود. نقشهٔ دارای FAIL تحویل نمی‌شود.

(به‌روز ۲۰۲۶-۱۲-۲۴) از همان راهنما: فقط آدم‌هایی در قاب باشند که متن قفل‌شده در آن نما گذاشته است. برای هر گوینده بازهٔ عبارت‌هایش در `tracks.json` نوشته شود (`speech`)؛ هشدار «talk» (کسی هنگام حرف از پشت سر گوینده رد می‌شود) یا با تغییر مسیر برطرف می‌شود یا با دلیل ثبت می‌شود. لرزش دوربین روی دست در راهنما ساخته نمی‌شود. فایل راهنمایی که فرستاده می‌شود صدا ندارد؛ نسخهٔ باصدا فقط برای بازبینی مالک است. پیش از تأیید، در اندازهٔ تحویل دیده شود که هر لحظهٔ نام‌دار خوانده می‌شود. در یک آزمایش نمای باز ۱۰۸۰ انتقال آشکار رنگ راهنما به لباس مشاهده نشد. هویت، بار و بند همچنان نیازمند رأی جداگانه‌اند. ساده‌کردن سر آزمون مستقل است.
