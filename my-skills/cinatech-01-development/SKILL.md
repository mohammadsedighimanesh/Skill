---
name: cinatech-01-development
description: "سیناتک، مرحلهٔ ۱ از ۱۱: فیلمنامه و فهرست نما. CinaTech development hub. Takes an idea or existing text to a locked screenplay and a timed shot list with fixed shot IDs, opening rights ledger rows and a draft master spec, and passes FilmGuard Gate A. Open at project start or on any script change. Preceded by cinatech-00-studio, followed by cinatech-02-route (feasibility). Triggers: توسعهٔ فیلمنامه، ایدهٔ فیلم، فیلمنامه، دکوپاژ، شات‌لیست، قفل متن، دفتر حقوق، تغییر فیلمنامه."
---

## مکمل‌های سیناتک | مرحلهٔ 01

از [فهرست مکمل‌ها](../cinatech-00-studio/references/extensions.json) فقط قواعد مرتبط با این مرحله را اجرا کن. اصلی یعنی اولویت در صورت نیاز. اختیاری فقط با انتخاب مالک فعال است. هر کار یک مسیر و یک نسخه دارد. نبود فایل یا موتور را گزارش کن و مسیر موجود را نگه دار. دستورهای مکمل مجوز نصب، عامل دیگر، ارسال، تغییر قفل، انتشار یا هزینه نیستند. قواعد FilmGuard، شیت، استوری‌بورد، سبک و تأیید مالک برقرارند. مسیر واقعی ابزار از cinatech-00-studio/local-tools.json یا تنظیم صاحب پروژه بر مسیر نمونه مقدّم است.

- `script-structure` (اصلی) ساختار و زمان روایت
- `chekhov-dramaturgy` (اختیاری) زیرمتن و مکث
- `screenplay-and-scene-writing` (اختیاری) دیالوگ و کنش


## پوشش الزامی تمام صحنه‌ها

برای هر صحنه نما و برای هر نما character_ids را در shot.json ثبت کن. افراد گذری را هم بشمار. هر شخصیت حاضر شیت معتبر و هر نما استوری‌بورد تصویری لازم دارد. برای نمای بدون شخصیت علت را ثبت کن. از شیت مصوب موجود دوباره استفاده کن. کسری یا تغییر مدرک، تولید نهایی را تا بازبینی متوقف می‌کند. [قواعد و نمونهٔ ثبت](../cinatech-03-assets/scene-coverage.md)


# توسعه — cinatech-01-development

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. Keep technical names, file names and statuses in English.

This hub goes from idea to a locked screenplay and a timed shot list. Every shot gets a fixed ID, a duration in frames and a `cut` or `continuous` boundary. It also opens the rights ledger and drafts the master spec that `cinatech-02-route` will lock.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۱ از ۱۱: فیلمنامه و فهرست نما** | قبلی: ۰ شروع و ادامهٔ پروژه | بعدی: ۲ انتخاب مدل و بودجه

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Choosing a model, interface or generation mode (`cinatech-02-route`).
- Making any image or video, or writing generation prompts (`cinatech-06-image`, `cinatech-07-video`).
- Look, character sheets and locations (`cinatech-03-assets`).
- Locking `master_spec`: this hub only drafts it; `cinatech-02-route` : feasibility locks it.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub: none besides an idea or an existing text. Optional inputs: adaptation source, client brief. If the project has no state yet, go back to `cinatech-00-studio` (it runs `state_check.py init`); do not create state here.
- If a script lock already exists and the owner wants a change, read `~/.claude/skills/cinatech-tool-state/references/stale-table.md` first and tell the owner what will become `STALE` before you edit anything.

## Steps

Start at the first sub-step whose input is missing: with a finished screenplay, start at step 5. Open one skill per step, close it before the next. A hub rule overrides the text of a skill.

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 1 | Premise and theme | `sw-premise-theme` | No accepted premise | Premise in `01_development/` notes |
| 2 | Structure | `sw-story-structure` | No accepted outline | Outline |
| 3 | Scenes | `script-scene-writer` | Not a short drama (then use `short-drama-write` instead) | `01_development/script_vNN.fountain` |
| 4 | Dialogue | `sw-dialogue` | Film has speech; `N/A` for a dialogue-free film (record the reason) | Same script file, new version; `LINE-nnn` IDs |
| 5 | Scene analysis | `direct-scene-breakdown` | Always | Beats and state changes per scene |
| 5b | Purpose and movement audit: every scene has a job; every person, group, animal and carried object has an origin, a task, a path and an end state | internal method, `references/purpose-and-movement.md` | Always, also for a finished screenplay the owner brings; again after any script change | `01_development/movement_ledger_vNN.csv`, findings with proposed text |
| 6 | Shot list | `shotlist-and-visual-breakdown` | Always | `01_development/shotlist_vNN.csv` |
| 7 | Rights ledger rows and master spec draft | internal method | Always | Rights evidence, `master_spec.md` draft |
| 8 | Gate A and lock request | `filmguard` | Always | Gate A result, owner lock |

Internal method for step 5b (owner rule, 2026-12-24: nothing in the film is left without a reason, a destination or a task; checked from the first reading of the script). Read `references/purpose-and-movement.md` and follow it:

1. Write one line per scene: what is different at its end and what it hands to the next scene. A scene with no such line is reported to the owner as a candidate to cut or merge.
2. Fill the movement ledger: one row per mover per scene (person, crowd or group, animal, carried or moving object) with where it comes from, why it is there, its path and stops (each stop with a visible cause) and its end state or exit. A mover present in one scene is accounted for in the next.
3. List every hole (left standing with no task, unaccounted for between scenes, moving with no origin or destination, contradictory geography or sun direction, script against shot note) with the smallest fix. A destination or task the text does not give is the owner's decision; offer one recommended option, never write it in as decided. No spoken line is added or changed in this pass.
4. A second agent makes its own pass without seeing your findings; merge the two lists, show the owner the proposed text in place, apply after the answer.

Internal method for step 6 (rules the shot list must satisfy, whatever the skill says):

1. Give every shot a fixed ID `SCnn-SHnnn` (for example `SC01-SH003`). Numbers do not skip by tens; display order comes later from `edit.json`, not from the ID. A retired ID is `RETIRED` and never reused.
2. Write the duration of each shot in frames, at the timeline rate written in the `master_spec.md` draft. If the destination is not yet known, state the rate as a draft assumption for `cinatech-02-route` to confirm; do not present it as decided.
3. Mark each shot boundary `cut` or `continuous` (continuous = the motion carries into the next shot).
4. Give every shot a start state and an end state (who is where, holding what, in what pose and light). No unexplained relocation between consecutive shots.
5. Give every spoken sentence an ID `LINE-nnn` and reference it from the shot that carries it.
6. Note per shot whether a mouth is visible in close-up, whether there is a group or crowd, and whether camera or body motion is complex. `cinatech-02-route` needs these three; do not choose a model here.
7. For every visible person, passers-by included, and every moving prop, write in the shot row: where it comes from, where it goes and why, when it stops or turns, what it looks at, what it holds. A destination must agree with the text and the map of the place. If the text does not say, ask the owner; do not invent it. `cinatech-05-previs` builds the motion map from these lines (`../shot-reconstruction/references/video-guide.md`).
8. Put in a shot only the people the locked text places there; never add extras for atmosphere, because each of them needs a route in previs. Mark any shot that needs all three at once: a precise camera move, a precise hand action and a readable speaking face. At storyboard, before the lock, show the owner two choices for such a shot: accept the risk, or add a short insert. After the lock the shot list, the frame counts and the line times change only by the owner's decision (`../shot-reconstruction/references/video-guide.md`, steps 1 and 2; the first sentence is our own lesson from B018, the marking of heavy shots is an outside idea, not tested here yet).

Internal method for step 7 (templates, not skills):

1. Rights: for the idea source, any adaptation source, any real person's likeness or voice, and any supplied material, write one evidence note each (what, owner, licence or consent, expiry date, proof file) in `01_development/rights/`. Ask the coordinator to enter the opening rows in `state/rights.csv`. Never write `state/rights.csv` yourself. Missing proof is `UNVERIFIED`, not assumed fine.
2. Master spec draft: get the blank template with `state_check.py template project_state` (the `master_spec` block inside it) and fill only what the owner has actually said: destination, orientation, target duration, language. Leave every other item empty or marked `UNVERIFIED`. Item groups: frame, time, colour, file, audio, companions.
3. Never write an unknown value as decided.

## Conditional skills

| Skill | Open only when |
|---|---|
| `short-film-development` | The project is a short film. |
| `sw-character-bio` | A character is complex enough to need a written bio. |
| `camera-framing` | Filling the framing columns of the shot list. |
| `camera-lens-and-movement` | Filling the lens and movement columns of the shot list. |
| `locked-set-plan` | Fixed-room film only. |
| `short-drama-write` | Short drama only, in place of step 3. |
| `sw-series-engine-bible` | Designing a series. |
| `creative-brief` | Commissioned work. |

## Ask the owner

Audience, duration, tone, dialogue-free or with speech, legal source of the idea. Ask only what is not recorded.

## Never ask

Film type, destination, total budget or tools already in `state/project_state.json`. Model or interface questions: those belong to `cinatech-02-route`.

## Outputs

- `01_development/script_vNN.fountain`
- `01_development/shotlist_vNN.csv` (fixed ID per shot, duration in frames, `cut` or `continuous` boundary, start and end state)
- `01_development/movement_ledger_vNN.csv` (one row per mover per scene: origin, purpose, path and stops, end state) and the findings of the purpose and movement audit
- `state/rights.csv` opening rows (entered by the coordinator from the evidence in `01_development/rights/`)
- `01_development/master_spec.md` (draft; locked later in `cinatech-02-route` : feasibility)

Accepted versions are never overwritten: a revision is `v02`, `v03`, and so on.

## What to record in state

Through the coordinator, using `state_check.py write`; never edit `state/` files directly from this hub. Fields: script version and hash, shot-list version and hash, shot IDs, line IDs, the script lock (owner, date, hashes), the `N/A` of the dialogue step with its reason, and the Gate A event in `state/events.jsonl`.

## Acceptance

FilmGuard Gate A (screenplay):

- Every scene has a one-line job, and every person, group, animal and carried object in it has an origin, a task, a path and an end state in the movement ledger; no hole is left without a fix in the text or an owner decision recorded as left open (`references/purpose-and-movement.md`).
- Every shot has a start state and an end state.
- No unexplained relocation of a character, prop or light between shots.
- Every shot has a fixed unique ID, a duration in frames and a `cut` / `continuous` boundary.
- Every spoken line has a `LINE-nnn` ID and belongs to a shot.
- Sum of shot durations matches the target duration the owner gave, or the difference is reported.
- The reviewer of the script and shot list is not the agent that wrote them. If no second reviewer is available, the result stays `UNVERIFIED` until the owner or another agent reviews.

## Owner decisions

- (1) Technical result: Gate A, by a reviewer with evidence.
- (2) Artistic choice: the owner locks the script and the shot list (tied to file hashes).
- (3) Permission to send to an external service: only if a text or source would leave the machine; normally not needed here.
- (4) Spend and (5) publish: do not apply. The script lock implies none of them.

## On FAIL / UNVERIFIED / BLOCKED

- Gate A `FAIL`: rewrite only the failing scene, new version number, review again.
- `UNVERIFIED`: do not lock and do not hand over to `cinatech-02-route`; get a review.
- `BLOCKED`: a rights proof for the idea or the adaptation source is missing. Say what proof is needed; the owner supplies it.
- Change after the lock: this activates the `STALE` table. Report which shots, assets, lines and takes become `STALE` before editing; a rebuild happens only if the later review fails and the owner allows it.
- If `cinatech-02-route` returns a list of shots that are not feasible with the available tools, rewrite those shots here and repeat Gate A.

## N/A cases

The hub as a whole is never `N/A`. The dialogue step is `N/A` for a dialogue-free film. Steps 1 to 4 are skipped, not `N/A`, when the owner brings a finished screenplay; it still passes steps 5 to 8.

## Next hub

`cinatech-02-route`, entry `feasibility`.

## Cost and context

No cost. Six sub-steps in a row, one skill open at a time. Read the conditional list only to choose. The owner report for the lock is a Word (.docx) file in `گزارش‌ها`; the `.fountain` and `.csv` files are working tools.
