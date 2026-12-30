---
name: cinatech-02-route
description: "سیناتک، مرحلهٔ ۲ از ۱۱: انتخاب مدل و بودجه. CinaTech route hub. Decides, with evidence, which model, interface and mode builds each shot. Three entries - feasibility (after the shot list; locks master_spec, proposes finish_profile candidates), pilot (optional paid test of at most 3 clips after the animatic), final (per-shot plan and budget). Preceded by cinatech-01-development and cinatech-05-previs board; followed by cinatech-03-assets, cinatech-04-voice, cinatech-05-previs, then cinatech-06-image. Triggers: مسیر ساخت، امکان‌سنجی، انتخاب مدل، آزمون اولیه، پایلوت، برنامهٔ هر نما، بودجهٔ تولید."
---

## مکمل‌های سیناتک | مرحلهٔ 02

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `claymation-explainer-director` (اختیاری) استوری‌بورد سبک خمیری
- `get-available-resources` (اختیاری) ظرفیت سیستم مقصد


[۱۷ قاعدهٔ کارگردانی و راکورد سیناتک](../shot-reconstruction/references/directing-17.md) را بخوان. طبق بندهای ۱، ۳، ۵، ۷ و ۱۷ نوع راهنما و ورودی‌های پشتیبانی‌شده را پیش از برآورد تعیین کن.


## سیاست جاری سیناتک | اول Blender محلی، بعد Flash یا Happy Wan
(به‌روز ۲۰۲۶-۱۲-۲۴، جمع دستورهای مالک) اول ابزار محلی: صحنه، دوربین، زمان، حرکت و برش هر نما در Blender ساخته می‌شود و سبک و قفل‌های قبلی حفظ می‌شود. ویدیوی نهایی با Seedance 2.6 Flash یا Happy Wan در Higgsfield ساخته می‌شود؛ Happy Wan Prime استفاده نمی‌شود و پیش‌نویس 480p گرفته نمی‌شود. هر آپلود و هر برداشت پولی «بله»ی جدای مالک می‌خواهد، با نام مدل، وضوح و قیمت زنده. اتصال Bridge، تکرار، ارتقای وضوح و هر کار ابریِ خودکار ممنوع است. حالت راهنما (`layout` یا `full3d`) را مالک برای هر قسمت انتخاب می‌کند: وقتی مدل کنار ویدیوی راهنما عکس مرجع هم می‌گیرد، راهنمای سادهٔ `layout` پیشنهاد می‌شود تا ظاهر سه‌بعدی به ویدیو نرسد. این بند دروازهٔ قسمت را برنمی‌دارد. روش: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
راهنمای اجرایی در shot-reconstruction/references/shot-tools.md است. پس از قفل، model_kit.json را محلی تحویل بده. انتخاب و اجرای مدل مقصد مرحلهٔ جداگانه است.


# مسیر — cinatech-02-route

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep technical names, file names and statuses in English.

This hub decides which model, interface and mode builds each shot, and backs every decision with evidence. A capability is a dated reading of one interface, not a fact stored in this file.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۲ از ۱۱: انتخاب مدل و بودجه** | قبلی: ۱ فیلمنامه و فهرست نما | بعدی: ۳ شخصیت، لباس و مکان

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Writing final prompts, generating media, or choosing a take (`cinatech-06-image`, `cinatech-07-video`).
- Upscale tests, the finish test, or anything in Resolve (`cinatech-08-post` : finish). Feasibility never opens Resolve and asks it nothing.
- Fixing `cinatech-11-export`; this hub only flags a master it cannot accept.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites: locked shot list and `master_spec.md` draft (from `cinatech-01-development`), and the owner's budget cap. `pilot` and `final` also need the approved animatic (from `cinatech-05-previs` : board). `pilot` needs the locked assets of the test scene (`cinatech-03-assets`), the voice take of the test line (`cinatech-04-voice`) and the board frame. If one is missing, say which hub provides it and stop; do not improvise it.

## Entries

| Entry | When | Cost | Ends with |
|---|---|---|---|
| `feasibility` | After the shot list; again when a model changes | None | Candidate routes per shot family, audio strategy, locked `master_spec`, `finish_profile` candidates |
| `pilot` (conditional) | After animatic approval, before `final` | Paid; needs permission | Measured results for a few clips |
| `final` | After the pilot or equivalent evidence | None | Per-shot plan and budget |

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| F1 | Ask the feasibility questions | internal method | `feasibility` | Answers recorded |
| F2 | Destination and master; lock `master_spec` | `video-delivery-specs` | `feasibility` | `master_spec.md` locked, export-fit flag |
| F3 | Read capabilities of each available interface | internal method | `feasibility`; repeat every project and before any spend | `02_route/capabilities_YYYY-MM-DD.csv` |
| F4 | Candidates per shot family and audio strategy | `higgsfield-video-prompting` (its "Decision rule for a shot" table) | Higgsfield branch only; other models via `model-adaptation` | Candidate routes |
| F5 | `finish_profile` candidates | internal method | `feasibility` | Candidates, none approved |
| P1 | Pilot scope, cap and clip list | internal method | `pilot` | Scope approved by the owner |
| P2 | Build the pilot clips inside the temporary scope | the entered hub's own skill | `pilot` | Takes, Gate B and Gate C results |
| P3 | Measure sample files with `ffprobe` | internal method | `pilot` | Measured values |
| R1 | Accept pilot results or equivalent evidence | internal method | `final` | Evidence per route |
| R2 | Per-shot plan and budget | guide of the chosen model (same skills as F4) | `final` | `02_route/route_plan_vNN.csv` |

**F1. Feasibility questions** (ask only what state does not hold):

1. Main destination and aspect ratio?
2. Is there speech? Which language? Is a mouth visible in close-up?
3. Audio strategy: the model's own audio, our voice with lip correction, narration, or dialogue-free? (An exception shot may differ, with the reason recorded.)
4. Is the location fixed or changing? (locked-set method or not)
5. Is camera or body motion complex? (Blender reference needed; independent of question 3)
6. Are characters real people's faces? (consent, Soul ID, decision 3)
7. Multi-person or crowd scenes? (group-identity test)
8. Which interfaces are available: web, MCP, CLI, API, local?
9. Total budget cap and absolute pilot cap?
10. Is there data that must not leave the machine? (local route mandatory for it)

**F2. `master_spec`** is what the destination demands; it depends on no tool and is locked here. Item groups: **frame** (dimensions and orientation, pixel aspect, crop or bars, title-safe area, main version and derived versions per destination); **time** (fractional timeline rate, time origin, drop-frame mode, half-open range rule, policy for variable-rate files); **colour** (working and delivery space, gamma, signal range, bit depth, chroma sampling, file tags); **file** (codec and container of intermediate and master; alpha storage if needed); **audio** (sample rate, channel map, loudness and true-peak target per destination, sync point); **companions** (subtitle file, picture without sound, mix stems).
Export fit: the existing `cinatech-11-export` currently accepts only a 16:9 master at 1080p or 2160p, with a fixed loudness target. If the master is vertical, square or any other size, or a destination needs another loudness target, flag it to the owner now and record the export step as `BLOCKED` until `cinatech-11-export` is extended. Do not promise the missing capability.

**F3. Reading capabilities.** Do not rely on any model table from memory, from this file or from the design document. Each project, and again before any spend:

1. For each available interface, read its own source: the read-only model list of the MCP connection, the official API reference, the official product or help page, the local `G:\AI_Tools\MODELS.md`. No generation.
2. Write one row per fact with columns: model, version, interface, operation, input role, allowed value, evidence level, URL or tool name, date.
3. Evidence level is one of: `document` (official public page), `interface spec` (read-only model list of the connected interface), `project experience` (written in the owner's own skills), `UNVERIFIED` (no evidence). "Verified by run" exists only after a pilot.
4. API, Web and MCP of the same model are separate rows. Never extend a capability from one interface to another.
5. A file older than 30 days is re-read; write a new dated file, never edit the old one.

**F5. `finish_profile` candidates.** A section of `project_state.json` that points to the `master_spec` revision. Each item is `candidate` or `approved`; here everything is `candidate`. Items: finishing path (FFmpeg or Resolve; "finish without Resolve" is valid), upscale (`none`, or tool + model + factor; "no upscaling" is valid), input colour per model (measured later from a sample, never assumed), handles per cut, Resolve version (`UNKNOWN` until `cinatech-08-post` detects it), processing limits, timeline exchange format, file-naming rule. Never write an unknown value as decided: leave it `null` or `UNKNOWN`. Approval happens after the finish test in `cinatech-08-post`, by the owner.

**P1-P3. Pilot.**

1. Scope: a "pilot scope" listing the clips and the cap, approved by the owner. First round at most 3 clips: two connected clips (only if the film has continuous motion) and one clip for the film's hardest feature (close-up Persian line, group frame, or complex motion).
2. Cap: the lesser of 5% of the variable media-production budget or the owner's absolute cap. Pilot-only preparation, references and failed attempts all count inside the cap. Multi-model film: split the cap, one clip per model for the feature it was chosen for. Low budget: draft locally (no low-resolution paid draft, owner decision 2026-12-24), one paid clip only for what cannot be judged locally. Long project or series: 5% for episode one; later episodes reuse evidence.
3. Temporary scope: `cinatech-06-image`, `cinatech-05-previs` : match (only if the route needs a reference video), `cinatech-07-video`, and for lip-sync the lip section of `cinatech-08-post` : finish are entered for these clips only. Every clip still needs its own decision 3 and decision 4, Gate B and Gate C. Follow `~/.claude/skills/cinatech-tool-state/references/paid-requests.md` and show an estimate first.
4. Measure: real width, height, fps, bit depth and colour tags of each sample file with `ffprobe` (read from the file, not assumed); accepted count out of generated count; cost per usable second; join result; lip quality; adherence to the reference video. No upscale or Resolve test here.
5. Stop when: the cap is reached, one clip gets two quality rejections, or the main feature of the route is rejected.
6. A result is valid only for the same model, interface, mode, resolution and motion class. Change any of the five and the pilot is repeated. Three samples give a range, never a fixed rate for the whole film.
7. A pilot clip may enter the film only if it was made with the approved asset and script versions, passed Gate C and the owner selected it.

**R2. Per-shot decision table** (condensed):

| Shot situation | Suggested route | Condition |
|---|---|---|
| Fixed room, locked camera | Start and end frame on the plate, frame-driven model | Project rule (short clip, both frames), not a model limit |
| Complex camera or body motion | Start frame + Blender reference video | Model must accept both together; test before relying on it |
| Dialogue, mouth visible | Our approved voice + lip correction | The model's own audio only by the owner's decision |
| Simple short shot | Start frame only | Cheapest route |
| Continuation of the same motion | Real last frame of the selected take, or the model's extend | Compare both in the pilot |
| Confidential data or zero budget | Local model per `MODELS.md` | Check licence limits of the local model before publishing |
| Several characters, exact identity | Image reference or Element per person | Reference cap of that interface |

A multi-model film is allowed; each clip has its own `route`. Switching model inside a continuous motion needs one accepted test join; at a cut it is free.

## Conditional skills

| Skill | Open only when |
|---|---|
| `higgsfield-stack` | The Higgsfield interface in use must be detected. |
| `higgsfield-seedance-2-5` | That model is a candidate and its modes are needed. |
| `locked-set-vivix` | Fixed-room method. |
| `higgsfield-audio` | Planning audio layers for the audio strategy. |
| `model-adaptation` | A non-Higgsfield model is a candidate. |

## Ask the owner

The ten F1 questions; the pilot scope and cap; approval of the final plan and budget.

## Never ask

Destination, budget, interfaces or audio strategy already in state; anything the shot list already states per shot.

## Outputs

- `02_route/capabilities_YYYY-MM-DD.csv`
- `02_route/route_plan_vNN.csv` (per shot: main route and fallback, each pointing to a capability row)
- `master_spec.md` locked (new version number; the draft is not overwritten)
- Pilot report: Word (.docx) in `گزارش‌ها`, with the `ffprobe` measurements

## What to record in state

Through the coordinator, using `state_check.py write`; never edit `state/` files directly. Fields: `route` of each clip in its `shot.json` (with the capability row it relies on), default route and audio strategy in `project_state.json`, `master_spec` revision and lock, `finish_profile` candidates with `inputs_measured` filled from the pilot, pilot scope and cap, export-fit flag.

## Acceptance

No media gate of its own; Gate B and Gate C still apply to every pilot clip. Checks: every shot has a main route and a fallback; no `UNVERIFIED` input combination is the basis of the plan unless a pilot measured it; every route cites a capability row dated within this project; `master_spec` has no undecided item presented as decided. The reviewer of the plan is not its author.

## Owner decisions

(1) technical result of each pilot clip; (2) artistic choice if a pilot clip is to enter the film; (3) send permission per pilot clip, also for free cloud work; (4) spend permission per request, one request each; approval of candidate routes, pilot plan, final plan and budget. Approving the plan or the pilot scope is not a spend permission. (5) does not apply.

## On FAIL / UNVERIFIED / BLOCKED

- `FAIL` (script not feasible with available tools): return to `cinatech-01-development` with the list of problem shots.
- `UNVERIFIED` capability: keep it `UNVERIFIED`; either pilot it or choose a route with evidence.
- `BLOCKED`: missing animatic, asset, voice take or budget cap; name the providing hub. An `UNKNOWN` paid request blocks resubmission until the owner decides.
- After two quality rejections of a clip in `cinatech-07-video`, the shot comes back here for a redesigned plan.

## N/A cases

The hub is never `N/A`. `pilot` is skipped when equivalent evidence exists (same model, interface, mode, resolution, motion class, capability unchanged), when the whole film uses a free local model (the first clips are the test), or when the film is under two minutes (the first two clips of scene one, built under a strict gate, are the test). Record the reason.

## Next hub

After `feasibility`: `cinatech-03-assets`, `cinatech-04-voice`, `cinatech-05-previs` : layout (parallel). After `pilot`: `final`. After `final`: `cinatech-06-image`.

## Cost and context

`feasibility` and `final` cost nothing. `pilot` spends and needs permission per request. Open one or two skills per step; read model guides only for candidate models.

## مدل و قیمت در روش راهنمای حرکت (به‌روز ۲۰۲۶-۱۲-۲۴)
- تصمیم مالک: ساخت با Seedance 2.6 Flash یا Happy Wan. Happy Wan Prime استفاده نمی‌شود. پیش‌نویس 480p گرفته نمی‌شود؛ راهنمای Blender خودش پیش‌نویس است.
- حدهای هر مدل (حالت‌ها، وضوح، طول، شمار مرجع‌ها) با تاریخ خواندن در `../shot-reconstruction/scripts/models.json` ثبت است و `package_gate.py` رکورد کهنه‌تر از ۳۰ روز را قبول نمی‌کند. پیش از هر خرج از سند زندهٔ مدل دوباره خوانده شود (قدم F3 همین هاب).
- خوانده‌شده در ۲۰۲۶-۱۲-۲۴: Happy Wan عکس آغاز را همراه مرجع‌های دیگر نمی‌پذیرد و Flash آن را فقط در `omni_reference` می‌گیرد. کمترین طول Happy Wan ۲ ثانیه و Flash ۴ ثانیه است.
- قیمت همیشه زنده و با همان ورودی‌های واقعی پرسیده می‌شود؛ عدد جدول‌های قدیمی مبنا نیست.
- جدول برداشت‌های B018 رتبه‌بندی مدل‌ها نیست، چون هیچ دو برداشتی فقط در مدل فرق نداشتند. «نمای بازِ پرحرکت با Happy Wan و گفت‌وگو با Seedance 2.6 Flash» فقط نامزد یک آزمون است.
- هر قاعدهٔ «بیرونی، آزموده‌نشده» یک متغیر است: در هر برداشت پولی فقط یکی. روش کامل: [راهنمای حرکت Blender برای ساخت ویدیو](../shot-reconstruction/references/video-guide.md).
