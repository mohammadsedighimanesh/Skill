---
name: cinatech-07-video
description: "سیناتک، مرحلهٔ ۷ از ۱۱: ساخت ویدیو. CinaTech hub, the per-clip video loop: Gate B, video prompt, paid-request procedure, review of each take with video-qa and continuity-check, the owner's choice of take, and extraction of the real last used frame from the original take. No upscaling here. Open it for every clip after cinatech-06-image (or cinatech-05-previs match) and before cinatech-08-post edit. Triggers - تولید ویدیو، ساخت کلیپ، برداشت، انتخاب برداشت، آخرین فریم، بازبینی کلیپ"
---

## مکمل‌های سیناتک | مرحلهٔ 07

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `cinatech-madame-library` (اصلی) بازی و کنترل پایان نما
- `madmae-plate-to-video` (اصلی) سنجش پیش‌نمایش و شرح نما
- `seedance-saga-director` (اختیاری) اتصال پنل‌ها


## پوشش الزامی تمام صحنه‌ها

برای هر بازیگر حتی در عمق صحنه، شیت مستقل لازم است. در بستهٔ schema=2 نگاشت board_frames و اتصال جداگانهٔ هر تصویر را طبق [دفتر شخصیت و نما](../cinatech-03-assets/scene-coverage.md) با package_gate.py کنترل کن. در مسیرهای دیگر همین موارد را با فهرست واقعی درخواست بسنج. گزارش کنترل را پیش از ارسال ثبت کن.

برای هر مدل، شیت هر شخصیت و هر قاب استوری‌بورد موردنیاز را جداگانه به ورودی تصویری متصل کن. پیش از استعلام و ارسال، ترتیب واقعی فایل‌ها، نقش هر کدام در پرامپت و سقف حالت انتخابی را طبق [روش تحویل به مدل](../cinatech-03-assets/scene-coverage.md) تطبیق بده.

پیش از ساخت هر برداشت، حتی در ادامهٔ پروژه، کنترل --before-video را اجرا کن. با تغییر مرجع، تأیید دوباره لازم است. هر شخصیت حاضر شیت معتبر و هر نما استوری‌بورد تصویری لازم دارد. برای نمای بدون شخصیت علت را ثبت کن. از شیت مصوب موجود دوباره استفاده کن. کسری یا تغییر مدرک، تولید نهایی را تا بازبینی متوقف می‌کند. [قواعد و نمونهٔ ثبت](../cinatech-03-assets/scene-coverage.md)

[۱۷ قاعدهٔ کارگردانی و راکورد سیناتک](../shot-reconstruction/references/directing-17.md) را بخوان. بندهای ۲، ۳ و ۷ تا ۱۷ را روی ترتیب ورودی‌ها، زمان بازی و جفت قفل و خطای Happy Wan اجرا کن.


## قرارداد حرکت انسانی و دوربین

برای Happy Wan و سایر مدل‌های چندمرجعی، [الگوی کارگردانی حرکت زنده](../shot-reconstruction/references/live-action.md) را برای هر نما با زمان‌های همان اجرا بنویس. بازی، واکنش افراد، علت و ترتیب تماس‌ها در متن بیاید.
در راهنمای ساده فقط کادر، هندسه، مسیر و زمان جای‌گیری را دنبال کن. بازی انسان و جانور را از آدمک تقلید نکن. [روش و کنترل](../shot-reconstruction/references/video-guide.md#performance)
در متن، انگیزه، انتقال وزن و واکنش را بنویس. فاصله رسیدن تا گرفتن بار را با دیالوگ تنظیم کن. به مدل دستور تقلید بازی از راهنمای هندسه نده. از نخستین فریم هر نما افراد داخل عکس باید دیده شوند.


## ادامهٔ پروژه و کنترل حرکت دوربین
اگر state/camera_pace_lock.json موجود است، پیش از سفارش گزارش سرعت راهنما را ببین. پس از دریافت، اسکریپت camera_pace.py مرحلهٔ ۵ را با VIDEO NEW.csv --episode EPISODE --stage film روی خود فیلم تک‌نما اجرا کن. نتیجه را با فیلم مصوب همان قسمت بسنج. محوشدگی، تماس پا، مردم، خط کوه و مکث انتهایی بازبینی مستقل لازم دارند. هیچ هشداری مجوز برداشت خودکار نیست.
پیش از ارسال، نسخهٔ بازبینی‌شدهٔ حرکت با شتاب نرم، مرجع ثابت محیط، نقش تک‌تک تصاویر و راکورد عابران را ثبت کن. سرعت ثابتِ نمایشی و دنبال‌کردن دقیق راهنما، بدون تغییر ناگهانی سرعت، محوشدگی شدید، پرش فوکوس یا تغییر خط کوه را در متن بخواه. اگر نام یا تعداد ورودی مدل محدود است، حذف یا ادغام مرجع نیازمند تصمیم ثبت‌شده است. پس از تولید همان کنترل حرکت، وضوح و دو عمق و مرز برش را روی خود خروجی تکرار کن.

## قرارداد مشترک راهنمای حرکت و راکورد
برای هر سفارش پولی حتی آزمایش، schema=2، بازبین دوم و بلیت یک‌بارمصرف gated_run.py --ticket لازم است. این قاعده بر روندهای قبلی تقدم دارد. هیچ ارسال مستقیمی از MCP یا تکرار سفارش نامعلوم مجاز نیست. خاموشی سرویس را با بلیت لغو نکن. [دستور کار](../shot-reconstruction/references/madame-routing.md)


## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# ویدیو: تولید، بازبینی و انتخاب برداشت — cinatech-07-video

برای ریگ شخصیت، انتقال حرکت، Kimodo یا راهنمای متحرک Blender، [روال ریگ و آزمون حرکت](../shot-reconstruction/references/kimodo-rig.md) را اجرا کن. وضعیت پل، موتور، متن‌خوان، کنترل اسکلت و رندر را جدا ثبت کن. آزمون فنی مجوز تولید قسمت نیست.


## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep technical names, file names and statuses in English.

Purpose: for one clip at a time, produce takes, review them with evidence, let the owner choose one take, and hand the real last used frame of that take to the next clip. This is the most expensive hub: every request is planned, estimated and permitted before it is sent.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۷ از ۱۱: ساخت ویدیو** | قبلی: ۶ قاب‌های همهٔ نماها و قفل تصویری | بعدی: ۸ تدوین، رنگ و مستر

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Changing the model, mode or interface of a clip. That is `cinatech-02-route`.
- Lip-sync repair, retiming, VFX, colour, editing. That is `cinatech-08-post`.
- Making start or end frames. That is `cinatech-06-image`.
- Upscaling. No upscaling anywhere in this hub, of takes or of frames. The take stays at the resolution the model produced; upscaling exists only in `cinatech-08-post` entry `finish`.
- Generating dialogue audio (`cinatech-04-voice`) or sound effects and mix (`cinatech-09-sound`).

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites for the clip you are about to make:

| Prerequisite | Provided by | If missing |
|---|---|---|
| Clip plan: model, mode, interface, resolution, `target_frames`, `capability_ref`, budget | `cinatech-02-route` entry `final` (or a temporary scope from `pilot`) | BLOCKED. Send back to `cinatech-02-route`. Do not pick a model yourself. |
| Every input the chosen mode needs (start frame, end frame, references) with review result PASS and a recorded sha256 | `cinatech-06-image`, `cinatech-03-assets` | BLOCKED. Send back to the providing hub. |
| Motion reference video, when the plan asks for one (with the motion-guide method: the Blender guide of every shot) | `cinatech-05-previs` entry `match` | BLOCKED until it exists, or `cinatech-02-route` changes the plan. |
| In continuous motion: the previous clip has a take that is PASS and selected, and its `last_used_frame` is recorded | this hub, previous turn of the loop | Do not order this clip. Finish the previous clip first. |
| Locked voice take, when the model is driven by audio | `cinatech-04-voice` | BLOCKED. |

## Steps

One clip per pass. Never open more than two skills in one step.

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 0 | Episode image lock exists and this clip's frames carry its hashes | part 6 of `~/.claude/skills/cinatech-06-image/references/episode-image-lock.md` | always (except a pilot permit) | otherwise BLOCKED: back to `cinatech-06-image` |
| 1 | Gate B for this clip | `filmguard` (internal method 1) | always | Gate B record in `events.jsonl` |
| 2 | Write the video prompt | `higgsfield-video-prompting` | Higgsfield branch | `prompt.txt` beside the clip |
| 2 | Write the video prompt | `locked-set-vivix` | Vivix in a locked room | `prompt.txt` |
| 2 | Write the video prompt | `model-adaptation` | any other model | `prompt.txt` |
| 3 | Paid-request procedure | `~/.claude/skills/cinatech-tool-state/references/paid-requests.md` (internal method 2) | every request that spends or leaves the machine | one row in `requests.csv`, one `attempt` |
| 4 | Technical review of the take, plus identity spec and costume colours on start, middle, end and every frame with a large hand or face (`check_continuity.py colors` on extracted frames) | `video-qa` | every take that arrived | QA report, `technical` result |
| 5 | Join with the neighbours | `continuity-check` | clip has a neighbour (previous clip, or a cut already planned) | join result per boundary |
| 6 | Owner's artistic choice | internal method 3 | at least one take is PASS | `selected_take`, `selection` |
| 7 | Extract the real last used frame and compare it with the locked start frame of the next clip (identity, colour ΔE, mark, pose, holding) | internal method 4 | a take is selected | PNG + sha256, `last_used_frame`, match result |

### Internal method 1: Gate B

1. Read the clip plan from state. Confirm model, mode and interface match a row of the capability file named in `capability_ref`. A capability proven on one interface is not assumed on another.
2. For every input, check the file exists and its sha256 equals the one in state. A file with the right name and another hash is a FAIL of Gate B.
3. Confirm the join plan is written: how this clip starts (cut, or continuous from the previous clip's `last_used_frame`) and how it ends.
4. Confirm no input is an upscaled or otherwise "improved" copy. The start frame sent to the model is the approved frame itself.
5. Record PASS or the exact missing item. Without PASS, stop.

### Internal method 2: paid request (summary; the reference file rules)

1. Gate B PASS for this clip.
2. Get the cost estimate from the tool of the same interface that will be used. The hub rule wins over any skill text that says to skip the estimate. Show the estimate to the owner.
3. Ask the owner for decision 3 (send these files to this service) and decision 4 (spend this amount). Decision 4 covers exactly one request.
4. The coordinator creates `intent_id` and `request_key`, writes status RESERVED, then SUBMITTING, and saves the file before sending.
5. Send once. On a job id: SUBMITTED. Follow the same job to DONE or FAILED_SERVICE, then SETTLED with the real cost from the account history.
6. If no id came back or the agent stopped, the request reads as UNKNOWN at next entry. UNKNOWN blocks resubmission; the reservation is not released; only the owner can say "send again", which is a new `intent_id` and a new decision 4.
7. There is no automatic paid retry. Reconciliation through the Higgsfield connection has not been run or tested; for Vivix and ElevenLabs it is UNVERIFIED. The procedure lowers the chance of paying twice; it does not guarantee "exactly once".

### Internal method 3: owner's artistic choice

1. Show the owner only takes whose `technical` result is PASS, with the QA report and the join result.
2. The owner picks one take or rejects all. Record who and when. A clip has at most one `selected_take`.
3. A technical PASS is never recorded as a choice, and a choice never repairs a technical FAIL.

### Internal method 4: real last used frame

1. Work on the ORIGINAL selected take file. Never on a corrected, retimed, graded or upscaled copy.
2. Count frames and read fps and size with `ffprobe`; compare with the take record in state.
3. Decide the frame index: the last frame of the take that the clip plan uses (the final frame unless the plan trims the tail). Indexes start at 0.
4. Extract that single frame to PNG beside the take, named with the frame number, e.g. `T02_f119.png`. Template, to be confirmed at first run: `ffmpeg -i T02.mp4 -vf "select=eq(n\,119)" -frames:v 1 T02_f119.png`.
5. Open the PNG and look at it: it must be the intended frame, not a black, duplicated or blended frame.
6. Hash it with `state_check.py hash` and report `take_id`, `frame`, `path`, `sha256` to the coordinator.
7. Under the episode image lock the next continuous clip already has a locked start frame. Compare this PNG with it: identity spec, colours with `check_continuity.py colors`, mark, pose and what is held. Match: the owner chooses which of the two starts the next clip. No match: the take is rejected, or the owner decides; the locked frame is never replaced by the drifted one. Only for a pilot or a project made before the lock is this PNG itself the next start frame, with source `last_frame_of:<take_id>`.

## Conditional skills

| Skill | Open only when |
|---|---|
| `higgsfield-acting` | the clip is a performance and the prompt needs acting direction |
| `higgsfield-seedance-2-5` | the plan uses a mode of that model |
| `higgsfield-troubleshoot` | the service returned an error (service fault, not a quality failure) |
| `prompt-iteration-and-diagnostics` | after a quality FAIL, before asking permission for a second attempt |
| `model-adaptation` | the plan names a model that has no dedicated prompting skill |
| `kling-official` | the plan uses the direct Kling API |
| `ltx2` | the plan names it. It runs in the cloud on Modal and is paid: decisions 3 and 4 apply. It is not "local free". |
| `comfyui` | the plan names it AND the OpenMontage tools are installed. Their installation on this machine is not established; check first, otherwise BLOCKED. It is not "local free" by default. |

Local models: the local route is the launchers listed in `G:\AI_Tools\MODELS.md`. Read that file before use, follow it, and load one model at a time. A local run needs no decision 4, but its output still goes through steps 4 to 7.

## Ask the owner

- Decision 3 and decision 4 for each request, with the model, the resolution and the live estimate shown.
- Which PASS take is selected, or that none is.
- After an UNKNOWN request that reconciliation could not find: whether to send again.
- Permission for a second attempt after a quality FAIL.

## Never ask

Anything already in state: the model, mode, interface, resolution, duration, budget cap, the inputs, the join plan, the timeline fps. Exception (2026-12-24): the model and the resolution of each paid take are said to the owner again at the yes.

## Outputs

- `shots/SC01-SH003/C01/takes/T01.mp4` (raw take, never modified).
- `shots/SC01-SH003/C01/takes/T01_qa.md` (`video-qa` evidence; the owner-facing report is Word).
- `shots/SC01-SH003/C01/takes/T02_f119.png` (last used frame of the selected take).
- `shots/SC01-SH003/C01/prompt.txt`.
- Corrected outputs (any repaired or re-encoded copy) go to a separate file with its own name and hash. Raw and corrected never share a file name and the raw file is kept.
- Accepted outputs are never overwritten; a new take gets a new number.

## What to record in state

Through the coordinator, using `state_check.py write`; never edit `state/` files from this hub.

- `attempts` (requests): `attempt_id`, `intent_id`, `request_key`, `status`, `job_id`, `estimate`, `actual`, `unit`, `take_id`. A failed request has no take. Unknown cost is `null`, not zero.
- `takes` (media), separate from attempts: `take_id`, `path`, `sha256`, `frames`, `fps_num`, `fps_den`, `width`, `height` as measured with `ffprobe`, and `technical` {result, by, evidence, fault}.
- `selected_take`, `selection` {by, date}, `last_used_frame` {take_id, frame, path, sha256}.
- `permissions` for decisions 3 and 4; Gate B and Gate C events.
- Service fault and quality failure are recorded as different things.

## Acceptance

FilmGuard Gate C for the clip:

- The video was actually watched: first, middle and last frame, the motion in playback, and the audio if the take has any. Without watching, the status is UNVERIFIED.
- Identity, costume, props and set match the inputs; no object appears or disappears.
- No drift inside the take: finger count, eyes, nose, body size and every costume colour (within `palette.csv` tolerance) hold on start, middle, end and every close frame. Colour or costume drift is FAIL.
- The character moves only along the path of its `shot_states.csv` row and ends on the planned mark and pose; no jump.
- Measured frame count, fps and size are recorded; a difference from the timeline fps is recorded, not hidden (it is resolved in `cinatech-08-post` entry `finish`).
- Each boundary with a neighbour has a `continuity-check` result.
- The reviewer of a take is not the agent that produced it.

## Owner decisions

(1) technical result: by the reviewing agent, tied to the take hash. (2) artistic choice: the selected take. (3) permission to send: for each service and set of files, also when the cloud run is free. (4) permission to spend: one request each time. Decision 5 does not apply here. One never implies another.

## On FAIL / UNVERIFIED / BLOCKED

- FAIL (quality): write the exact fault with frame number; the dependent chain stops; the next clip is not ordered. A new attempt needs a new `intent_id` and a new decision 4.
- After two quality failures of the same clip: stop and return that shot to `cinatech-02-route` for redesign. Service faults do not count toward the two.
- FAILED_SERVICE: record as a service fault; open `higgsfield-troubleshoot` if it applies.
- UNVERIFIED: neither continue nor reject; arrange a review by another agent or the owner.
- BLOCKED: name the hub that must supply the missing input.
- STALE: if a start frame, an asset version or the selected take changes, follow `~/.claude/skills/cinatech-tool-state/references/stale-table.md`. If the new selected take has the same last-used-frame hash, the next clip need not be remade.

## N/A cases

A shot that the route plan fills with a still image, a title card or existing footage has no generation step: record N/A with the reason. Steps 4 to 7 still apply to any moving media that enters the film.

## Next hub

`cinatech-06-image` for the next clip (in continuous motion it starts from this clip's last used frame), or `cinatech-08-post` entry `edit` when the takes of a sequence are selected.

## Cost and context

Most expensive hub. No low-resolution draft is made (owner's decision, 2026-12-24): the Blender guide is the draft. Keep one clip in context at a time; read only the skill of the current step.

## اول تمام تصاویر حرکت قسمت، سپس ویدیو
برای هر قسمت، راهنمای ../shot-reconstruction/references/motion.md را پیش از کار بخوان و بخش متناظر با مرحله را اجرا کن. این قاعده در تعارض با استثنای پایلوت یا سفارش صرفاً ابتدا و انتها برای همان قسمت اولویت دارد. شیت‌های کاراکتر و دکور، وضعیت تمام وسایل، مسیر و زمان کنش‌ها، عکس‌های میانی گویای هر حرکت و مرز کلیپ‌ها را برای کل قسمت کامل کن. تا بازبینی مستقل، تأیید صریح مالک روی برگهٔ تصویری Word کل قسمت، قفل قبلی و موفقیت ../shot-reconstruction/scripts/motion_gate.py هیچ کلیپ تولیدی نساز. در مرحلهٔ ویدیو تمام لحظه‌های مصوب و پیوستگی بین کلیپ‌ها را کنترل کن. VACE اختیاری است.

## قانون: دروازهٔ ویدیو
هیچ فرمان ساخت ویدیو برای قسمت مستقیم اجرا نمی‌شود. با هر مدلی (Vivix، H3، VACE، Higgsfield و بقیه) فقط از این راه:

    python -B scripts/gated_run.py EPISODE -- <فرمان ساخت ویدیو>

برای H3 می‌توان به‌جای آن `-Episode EPISODE` را به `h3_video.ps1` داد، فقط اگر نسخهٔ آن رایانه این گزینه را دارد؛ اگر ندارد، همان فرمان H3 را از راه `gated_run.py` اجرا کن. اگر تیک‌های ۰ تا ۶ کامل نباشند فرمان اصلاً شروع نمی‌شود. دور زدن دروازه، حتی برای آزمایش همان قسمت، ممنوع است. ترتیب کار به مدل وابسته نیست: ورودی هر نما را برای هر مدلی از `python -B scripts/model_kit.py EPISODE SHOT_ID` بردار (تصویرهای قفل‌شده، رندرها و ویدیوهای راهنمای Blender، دوربین، طول، وضعیت‌ها) و فقط آنچه مدل می‌پذیرد را بده. در حالت `full3d` ویدیوی مرجع سه‌بعدی نما (`ref3d.video`) همیشه داده می‌شود، به Vivix و هر مدلی که ویدیوی مرجع می‌پذیرد. متن کامل: [قانون پیش‌تولید](../cinatech-tool-state/references/preproduction-law.md).

(به‌روز ۲۰۲۶-۱۲-۲۴) برداشت آزمایشگاهی، یعنی برداشتی که خروجی‌اش وارد قسمت نمی‌شود: در آزمون B018، به دستور مالک (۲۰۲۶-۱۲-۲۳)، از راه `../shot-reconstruction/scripts/package_gate.py` با همهٔ ردیف‌ها PASS، بازبین دوم و «بله»ی جدای مالک برای همان یک برداشت فرستاده شد، نه از راه `gated_run.py`. خروجی آزمایشگاهی در برش قسمت نمی‌نشیند مگر همان نما بعداً از دروازهٔ قسمت بگذرد. `gated_run.py` هنوز هر فرمان Higgsfield را برای قسمت رد می‌کند (بند LOCAL_3D_HOLD)؛ برداشتن آن بند تصمیم مالک است و تا آن موقع ساخت نمای قفل‌شدهٔ قسمت با Higgsfield BLOCKED می‌ماند.

## کاربرد ابزارها در نمای سه‌بعدی کامل
در full3d انتخاب VACE را با shot_tools.csv تطبیق بده. planned به معنای اجرای ویدیو نیست. فقط پس از قفل معتبر و انتخاب VACE خروجی واقعی را تولید و جداگانه ثبت کن. [راهنمای شش ابزار و ثبت شواهد](../shot-reconstruction/references/shot-tools.md)

## راکورد در پروژهٔ سیناتک
[مسیر مشترک Blender و Higgsfield](../blender-higgsfield-film/references/cinatech-review.md) را در مرحلهٔ مربوط بخوان. اولویت با نسخهٔ قفل‌شدهٔ پروژه و دروازهٔ جاری سیناتک است. اتود، سبک نمونه، مدل پیش‌فرض و هزینهٔ آموزشی جای تصمیم مصوب را نمی‌گیرند.


## ساخت با راهنمای حرکت
قدم‌های ۱۱ تا ۱۶ [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md) را اجرا کن: متن با زمان‌های `beats.csv`، دروازهٔ `package_gate.py` و بازبین دوم، قیمت تازه و «بله»ی جدای مالک، یک برداشت، کنترل عددی با `take_qc.py` و `lip_table.py`، نشاندن صدای تأییدشده روی لب خود مدل با `voice_fit.py` (قدم ۱۵)، پایان‌بندی و ثبت درس تازه. بستهٔ FAIL یا UNVERIFIED فرستاده نمی‌شود و بدون نقشهٔ حرکتِ PASS و دیده‌شده به دست مالک، درخواست پولی فرستاده نشود. مدل تا آمدن مدل تازه: Seedance 2.6 Flash یا Happy Wan (تصمیم مالک، ۲۰۲۶-۱۲-۲۴)؛ Happy Wan Prime استفاده نمی‌شود.

(به‌روز ۲۰۲۶-۱۲-۲۴) پیش‌نویس کم‌وضوح (480p) گرفته نمی‌شود. متن ویدیو در روش راهنمای متحرک طبق قدم ۱۱ همان راهنما نوشته می‌شود و بر اسکیل‌های عمومی پرامپت مقدم است. در متن یک جملهٔ داوریِ محدود می‌آید (راهنما برای دوربین، قاب، برش و جای آدم‌ها؛ عکس‌ها برای ظاهر؛ زمان گفتار و صدا همان که نوشته شده)، آدم‌های هر نما با بازهٔ حضورشان، و وقت روز یک بار و مثبت؛ هدف چشم هر گوینده و شنونده قاعدهٔ بیرونی است و فقط وقتی می‌آید که قاعدهٔ بیرونیِ همان برداشت باشد. دروازه دوازده ردیف دارد و ردیف سیزدهم («فقط یک تغییر») وقتی `compare` هست، از جمله بی‌صدا بودن راهنما، واژه‌های وقت روز، یک کار برای هر مرجع و ساخته‌شدن عکس‌ها از همین نسخهٔ راهنما. پس از بارگذاری و پیش از ساخت، ترتیب و نقش رسانه‌ها از پاسخ خود سرویس خوانده شود. پیش از هر تلاش دوباره نردبان اصلاح طی شود: وصلهٔ محلی، ویرایش یک تکه، ساخت دوبارهٔ همان یک نما، و آخر ساخت دوبارهٔ کل؛ هر کدام با «بله»ی جدا. در هر برداشت پولی فقط یکی از قاعده‌های «بیرونی، آزموده‌نشده» امتحان شود. این حد برای قاعده‌ای است که متن، عکس یا راهنمای فرستاده‌شده را عوض می‌کند؛ کنترل و ثبت همیشه انجام می‌شود.
