# Decisions, statuses, shared rules, roles

Reference for every CinaTech hub. Use these words exactly.

## Five independent decisions

| Decision | Who | Tied to | Example |
|---|---|---|---|
| 1. Technical result | Reviewer agent, with evidence | File hash | The frame is `PASS`. |
| 2. Artistic choice | Owner | File hash | This take is selected. |
| 3. Permission to send to an external service | Owner | Service, data type, files | The actor's voice may go to ElevenLabs for transcription. |
| 4. Permission to spend | Owner | `intent_id`, estimated amount, ceiling | This clip may be made for 16 credits. |
| 5. Permission to publish | Owner | Output file hash and destination | This file may be published on YouTube. |

- None of them replaces another. A `PASS` is not a selection; a selection is not a permission to spend; an approved master is not a permission to publish.
- Free cloud work still needs decision 3.
- Decision 4 covers exactly one request each time.
- Decisions 1 and 2 are tied to a hash: a changed file under the same name carries no decision.

## Seven statuses

| Status | Meaning | What to do next |
|---|---|---|
| `PASS` | Reviewed with evidence and accepted. | Continue. |
| `FAIL` | Reviewed with evidence and rejected. The defect is specific. | Stop the dependent chain, report, get a new permission before trying again. |
| `UNVERIFIED` | Not enough evidence to judge. | Neither continue nor reject. A review is needed. |
| `N/A` | This activity does not apply to this route. The reason is recorded. | The hub is skipped. |
| `BLOCKED` | The activity is required but its input or permission is missing. | Name who must supply the input. |
| `STALE` | One of the inputs changed after acceptance. | Review. Regenerate only if the review rejects and the owner permits. |
| `RETIRED` | The ID is set aside for good. | It is never used again. |

No other status words are used. "Probably fine", "looks OK" and "done" are not statuses.

## Shared rules

1. `filmguard` is always active. Its gates are written with their full names: Gate A (screenplay), Gate B (before producing each clip), Gate C (frame and clip), Gate D (assembly).
2. In each sub-step, one or two skills are opened. The full list of a hub is read only to choose.
3. The hub's rule overrides the text of a skill. If a skill says "do not fetch a cost estimate", the hub fetches the estimate.
4. There is no automatic paid retry. After two quality rejections of one clip, the plan of that shot is redesigned (`video-qa` rule).
5. The capability of each model is recorded separately for each interface. A capability of one interface is never generalised to another.
6. Each hub puts its output in the project folder and asks the coordinator to record the status.
7. Reports for the owner are Word (.docx) only. Operational files (JSON, CSV, `prompt.txt`, `AGENTS.md`) are working tools and do not count as reports.
8. A hub never asks the owner again for something recorded in `project_state.json`.
9. An accepted output is never overwritten. A new version is saved under a new number.
10. Backup from day one: three copies, two kinds of media, one outside the machine.

## Roles: coordinator, worker, owner

| Role | Who | Allowed |
|---|---|---|
| Coordinator | Whichever agent the owner told "continue" in this session | The only writer of `state/`, `shot.json` and `edit.json` |
| Worker | The other agent | Writes only in its own handoff folder and reports |
| Owner | The human | The five decisions |

Rules:

1. At session start the coordinator creates `state/COORDINATOR.lock` with its name and the time, and removes it at the end. Creation must be **exclusive**: if the file already exists, creation fails and the agent has not taken the lock. `state_check.py lock` does this, so two agents cannot take the lock at the same time.
2. If the lock exists, the new agent writes nothing and asks the owner. The lock never expires by itself; only the owner releases it.
3. Every write raises the file's `rev` by one. If the `rev` on disk differs from the one that was read, the write stops.
4. Hubs do not write in `state/`. They put evidence of rights, consent and cost in their own folder, and the coordinator records it in `rights.csv` and the other state files. A worker puts its result in the handoff folder; the coordinator reviews and records it. The reviewer of an output is never the maker of that output.
5. Codex reads skills from `~\.claude\skills\`. Skills with the same name in `~\.agents\skills\` (for example `media-use`) have nothing to do with CinaTech and must not be opened in their place.

### Resuming after a pause or after months

`cinatech-00-studio` checks: format validity, hashes of selected files, `UNKNOWN` requests, expiry dates in `rights.csv`, and the age of `capabilities_*.csv`. Thirty days of age only triggers a re-read of capabilities. Before every spend, the capability and price of that exact route are read again regardless of age.

### Importing an old project

Two steps: first read and report the discrepancies to the owner, then record. The key of each record is built from the relative path and the hash, so importing twice does not create duplicate records.

| Old evidence | Destination | Condition |
|---|---|---|
| "Status" file with the `00_` prefix (`blender-higgsfield-film`) | History in `events.jsonl` | No current approval is issued unless it is tied to a specific file and hash. |
| "Settings" text file | A `route` candidate | Must be matched against today's capabilities. |
| `QA/REPORT.md` (`locked-set-studio`) | `inputs[].review` of that same image | Only if the image hash matches. Never into `takes`. |
| Generation Ledger (`higgsfield`) | `requests.csv` | Only the IDs and amounts that are really in the ledger. |
| An existing video file without a report | `takes` with `technical: UNVERIFIED` | An independent review is required. |
