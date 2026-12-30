---
name: cinatech-10-qc
description: "سیناتک، مرحلهٔ ۱۰ از ۱۱: کنترل کیفیت. CinaTech hub, quality control. Verifies the candidate master (full FilmGuard Gate D review, AI-artifact pass, technical specs measured with ffprobe, viewing tests, upscaled-range checks) and closes the rights, consent and AI-disclosure file. Never fixes a file itself. Open it after cinatech-08-post (entry master) has produced a candidate master with a sha256, and again after every correction; cinatech-11-export follows. Triggers - کنترل کیفیت، تأیید مستر، بازبینی نهایی، کیوسی، بستن حقوق، افشای هوش مصنوعی، QC"
---

## مکمل‌های سیناتک | مرحلهٔ 10

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `threejs-world-generation` (اصلی) ثبات زمین و کوه‌ها
- `cinatech-madame-library` (اصلی) بازی و کنترل پایان نما


[۱۷ قاعدهٔ کارگردانی و راکورد سیناتک](../shot-reconstruction/references/directing-17.md) را بخوان. بندهای ۴ تا ۶، ۸ و ۱۷ را در تمام فریم‌ها و دو سوی برش با مدرک کنترل کن.


## قرارداد حرکت انسانی و دوربین

طبق [دفتر شخصیت و نما](../cinatech-03-assets/scene-coverage.md) چهره و تغییر حالت را با شیت همان نقش و وضعیت داستانی هر دست، بار و لباس را با پنل هم‌زمان مقایسه کن. پیش و پس از تماس، پوشیدگی و کات، شمارهٔ فریم و شاهد را بنویس. موارد ناخوانا UNVERIFIED می‌مانند.

طبق [کارگردانی حرکت زنده](../shot-reconstruction/references/live-action.md) فاز اتکا، تأخیر تا گرفتن بار، واکنش مستقل جمعیت، تراکم رویدادها و زمان گفتار را روی خروجی نهایی با شواهد جداگانه بسنج.
در راهنمای ساده فقط کادر، هندسه، مسیر و زمان جای‌گیری را دنبال کن. بازی انسان و جانور را از آدمک تقلید نکن. [روش و کنترل](../shot-reconstruction/references/video-guide.md#performance)
ابتدا با سرعت واقعی، سپس فریم‌به‌فریم چرخش، اتکای پا، مکث بی‌هدف، زمان رها کردن، سرعت پیش از کات و شروع و پایان هر جمله را با مرجع بسنج. نبود برخورد به تنهایی نشانهٔ بازی طبیعی نیست.


## قرارداد مشترک راهنمای حرکت و راکورد
گزارش take_qc و نتایج مراحل ۳، ۵ و ۷ را بخوان. برای نمای متحرک دو عمق و برای هر فرد دو دست، پشت، بند، هویت و قدم را با شاهد بررسی کن. تا رفع نامشخص‌ها قفل نکن. [دستور کار](../shot-reconstruction/references/madame-routing.md)


## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# کنترل کیفیت — cinatech-10-qc

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep technical names, file names and statuses in English.

Purpose: decide, with evidence, whether one specific candidate master file (identified by its sha256) may become `master_approved`, and close the rights file. This hub only looks, measures and reports. Every correction goes back to the hub that owns the failed item.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۱۰ از ۱۱: کنترل کیفیت** | قبلی: ۹ افکت، موسیقی و میکس | بعدی: ۱۱ تیتراژ، خروجی‌ها و پاک‌سازی

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Fixing, re-rendering, re-grading, re-mixing or trimming any file. Not even "a small fix".
- Making destination versions, teaser or cover (that is `cinatech-11-export`).
- Publishing (the owner does it by hand after `cinatech-11-export`).
- Changing the cut. A marker placed on a Resolve timeline is a correction proposal, never a permission to change the master.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub and what to do when one is missing (do not improvise any of them):
  - A candidate master `08_post/master_candidate_vNN.mov` with its `sha256` recorded in state. Missing: `cinatech-08-post` (entry `master`).
  - Locked `08_post/edit.json` (`locked: true`), picture lock and sound lock recorded. Missing: `cinatech-08-post` (entry `edit`) or `cinatech-09-sound`.
  - `master_spec.md` locked and an approved `finish_profile` in `state/project_state.json`. Missing: `cinatech-02-route` (entry `feasibility`) or the finishing test in `cinatech-08-post`.
  - `state/rights.csv` with the rows every earlier hub added. Missing rows: the hub that used the asset.
- Reviewer rule: the agent that built this master (ran `post:master`) must not be the one that issues decision 1 here. If you built it, say so and ask the owner to give QC to the other agent or to another session acting as reviewer.

## Steps

Run the steps in order. Open one or two skills per step, not the whole list.

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 1 | Freeze the candidate | internal method A | always | hash match recorded in the report draft |
| 2 | Full review of the assembly | `filmguard` (Gate D) | always | Gate D result per join and per shot |
| 3 | AI-artifact pass | `video-qa` (with its checklist) | always | finding list with timecode and shot ID |
| 4 | Technical specification | `video-delivery-specs`, measured with `ffprobe` | always | measured-versus-`master_spec` table |
| 5 | Upscaled and retimed ranges | internal method B | `finish_profile.upscale` is not `none`, or frame interpolation was used | four answers per range |
| 6 | Viewing tests | internal method C | always | three test notes |
| 7 | Rights, consent, AI disclosure | internal method D | always | closed `rights.csv` proposal, disclosure checklist |
| 8 | Report and owner viewing | internal method E | always | `10_qc/qc_report_vNN.docx`, owner decision |

### Internal method A: freeze the candidate

1. Read the candidate path and `sha256` from state. Do not guess "the newest file".
2. Compute the hash: `python ~/.claude/skills/cinatech-tool-state/scripts/state_check.py hash <project_dir> <file>`.
3. If the hash differs from state: stop. Status `BLOCKED`; a changed file with the same name is never accepted. Report to the coordinator.
4. Confirm picture and mix were built from the same `edit_rev`. If state cannot prove it: `UNVERIFIED`, back to `cinatech-08-post`.
5. All later steps refer to this hash. If the file changes during QC, restart from step 1.

### Internal method B: four questions for every upscaled range

For each used range that was upscaled (compare against the original parent take, in motion, not on a still):

1. Is the face the same as in the original take?
2. Does texture flicker or crawl between frames?
3. Are text and edges damaged?
4. Are the frame count and frame rate exactly the same as the parent range?

Without all four answers the range stays `UNVERIFIED` and may not be in an approved master. Also confirm the upscaled file is recorded as a derivative with its own hash and the parent take hash; if the parent hash no longer matches, the derivative is `STALE`. Interpolated ranges: additionally look for invented-frame artifacts across cuts.

### Internal method C: viewing tests

1. Silent pass: watch the whole film without sound. Is the story readable, are there jumps, repeated boundary frames, identity or costume changes?
2. Audio-only pass: listen without picture. Is every line intelligible over music, are there clicks, gaps, abrupt level changes, sync landmarks in place?
3. Fresh-viewer pass: someone who has not worked on the film watches once and says what they understood and where they were confused. If the reviewer agent has seen earlier versions, it is not fresh: ask the owner to supply a fresh viewer, or record this test `UNVERIFIED`. Do not fake it.

Also check in step 4, by measurement not by eye: dimensions, pixel aspect, fractional frame rate, constant frame rate, frame count equal to the locked edit length, bit depth, chroma subsampling, colour tags, codec and container, audio sample rate, channel mapping, audio start point and length, loudness and true peak. Targets come from `master_spec.md` and the destination specs; this hub holds no fixed number. Persian titles and subtitles: right-to-left order, joined letters, display duration, title-safe area.

### Internal method D: rights, consent, AI disclosure

1. Read `state/rights.csv`. For every row check: work, recording, duration, territory, face, voice, font, expiry date, and that the evidence file named in the row exists.
2. List every external or generated element actually present in the master (music from `09_sound/cue_sheet.csv`, sound effects, voices, likenesses, fonts, stock) and match each to a row. An element without a row is `BLOCKED`, owner: the hub that introduced it.
3. An expired or revoked row makes its consumers `STALE` and blocks publishing (see `~/.claude/skills/cinatech-tool-state/references/stale-table.md`).
4. AI disclosure: for each destination in state, write the checklist item that destination's current rules require. If you have not read the rule recently, mark it `UNVERIFIED` and say so; do not write a rule from memory as fact.
5. Hand the closing proposal to the coordinator. QC closes the rights file; it does not invent permissions.

### Internal method E: report and owner viewing

1. Draft the report in Markdown in the scratch folder, then convert to Word with `~/.claude/skills/cinatech-11-export/scripts/to_word.py`. Save as `10_qc/qc_report_vNN.docx` (new number, never overwrite).
2. The report lists every control with status, evidence path, timecode, shot ID or `edit_id`, and for each `FAIL` the owning hub.
3. Ask the owner to watch the complete master once and give the approval. The approval names the hash.

## Conditional skills

| Skill | Open only when |
|---|---|
| `continuity-check` | the edit changed since the last QC (any new `edit_rev`), to re-check the changed neighbour pairs |
| `cinatech-tool-resolve` | the finishing path is Resolve and the owner wants findings as timeline markers. Scope of the call: read and markers only. UNVERIFIED until the finishing test has passed |

## Ask the owner

- Full viewing and approval of the master (decision 2 on the final look, tied to the hash).
- A fresh viewer, if none is available to the agent.
- Rights questions that no evidence file answers.

## Never ask

Anything already in `state/project_state.json`: destinations, `master_spec`, finishing path, budget, earlier locks.

## Outputs

- `10_qc/qc_report_vNN.docx`
- `master_approved` in state, with the hash
- Evidence files (ffprobe output, loudness measurement, screenshots of findings) inside `10_qc/`

## What to record in state

Through the coordinator, using `state_check.py write` (never by editing `state/` files directly from the hub):

- `master_approved`: file path, `sha256`, `edit_rev`, `master_spec` revision, QC report path, reviewer, date, owner approval.
- Status of each control (`PASS`, `FAIL`, `UNVERIFIED`, `N/A` with reason).
- Closing state of `rights.csv` rows; AI-disclosure checklist per destination.
- One line in `state/events.jsonl` and one entry in `گزارش‌ها/پرونده_پروژه.md`.

## Acceptance

Gate: FilmGuard Gate D on the candidate master, complete, not sampled.

- Every required control is `PASS`.
- Every non-applicable control is `N/A` with a written reason.
- No `UNVERIFIED` remains open.
- No jump, repeated boundary frame or rejected join remains.
- Measured values equal `master_spec`.
- Every upscaled range has its four answers.
- Rights file closed, no element without a row, no expired row.
- The owner has watched the whole master and approved this hash.

## Owner decisions

- (1) Technical result: issued by the reviewer agent with evidence, tied to the file hash.
- (2) Artistic choice: the owner's full viewing and approval of the master.
- (3), (4): not used here; this hub sends nothing out and spends nothing.
- (5) Permission to publish: not granted here. `master_approved` is not a publish permission. One decision never implies another.

## On FAIL / UNVERIFIED / BLOCKED

- `FAIL`: name the item, the evidence and the owning hub (`cinatech-06-image`, `cinatech-07-video`, `cinatech-08-post`, `cinatech-09-sound`, or the hub that owes a rights row). Return there. The corrected file needs a new version number, a new hash and a new, complete acceptance here; earlier approval does not carry over.
- `UNVERIFIED`: do not approve and do not reject. Say which evidence is missing and who can provide it.
- `BLOCKED`: hash mismatch, missing prerequisite, a missing rights row, or an edit changed in Resolve after lock (master stays `BLOCKED` until the owner confirms a new `edit_rev`).
- `STALE` master (music, mix or selected take changed after approval): review again before export.

## N/A cases

- The hub itself is never `N/A`.
- Step 5 is `N/A` when no range was upscaled or interpolated.
- Subtitle and title checks are `N/A` when the film has none.
- Each `N/A` is recorded with its reason.

## Next hub

`cinatech-11-export`. On `FAIL`, the owning hub of the failed item, then back here.

## Cost and context

No cost, nothing leaves the machine. Read the state summary, `edit.json`, `master_spec.md`, `rights.csv` and the `shot.json` of shots with findings only; do not load every `shot.json`.

## راکورد در پروژهٔ سیناتک
[مسیر مشترک Blender و Higgsfield](../blender-higgsfield-film/references/cinatech-review.md) را در مرحلهٔ مربوط بخوان. اولویت با نسخهٔ قفل‌شدهٔ پروژه و دروازهٔ جاری سیناتک است. اتود، سبک نمونه، مدل پیش‌فرض و هزینهٔ آموزشی جای تصمیم مصوب را نمی‌گیرند.

## برداشت‌های ساخته‌شده با راهنمای حرکت (به‌روز ۲۰۲۶-۱۲-۲۴)
هر برداشتی که در مستر است باید پیش از تدوین کنترل عددی خودش را داشته باشد (`../shot-reconstruction/scripts/take_qc.py`: نرخ و شمار فریم، جای هر برش تا یک فریم، برش ناخواسته، فریم تکراری). فریم تکراری در نمای متحرک FAIL است حتی اگر چشم نبیند. نبودِ این مدرک برای یک برداشت یعنی UNVERIFIED، صاحب: `cinatech-07-video`.
