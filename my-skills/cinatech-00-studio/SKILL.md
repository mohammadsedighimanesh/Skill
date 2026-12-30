---
name: cinatech-00-studio
description: "سیناتک، مرحلهٔ ۰ از ۱۱: شروع و ادامهٔ پروژه. Entry hub of the CinaTech AI-filmmaking system. Open it first for any request to make a whole AI film, series or short drama from idea to release, at the start of every session on a CinaTech project, and whenever the owner says \"continue\" / «ادامه بده». It reads project state, takes the coordinator lock, verifies hashes, shows open work and picks the next cinatech hub (first one is cinatech-01-development). Triggers: سیناتک، فیلم با هوش مصنوعی، ساخت فیلم از ایده تا انتشار، ادامهٔ پروژهٔ فیلم، ادامه بده، سریال با هوش مصنوعی."
---

## مکمل‌های سیناتک | مرحلهٔ 00

در شروع، موجودی ۹ مکمل اصلی و ۱۲ اختیاری را از فهرست بخوان. فقط راهنمای مرتبط با مرحله را در پوشهٔ هم‌سطح باز کن. موارد غایب را اعلام کن. برای مسیرهای محلی ابتدا تنظیمات مقصد را بررسی کن.

از [فهرست مکمل‌ها](references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `get-available-resources` (اختیاری) ظرفیت سیستم مقصد


## پوشش الزامی تمام صحنه‌ها

ترتیب کار را برای هر صحنه حفظ کن. ابتدا هویت و لباس را از شیت‌های مصوب بازیابی کن، سپس استوری‌بورد را بر همان اساس بساز و هر تصویر لازم را با اتصال جداگانه تحویل بده. برای کنترل کیفیت از [دفتر شخصیت و نما](../cinatech-03-assets/scene-coverage.md) استفاده کن. این روش مجوز بازسازی یا ارسال فایل نیست.

برای ویدیو، شیت هر شخصیت و هر قاب استوری‌بورد را در ورودی مستقل نگه دار. در آغاز و ادامهٔ کار، تفکیک فایل‌ها را طبق [روش تحویل به مدل](../cinatech-03-assets/scene-coverage.md) بررسی کن.

در شروع و ادامهٔ کار همهٔ صحنه‌ها را از فهرست مادر بازبینی کن. هر شخصیت حاضر شیت معتبر و هر نما استوری‌بورد تصویری لازم دارد. برای نمای بدون شخصیت علت را ثبت کن. از شیت مصوب موجود دوباره استفاده کن. کسری یا تغییر مدرک، تولید نهایی را تا بازبینی متوقف می‌کند. [قواعد و نمونهٔ ثبت](../cinatech-03-assets/scene-coverage.md)

[۱۷ قاعدهٔ کارگردانی و راکورد سیناتک](../shot-reconstruction/references/directing-17.md) را بخوان. بندهای ۱ تا ۱۷ را در شروع و تحویل هر پروژه مبنا قرار بده.


## قرارداد حرکت انسانی و دوربین

برای ادامهٔ کار از روش مصوب [کارگردانی حرکت زنده](../shot-reconstruction/references/live-action.md) استفاده کن. ابزارهای فعال، عکس‌های قابل استفاده و آخرین برداشت تأییدشده را بازیابی کن.
در راهنمای ساده فقط کادر، هندسه، مسیر و زمان جای‌گیری را دنبال کن. بازی انسان و جانور را از آدمک تقلید نکن. [روش و کنترل](../shot-reconstruction/references/video-guide.md#performance)
در تحویل مرحله، مرجع محیط، هویت، بازی و زمان گفتار را جدا ثبت کن. تأیید یک روش، تأیید تمام جزئیات برداشت نیست.


## ادامهٔ پروژه و کنترل حرکت دوربین
در شروع و ادامه، state/camera_pace_lock.json قسمت را بخوان. هرگاه موجود است مرجع سرعت در تمام نماهای بعدی همان قسمت برقرار است. تأیید سبک حرکت، مجوز پرداخت یا تغییر طول تدوین و تأیید خودکار نماهای دیگر نیست.
در شروع یا ازسرگیری، مرحله و قفل فعال را بازیابی کن. پیش از هر سفارش تصویر، ممیزی بازاستفادهٔ cinatech-06-image را برای نمای جاری، مرز قبلی و بعدی و نماهای آمادهٔ بعدی اجرا کن. از اول پروژه شیت‌ها و همهٔ قاب‌های لازم را با ظاهر طبیعی و سبک مصوب بساز. در ادامهٔ پروژه فقط کمبودهای مستند را به صف ساخت بفرست. گزارش آزمایشی جایگزین تأیید قسمت نمی‌شود.

## قرارداد مشترک راهنمای حرکت و راکورد
برای مرجع تا ویدیو از مسیر مشترک استفاده کن. اسکیل‌های تکمیلی بدون تغییر سبک و فقط در صورت نیاز. تحلیل دوربین محلی است و Gemini نیاز نیست. [دستور کار](../shot-reconstruction/references/madame-routing.md)


## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# ورودی سیناتک — cinatech-00-studio

برای ریگ شخصیت، انتقال حرکت، Kimodo یا راهنمای متحرک Blender، [روال ریگ و آزمون حرکت](../shot-reconstruction/references/kimodo-rig.md) را اجرا کن. وضعیت پل، موتور، متن‌خوان، کنترل اسکلت و رندر را جدا ثبت کن. آزمون فنی مجوز تولید قسمت نیست.


در بازسازی یا ادامهٔ پروژه با Blender، [راهنمای ۹ ابزار](../shot-reconstruction/references/blender-nine.md) را بخوان و در مرحلهٔ ۵ با blender_addons_probe.py وضعیت ابزارها و شواهد واقعی هر نما را ثبت کن. نبود ابزار نامرتبط مانع کار نیست.


## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep technical names, file names and statuses in English.

This hub recognises the project, restores its state, shows the open work queue and proposes which hub to open next. It talks to the owner and routes; it does no specialist work. It runs once at the start of every session and every time the owner says «ادامه بده».

## Stage list (always show first)

Begin every session reply with «**سیناتک، مرحلهٔ N از ۱۱: <عنوان>**» for the current stage, then this table in Persian with the last column filled from state: «انجام‌شده ✓», «در حال کار», «مانده», «لازم نیست» or «باید بازبینی شود» (STALE). Write «انجام‌شده» only when state records the acceptance of that stage, never by guessing from files. For a new project everything except the first is «مانده».

| مرحله | اسکیل | کار | وضعیت |
|---|---|---|---|
| ۰ | `cinatech-00-studio` | شروع و ادامهٔ پروژه | … |
| ۱ | `cinatech-01-development` | فیلمنامه و فهرست نما | … |
| ۲ | `cinatech-02-route` | انتخاب مدل و بودجه | … |
| ۳ | `cinatech-03-assets` | شخصیت، لباس و مکان | … |
| ۴ | `cinatech-04-voice` | گفتار | … |
| ۵ | `cinatech-05-previs` | استوری‌برد و چیدمان Blender | … |
| ۶ | `cinatech-06-image` | قاب‌های همهٔ نماها و قفل تصویری | … |
| ۷ | `cinatech-07-video` | ساخت ویدیو | … |
| ۸ | `cinatech-08-post` | تدوین، رنگ و مستر | … |
| ۹ | `cinatech-09-sound` | افکت، موسیقی و میکس | … |
| ۱۰ | `cinatech-10-qc` | کنترل کیفیت | … |
| ۱۱ | `cinatech-11-export` | تیتراژ، خروجی‌ها و پاک‌سازی | … |

When the owner names a stage by number («مرحلهٔ ۷», "stage 7", "level 7"), open the hub with that number after checking its prerequisites; if something is missing, say which stage provides it.

## Not this hub's job

- Any specialist work (writing, routing, images, video, sound, edit). Open the hub that owns it.
- Issuing `PASS` for any output.
- Granting permission to spend, to send data to an external service, or to publish. Only the owner gives these.
- Reading or writing state by hand. `cinatech-tool-state` does that; this hub decides, `cinatech-tool-state` only reads and writes.

## Before you start

- Open `filmguard` and keep it active (its clause 0: entry at any stage).
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub: a project folder, or a new request. Optional: `گزارش‌ها/پرونده_پروژه.md`, `HANDOFF.md`. If there is no project folder, ask the owner where to create it; do not create it in a scratch or home folder on your own.
- Codex reads skills from `~\.claude\skills\`. Same-named skills under `~\.agents\skills\` are unrelated to CinaTech; never open them instead.

State tool: `python ~/.claude/skills/cinatech-tool-state/scripts/state_check.py <command> <project_dir> ...`

Local tools: `~/.claude/cinatech_tools.json` lists where FFmpeg, Real-ESRGAN, Blender and DaVinci Resolve are on this computer. It is written by `python tools/setup_tools.py --install` in the skill package (free tools only; Blender and Resolve are installed by the owner). If the file is missing or a tool a hub needs shows `MISSING`, tell the owner that command; do not install by another route.

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 0 | New project only: create the state skeleton with `state_check.py init <project_dir> --id <SHORT_ID> --title "..." --agent <you>` | `cinatech-tool-state` | No `state/project_state.json` in the folder | `state/project_state.json`, empty ledgers |
| 1 | Read `state/project_state.json`, `HANDOFF.md` and `گزارش‌ها/پرونده_پروژه.md` | `cinatech-tool-state` | Always | Summary in your head, not in chat |
| 2 | Take the coordinator lock: `state_check.py lock <project_dir> acquire --agent <you>` (first `lock <project_dir> status`) | `cinatech-tool-state` | Always | `state/COORDINATOR.lock` or a refusal |
| 3 | Verify structure and hashes of key files: `state_check.py validate <project_dir>` | `cinatech-tool-state`, `filmguard` | Always | Validation result |
| 4 | Reconcile paid requests left `SUBMITTING` / `UNKNOWN` | `cinatech-tool-state` (its `references/paid-requests.md`) | Any such row in `state/requests.csv` | Each one resolved or put to the owner |
| 5 | Show the queue: `BLOCKED`, `UNVERIFIED`, `STALE`, then planned work | internal method | Always | Queue in chat (Persian) |
| 6 | Propose the next hub from the Route map and wait for the owner | internal method | Always | Next-work list in chat, `HANDOFF.md` |

Internal method, step by step:

1. **Read state.** Read only the project summary (`project_state.json`, `state/shots.csv`), never every `shot.json`. If the journal `پرونده_پروژه.md` exists, continue from it; do not start over.
2. **Lock.** The lock is created exclusively by the tool. If a lock already exists, write nothing, tell the owner who holds it and since when, and ask. A lock never expires by itself; only the owner releases it. If the owner makes you a worker, write only in your handoff folder.
3. **Validate.** `validate` checks JSON shape, unique IDs, file presence and hashes of selected files. A locked edit that points to a missing, rejected or unselected take is refused. If the state file is corrupt: propose the last healthy copy from `state/backup/` to the owner and open no hub until it is settled.
4. **UNKNOWN requests.** Resubmission is blocked and the reservation is not released. Read the generation and transaction history of the same account for a job with the same time, model and inputs. Found: record its `job_id` and continue tracking. Not found: report to the owner; only the owner may say "it never arrived, send again", and that is a new `intent_id` and a new decision 4. This reconciliation path is UNVERIFIED for Higgsfield (tools seen, never exercised) and UNVERIFIED for Vivix and ElevenLabs; say so when you report.
5. **Queue.** List in this order: `BLOCKED` (say who must supply the missing input or permission), `UNVERIFIED` (needs review, neither continue nor reject), `STALE` (review first; rebuild only if the review fails and the owner allows; rules in `~/.claude/skills/cinatech-tool-state/references/stale-table.md`), then planned items.
6. **Resume after a break or months.** Also check: expiry dates in `state/rights.csv`, and the age of `02_route/capabilities_*.csv`. More than 30 days old only triggers a capability re-read in `cinatech-02-route`; it invalidates nothing by itself. Before any spend, capability and price of that exact route are read again.
7. **Propose.** Name one next hub and entry, the reason, and what the owner must decide first. Open it only after the owner agrees. Open one hub at a time.

## Route map

The letters are run order (same letter = same time). The two digits in a hub name are its stage number, the order of first use; stages 02, 05 and 08 are opened again later.

Run order of the 12 working hubs. `||` = parallel. A hub starts at the first sub-step whose input is missing.

| Order | Hub : entry | When | Needs | Owner sign-off | Next |
|---|---|---|---|---|---|
| A | `cinatech-01-development` | Project start, or any script change | Idea or existing text | Script and shot-list lock (Gate A) | `cinatech-02-route` : feasibility |
| B | `cinatech-02-route` : feasibility | After the shot list | Shot list, `master_spec.md`, budget cap | Candidate routes, audio strategy, export fit | assets `||` voice `||` previs:layout |
| C | `cinatech-03-assets` | Once, and on revision | Script lock | Asset lock | `cinatech-05-previs` : board |
| C | `cinatech-04-voice` (conditional) | Film has speech | Script lock | Line lock | `cinatech-05-previs` : board |
| C | `cinatech-05-previs` : layout (conditional) | Locked set (before plates) or complex staging | Feasibility result | — | `cinatech-05-previs` : board |
| D | `cinatech-05-previs` : board | Assets at least in draft | Draft assets (stand-ins allowed) | Creative approval of animatic and of `shot_states.csv` (who is where, in what, holding what, in every shot) | `cinatech-02-route` : pilot or final |
| E | `cinatech-02-route` : pilot (conditional) | After animatic approval | Candidates, locked assets of that scene, line take, board frame | Pilot scope and cap; decisions 3 and 4 per clip | `cinatech-02-route` : final |
| F | `cinatech-02-route` : final | After pilot or equivalent evidence | Approved animatic + pilot result | Per-shot plan and budget | `cinatech-06-image` |
| G | `cinatech-06-image` | Once per episode, all shots before any video | Route plan, approved `shot_states.csv`, locked costume sheets, `palette.csv` | Episode image lock (whole episode board) | previs:match or `cinatech-07-video` |
| H | `cinatech-05-previs` : match (conditional) | Route needs a motion reference video | Start frame, layout | — | `cinatech-07-video` |
| I | `cinatech-07-video` | Per clip, only after the episode image lock | Locked frames of the clip; in continuous motion the selected take of the previous clip, compared with the locked start frame | Take selection (Gate C) | next clip, or `cinatech-08-post` : edit |
| J | `cinatech-08-post` : edit | All clips have a selected take | Selected takes | Picture lock (Gate D) | post:finish `||` `cinatech-09-sound` |
| K | `cinatech-08-post` : finish | After picture lock | Picture lock, `finish_profile` | Artistic colour choice | `cinatech-08-post` : master |
| K | `cinatech-09-sound` | After picture lock | Picture lock | Sound lock | `cinatech-08-post` : master |
| L | `cinatech-08-post` : master | Finish and sound both locked | Final picture + mix on one `edit_rev` | — | `cinatech-10-qc` |
| M | `cinatech-10-qc` | Once, and after every fix | Candidate master with hash | Master approved, full viewing | `cinatech-11-export` |
| N | `cinatech-11-export` | Once: titles, the outputs the owner chooses (site/YouTube, Instagram or all), clean-up | Approved master | Owner approves the outputs and the deletion list, publishes by hand | end of project (series: next episode at `cinatech-00-studio`) |

Return paths: FAIL at video goes back to the same clip only (new permission). Before the episode image lock a failed frame is fixed inside stage 06; after it, any change to a frame, a costume, a colour or an object is a change request that redoes every shot showing it (`~/.claude/skills/cinatech-06-image/references/episode-image-lock.md`). FAIL at post:edit goes to image or video for that shot. FAIL at qc goes to the hub that owns the failed item. A script change goes to `cinatech-01-development`, then STALE propagation. A cover or stills request from export goes back to `cinatech-06-image`. `cinatech-tool-state` is a shared service, not a hub.

## Conditional skills

| Skill | Open only when |
|---|---|
| `higgsfield-stack` | The Higgsfield interface in use (web, MCP, CLI, API) must be detected. |

## Ask the owner

Only when not already recorded: film type (short, series, short drama, commissioned), main destination, total budget, tools and interfaces available.

## Never ask

Anything present in `state/project_state.json` or the journal. Do not re-ask a decision that is recorded with a hash.

## Importing an older project

Two passes: first read and report mismatches to the owner, then record. Key each record by relative path + hash so a second import creates no duplicates.

| Old evidence | Goes to | Condition |
|---|---|---|
| `00_`-prefixed status file (`blender-higgsfield-film`) | history in `events.jsonl` | No current approval unless tied to a specific file and hash |
| Text "settings" file | candidate `route` | Must be checked against today's capabilities |
| `QA/REPORT.md` (`locked-set-studio`) | `inputs[].review` of that image | Only if the image hash matches; never to `takes` |
| Generation Ledger (`higgsfield`) | `requests.csv` | Only IDs and amounts actually in the ledger |
| Video file with no report | `takes` with `technical: UNVERIFIED` | Independent review required |

## Outputs

- `state/project_state.json` (new or updated)
- `HANDOFF.md`
- Next-work list in the conversation (Persian)

## What to record in state

Through the coordinator, using `state_check.py write`; never edit `state/` files directly. Record: project type, destination, total budget, available interfaces, active coordinator, the result of each UNKNOWN reconciliation, and the session-start event in `state/events.jsonl`. At session end regenerate `HANDOFF.md`, append one dated entry to `گزارش‌ها/پرونده_پروژه.md`, and release the lock.

## Acceptance

No FilmGuard gate is issued here. The session start is accepted when: state validates, hashes match, and no `UNKNOWN` request is left without a decision. Otherwise no hub is opened.

## Owner decisions

This hub collects none of the five decisions on the owner's behalf. It only surfaces which are pending: (1) technical result, (2) artistic choice, (3) permission to send to an external service, (4) permission to spend, (5) permission to publish. One never implies another; "continue" is not a spend or publish permission.

## On FAIL / UNVERIFIED / BLOCKED

- Validation FAIL or corrupt state: propose the last healthy copy from `state/backup/`; open no hub.
- Hash mismatch on an accepted file: mark the consumers for review per the STALE table and tell the owner; never silently re-accept a changed file with the same name.
- Lock held by another agent: BLOCKED until the owner decides.
- `UNKNOWN` request: blocks resubmission until the owner decides.

## N/A cases

Never N/A. Every session starts here.

## Next hub

Whatever the queue shows. For a new project: `cinatech-01-development`.

## Cost and context

No cost. Read summaries only (`project_state.json`, `shots.csv`, `HANDOFF.md`), not every `shot.json`. Reports for the owner are Word (.docx) in `گزارش‌ها`; JSON, CSV and `HANDOFF.md` are tools, not reports.

## قانون پیش‌تولید
ترتیب اجباری هر قسمت در [قانون پیش‌تولید](../cinatech-tool-state/references/preproduction-law.md) است: فیلمنامه، مسیر، دارایی‌ها، صدا، کتاب کارگردانی در Blender برای همهٔ نماها، همهٔ تصویرهای قسمت و قفل، و فقط بعد از آن ویدیو و صدا. در شروع هر قسمت جدول گام‌ها و تیک‌های آن را به مالک نشان بده و بگو الان کدام تیک باز است.

## روش ساخت نما در یک نگاه (به‌روز ۲۰۲۶-۱۲-۲۴)
متن کامل فقط یک جاست: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md)، ۱۶ قدم. هر هاب فقط سهم خودش را اجرا می‌کند و قاعده را از آن‌جا می‌خواند، نه از حافظه:
- `cinatech-01-development`: از همان خواندن اول فیلمنامه، کنترل هدف و حرکت (قانون مالک، ۲۰۲۶-۱۲-۲۴): هر صحنه یک کار دارد و هیچ آدم، جمعیت، حیوان یا وسیله‌ای بی‌دلیل، بی‌مقصد یا بی‌تکلیف رها نمی‌شود؛ دفتر حرکت و فهرست ایرادها پیش از قفل (`../cinatech-01-development/references/purpose-and-movement.md`). بعد در ردیف هر نما، مسیر و مقصد هر آدم و هر وسیله؛ فقط آدم‌هایی که متن قفل‌شده در آن نما گذاشته است.
- `cinatech-02-route`: مدل، حدهای زندهٔ آن و قیمت زنده.
- `cinatech-03-assets`: برگهٔ هر شخصیت، عکس مکانِ خالی، رنگ لباس در برابر رنگ مکان.
- `cinatech-04-voice`: گفتار تأییدشده و دستهٔ لب هر جمله (L0، L1، L2).
- `cinatech-05-previs`: برای هر نما و پیش از عکس‌ها، قدم‌های ۱ تا ۹ (صحنه، دوربین، صدا روی تایم‌لاین، حرکت، آدمک، نقشهٔ حرکت و برگهٔ زمان).
- `cinatech-06-image`: قدم ۱۰ (عکس‌ها از فریم شماره‌دارِ همان راهنما).
- `cinatech-07-video`: قدم‌های ۱۱ تا ۱۶ (متن، دروازه و بازبین دوم، یک برداشت با هر «بله»، کنترل برداشت، درس تازه).
- `cinatech-08-post` و `cinatech-09-sound`: پایان‌بندی؛ آنچه اجرا شده و ایده‌های آزموده‌نشده در `../cinatech-tool-resolve/references/finish-lessons.md`.

صاحب هر چیز: دوربین، قاب، زمان، جای آدم‌ها و برش مال ویدیوی راهنماست؛ ظاهر مال عکس‌ها؛ بازی و زمان گفتار مال متن؛ خود صدای تأییدشده در تدوین می‌نشیند.

تصمیم‌های مالک که هاب‌ها دوباره باز نمی‌کنند: ساخت با Seedance 2.6 Flash یا Happy Wan؛ Happy Wan Prime نه؛ پیش‌نویس 480p نه؛ برای هر ارسال و هر برداشت «بله»ی جدا.

فقط ایده‌های خارج از روش‌های پذیرفته‌شدهٔ ۱۷گانه تابع روند پیشین هستند. ایده‌ای که از بیرون می‌آید (آموزش، کانال، سازندهٔ دیگر) درس نیست: اول نقد می‌شود، به نقد جواب داده می‌شود، با برچسب «بیرونی، آزموده‌نشده» وارد می‌شود و در هر برداشت پولی فقط یکی از آن‌ها امتحان می‌شود. فهرست آزمون‌های باز در پایان همان راهنماست.

نقشهٔ تصویری کل اسکیل برای مالک: [references/cinatech-guide.html](references/cinatech-guide.html). این صفحه عکسِ وضعیتِ ۲۰۲۶-۱۲-۲۴ است؛ اگر متن اسکیل عوض شد، این صفحه هم به‌روز شود.
