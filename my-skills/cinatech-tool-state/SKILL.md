---
name: cinatech-tool-state
description: "سیناتک، ابزار کمکی: ثبت وضعیت پروژه. Service skill of CinaTech (not a working hub). Keeps the single record of an AI film project - project_state.json, shot.json, edit.json, requests, cost, rights - with one coordinator lock, revision numbers, hash checks and an atomic writer (scripts/state_check.py). Every cinatech-* hub opens it at session start and whenever something must be recorded. Use also for \"وضعیت پروژه\", \"ادامهٔ پروژهٔ فیلم\", \"قفل هماهنگ‌کننده\", \"ثبت برداشت\", \"درخواست نامعلوم\"."
---

# ثبت وضعیت سیناتک — cinatech-tool-state

## کنترل اجباری قسمت از ابتدا و ادامهٔ کار
برای پروژهٔ سیناتک، حتی اگر مستقیماً از وسط کار وارد شدی، ابتدا ../cinatech-tool-state/references/audit-guide.md را بخوان. پس از بررسی قفل و وضعیت، در شروع، قبل و بعد هر کار و به درخواست «از اول چک کن» دستور python -B ~/.claude/skills/cinatech-tool-state/scripts/episode_audit.py EPISODE را با مسیر واقعی اجرا کن. برای قسمت قدیمی شواهد ثبت‌نشده را از اول بازرسی و پس از تأیید ثبت کن. جدول تیک‌دار و نخستین نقص و اصلاح لازم را به فارسی نشان بده. قبولی واقعی را با --record و شواهد ثبت کن. هیچ خروجی تأییدنشده تیک ندارد. پیش از ویدیو --before-video اجباری است. قفل کل تصاویر قسمت بر استثنای پایلوت همان قسمت مقدم است. برای VACE به ../shot-reconstruction/references/vace-local.md رجوع کن.


Answer the owner in Persian. File names, statuses and commands stay in English.

This skill does not make film. It answers three questions for every other CinaTech hub: what is true now, who may write, and how a change is recorded so that Claude and Codex never overwrite each other. The tool only reads, validates, derives summaries and replaces files atomically. It decides nothing.

Tool (standard library only, no network):

```
python ~/.claude/skills/cinatech-tool-state/scripts/state_check.py <command> <project_dir> ...
```

Codex uses the same path. On Windows `~` is `C:\Users\<user>`.

## Files and who writes them

| File | Purpose | Writer | Kind |
|---|---|---|---|
| `state/project_state.json` | project facts, locks, default route, budget, `master_spec`, `finish_profile`, next hub | coordinator | source |
| `01_development/master_spec.md` | readable copy of the delivery needs for the owner; the binding values are the `master_spec` block in `project_state.json` | development drafts, route locks | document |
| `shots/<SHOT_ID>/shot.json` | everything known about one shot: clips, inputs, attempts, takes, selection | coordinator | source |
| `08_post/edit.json` | which take ranges the cut uses, in frames | coordinator, in `cinatech-08-post` | source |
| `state/requests.csv` | paid requests and their state | coordinator (`request` command) | source |
| `state/cost.csv` | settled cost | coordinator | source |
| `state/rights.csv` | rights, consent, licences, expiry | coordinator (the hub leaves the evidence in its own folder) | source |
| `state/world_state.json` | series: world at the end of each episode (`WIP` then `CANON`) | coordinator | source |
| `state/events.jsonl` | append-only log | the tool | log |
| `state/shots.csv`, `HANDOFF.md` | summaries for people | the tool (`derive`) | derived |
| `state/COORDINATOR.lock` | who is the coordinator now | the tool (`lock`) | lock |
| `گزارش‌ها/پرونده_پروژه.md` | readable history | coordinator | log |

When a source and a derived file disagree, the source wins and the derived file is rebuilt. Hubs never write in `state/`; they hand evidence to the coordinator.

## Session start (every hub runs this first)

1. `lock <project> status`. If another agent holds the lock: write nothing, tell the owner who holds it and since when, and work only as a worker (your own folder under `handoff/<agent>/`). A lock never expires by itself. Only the owner may free a lock held by someone else; then run `lock <project> release --agent <you> --owner-approved`.
2. If the lock is free and the owner told you to continue: `lock <project> acquire --agent claude|codex`. The file is created exclusively, so two agents cannot both get it.
3. `validate <project>`. Read every line. `BLOCKED` lines (a request in `UNKNOWN` or `SUBMITTING`, expired rights) and hash mismatches are reported to the owner before any other work.
4. Read `state/project_state.json`, then only the `shot.json` files the current step needs.
5. If `02_route/capabilities_*.csv` is older than 30 days, capabilities are re-read before any spend (see `cinatech-02-route`).

Session end: `derive <project> --agent <you>`, append the journal entry, then `lock <project> release --agent <you>`.

No project yet: `init <project_dir> --id <SHORT_ID> --title "..." --agent <you>` creates the folders and empty state files. It never overwrites.

## Recording a change

1. Read the current file and note its `rev` (`edit_rev` for `edit.json`).
2. Write the complete new version to a scratch file with `rev + 1`.
3. `write <project> <relative path> --from <new file> --agent <you> --event "what and why"`.

The tool refuses when you do not hold the lock, when `rev` on disk is not the one you read, or when `base_rev` of a new edit is not the current `edit_rev`. A refusal means: re-read, redo the change, never force. The previous version is kept in `state/backup/`. Never edit a source file directly and never write `shots.csv` or `HANDOFF.md` by hand.

Rights and settled cost are CSV ledgers, append only (a correction is a new row):

```
state_check.py row <project> rights --agent <you> asset=ASSET-CHR-01@v2 kind=voice_consent holder="..." licence_or_consent="..." evidence_path=04_voice/rights/consent_01.pdf expires=2027-12-31
state_check.py row <project> cost --agent <you> attempt_id=SC01-SH003-C01-A01 service=higgsfield amount=16 unit=credits evidence=state/requests.csv
```

A rights row is refused without an evidence file that exists inside the project. `world_state.json` is written with `write` like any other JSON source (`state/world_state.json`).

Get an empty shape with `template project_state|shot|edit|finish_profile`. Get a hash with `hash <file>`; always record the full sha256.

## IDs

| Level | Form | Example |
|---|---|---|
| scene and shot | `SCnn-SHnnn` | `SC01-SH003` |
| clip | `...-Cnn` | `SC01-SH003-C02` |
| paid attempt | `...-Ann` | `SC01-SH003-C02-A01` |
| take | `...-Tnn` | `SC01-SH003-C01-T02` |
| edit usage | `EDnnn` | `ED014` |
| asset | `ASSET-<TYPE>-nn@vN` | `ASSET-CHR-01@v2` |
| dialogue line | `LINE-nnn` | `LINE-045` |

Display order comes from `edit.json`, never from the ID.

## Rules the records must obey

- Build stage (`stage`) and need for review (`review_state`: `OK` or `STALE`) are separate fields. Becoming `STALE` does not erase the stage.
- Technical result (`technical.result`, one of PASS, FAIL, UNVERIFIED, N/A, BLOCKED, STALE, RETIRED) is separate from the owner's artistic choice (`selection`). A clip has at most one `selected_take`, it must be `PASS`, and `PASS` needs an evidence path.
- A request (`attempts`) is separate from media (`takes`). A failed request has no take. Unknown cost is `null`, never 0.
- The reviewer of an output is never its maker: `technical.by` must differ from the agent that generated the take.
- Accepted files are never overwritten. A new version gets a new number; the old one moves to `archived` with a reason.
- `edit.json` follows the consumption contract: half-open ranges, explicit `timebase`, per item `take_id` + `take_sha256` + `track` + source range + record range + source rate + `time_map` (`1:1`, `conform`, `retime`), one `cut_authority` (`edit_json` or `resolve`). Two edits are the same cut only if all of these match for every `edit_id`: `edit-diff A.json B.json`. Equal cut count and equal length prove nothing.
- A locked edit that uses a missing, unselected or non-PASS take fails `validate`.
- `finish_profile` values are `candidate` until tested and approved by the owner. An unknown value is never recorded as `approved`; `validate` rejects it.

Details: `references/decisions-and-statuses.md` (five decisions, seven statuses, coordinator and worker, legacy import), `references/stale-table.md` (what becomes STALE when something changes), `references/paid-requests.md` (the paid request procedure).

## Paid requests

Follow `references/paid-requests.md` exactly. The tool keeps `state/requests.csv`:

```
state_check.py request <project> reserve --clip SC01-SH003-C02 --service higgsfield --estimate 19 --unit credits --key <hash of model+mode+prompt+input hashes> --agent <you>
state_check.py request <project> set <ATTEMPT_ID> SUBMITTING --agent <you>      # save BEFORE sending
state_check.py request <project> set <ATTEMPT_ID> SUBMITTED --job <id> --agent <you>
state_check.py request <project> set <ATTEMPT_ID> DONE|FAILED_SERVICE --agent <you>
state_check.py request <project> set <ATTEMPT_ID> SETTLED --actual <amount from the account history> --agent <you>
```

- A request left in `SUBMITTING` when a session died is read as `UNKNOWN`. While a clip has an open or `UNKNOWN` request, `reserve` for that clip is refused. Nothing is ever re-sent automatically.
- `UNKNOWN` is resolved in one of two ways only: the job is found in the service's own history (`set ... SUBMITTED --job <id>`), or the owner says it never arrived (`set ... NOT_RECEIVED --owner-approved`). Then a new attempt is a new intent and a new spending decision.
- The same `request_key` is refused a second time unless the owner approved a repeat (`--owner-approved-resend`).
- This lowers the chance of paying twice. It does not guarantee "exactly once": none of the services gives a documented idempotency key.

## What was tested

On 2026-12-12 the tool was run on synthetic data only: exclusive lock with two agents racing, refusal of a stale `rev`, rejection of a locked edit with a missing take, detection of a one-frame slip in the second use of a repeated take, hash mismatch of a changed media file, blocking of a new request while one is `UNKNOWN`, rejection of an approved-but-unknown `finish_profile`. It has not yet carried a real film. Projects above about 300 shots, or truly parallel writers, need a database instead of JSON files.

## Never

- Never write state while another agent holds the lock.
- Never delete `events.jsonl`, `state/backup/` or media.
- Never store passwords, API keys or tokens in any state file.
- Never mark something PASS because a file exists; PASS needs a review with evidence.
