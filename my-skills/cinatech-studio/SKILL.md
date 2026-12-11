---
name: cinatech-studio
description: "Entry hub of the CinaTech AI-filmmaking system. Open it first for any request to make a whole AI film, series or short drama from idea to release, at the start of every session on a CinaTech project, and whenever the owner says \"continue\" / «ادامه بده». It reads project state, takes the coordinator lock, verifies hashes, shows open work and picks the next cinatech hub (first one is cinatech-development). Triggers: سیناتک، فیلم با هوش مصنوعی، ساخت فیلم از ایده تا انتشار، ادامهٔ پروژهٔ فیلم، ادامه بده، سریال با هوش مصنوعی."
---

# ورودی سیناتک — cinatech-studio

Answer the owner in Persian. Keep technical names, file names and statuses in English.

This hub recognises the project, restores its state, shows the open work queue and proposes which hub to open next. It talks to the owner and routes; it does no specialist work. It runs once at the start of every session and every time the owner says «ادامه بده».

## Not this hub's job

- Any specialist work (writing, routing, images, video, sound, edit). Open the hub that owns it.
- Issuing `PASS` for any output.
- Granting permission to spend, to send data to an external service, or to publish. Only the owner gives these.
- Reading or writing state by hand. `cinatech-state` does that; this hub decides, `cinatech-state` only reads and writes.

## Before you start

- Open `filmguard` and keep it active (its clause 0: entry at any stage).
- Open `cinatech-state` (read `~/.claude/skills/cinatech-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub: a project folder, or a new request. Optional: `گزارش‌ها/پرونده_پروژه.md`, `HANDOFF.md`. If there is no project folder, ask the owner where to create it; do not create it in a scratch or home folder on your own.
- Codex reads skills from `~\.claude\skills\`. Same-named skills under `~\.agents\skills\` are unrelated to CinaTech; never open them instead.

State tool: `python ~/.claude/skills/cinatech-state/scripts/state_check.py <command> <project_dir> ...`

Local tools: `~/.claude/cinatech_tools.json` lists where FFmpeg, Real-ESRGAN, Blender and DaVinci Resolve are on this computer. It is written by `python tools/setup_tools.py --install` in the skill package (free tools only; Blender and Resolve are installed by the owner). If the file is missing or a tool a hub needs shows `MISSING`, tell the owner that command; do not install by another route.

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 0 | New project only: create the state skeleton with `state_check.py init <project_dir> --id <SHORT_ID> --title "..." --agent <you>` | `cinatech-state` | No `state/project_state.json` in the folder | `state/project_state.json`, empty ledgers |
| 1 | Read `state/project_state.json`, `HANDOFF.md` and `گزارش‌ها/پرونده_پروژه.md` | `cinatech-state` | Always | Summary in your head, not in chat |
| 2 | Take the coordinator lock: `state_check.py lock <project_dir> acquire --agent <you>` (first `lock <project_dir> status`) | `cinatech-state` | Always | `state/COORDINATOR.lock` or a refusal |
| 3 | Verify structure and hashes of key files: `state_check.py validate <project_dir>` | `cinatech-state`, `filmguard` | Always | Validation result |
| 4 | Reconcile paid requests left `SUBMITTING` / `UNKNOWN` | `cinatech-state` (its `references/paid-requests.md`) | Any such row in `state/requests.csv` | Each one resolved or put to the owner |
| 5 | Show the queue: `BLOCKED`, `UNVERIFIED`, `STALE`, then planned work | internal method | Always | Queue in chat (Persian) |
| 6 | Propose the next hub from the Route map and wait for the owner | internal method | Always | Next-work list in chat, `HANDOFF.md` |

Internal method, step by step:

1. **Read state.** Read only the project summary (`project_state.json`, `state/shots.csv`), never every `shot.json`. If the journal `پرونده_پروژه.md` exists, continue from it; do not start over.
2. **Lock.** The lock is created exclusively by the tool. If a lock already exists, write nothing, tell the owner who holds it and since when, and ask. A lock never expires by itself; only the owner releases it. If the owner makes you a worker, write only in your handoff folder.
3. **Validate.** `validate` checks JSON shape, unique IDs, file presence and hashes of selected files. A locked edit that points to a missing, rejected or unselected take is refused. If the state file is corrupt: propose the last healthy copy from `state/backup/` to the owner and open no hub until it is settled.
4. **UNKNOWN requests.** Resubmission is blocked and the reservation is not released. Read the generation and transaction history of the same account for a job with the same time, model and inputs. Found: record its `job_id` and continue tracking. Not found: report to the owner; only the owner may say "it never arrived, send again", and that is a new `intent_id` and a new decision 4. This reconciliation path is UNVERIFIED for Higgsfield (tools seen, never exercised) and UNVERIFIED for Vivix and ElevenLabs; say so when you report.
5. **Queue.** List in this order: `BLOCKED` (say who must supply the missing input or permission), `UNVERIFIED` (needs review, neither continue nor reject), `STALE` (review first; rebuild only if the review fails and the owner allows; rules in `~/.claude/skills/cinatech-state/references/stale-table.md`), then planned items.
6. **Resume after a break or months.** Also check: expiry dates in `state/rights.csv`, and the age of `02_route/capabilities_*.csv`. More than 30 days old only triggers a capability re-read in `cinatech-route`; it invalidates nothing by itself. Before any spend, capability and price of that exact route are read again.
7. **Propose.** Name one next hub and entry, the reason, and what the owner must decide first. Open it only after the owner agrees. Open one hub at a time.

## Route map

Run order of the 12 working hubs. `||` = parallel. A hub starts at the first sub-step whose input is missing.

| # | Hub : entry | When | Needs | Owner sign-off | Next |
|---|---|---|---|---|---|
| 1 | `cinatech-development` | Project start, or any script change | Idea or existing text | Script and shot-list lock (Gate A) | `cinatech-route` : feasibility |
| 2 | `cinatech-route` : feasibility | After the shot list | Shot list, `master_spec.md`, budget cap | Candidate routes, audio strategy, export fit | assets `||` voice `||` previs:layout |
| 3 | `cinatech-assets` | Once, and on revision | Script lock | Asset lock | `cinatech-previs` : board |
| 3 | `cinatech-voice` (conditional) | Film has speech | Script lock | Line lock | `cinatech-previs` : board |
| 3 | `cinatech-previs` : layout (conditional) | Locked set (before plates) or complex staging | Feasibility result | — | `cinatech-previs` : board |
| 4 | `cinatech-previs` : board | Assets at least in draft | Draft assets (stand-ins allowed) | Creative approval of animatic | `cinatech-route` : pilot or final |
| 5 | `cinatech-route` : pilot (conditional) | After animatic approval | Candidates, locked assets of that scene, line take, board frame | Pilot scope and cap; decisions 3 and 4 per clip | `cinatech-route` : final |
| 6 | `cinatech-route` : final | After pilot or equivalent evidence | Approved animatic + pilot result | Per-shot plan and budget | `cinatech-image` |
| 7 | `cinatech-image` | Per clip | Route plan; Gate B before each clip | — | previs:match or `cinatech-video` |
| 8 | `cinatech-previs` : match (conditional) | Route needs a motion reference video | Start frame, layout | — | `cinatech-video` |
| 9 | `cinatech-video` | Per clip | Frame `PASS`; in continuous motion the selected take of the previous clip | Take selection (Gate C) | next clip via image, or `cinatech-post` : edit |
| 10 | `cinatech-post` : edit | All clips have a selected take | Selected takes | Picture lock (Gate D) | post:finish `||` `cinatech-sound` |
| 11 | `cinatech-post` : finish | After picture lock | Picture lock, `finish_profile` | Artistic colour choice | `cinatech-post` : master |
| 11 | `cinatech-sound` | After picture lock | Picture lock | Sound lock | `cinatech-post` : master |
| 12 | `cinatech-post` : master | Finish and sound both locked | Final picture + mix on one `edit_rev` | — | `cinatech-qc` |
| 13 | `cinatech-qc` | Once, and after every fix | Candidate master with hash | Master approved, full viewing | `cinatech-export` |
| 14 | `cinatech-export` | Per destination | Approved master | — | `cinatech-release` |
| 15 | `cinatech-release` | Once | Destination versions, rights closed | Publish permission (decision 5) | archive, retrospective |

Return paths: FAIL at image/video goes back to the same clip only (new permission). FAIL at post:edit goes to image or video for that shot. FAIL at qc goes to the hub that owns the failed item. A script change goes to `cinatech-development`, then STALE propagation. A cover or stills request from export goes back to `cinatech-image`. `cinatech-state` is a shared service, not a hub.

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

Whatever the queue shows. For a new project: `cinatech-development`.

## Cost and context

No cost. Read summaries only (`project_state.json`, `shots.csv`, `HANDOFF.md`), not every `shot.json`. Reports for the owner are Word (.docx) in `گزارش‌ها`; JSON, CSV and `HANDOFF.md` are tools, not reports.
