---
name: cinatech-12-release
description: "سیناتک، مرحلهٔ ۱۲ از ۱۲: انتشار و بایگانی. CinaTech hub, release. First checks rights, destination and festival conditions and the owner's publish permission (decision 5) for each destination, then prepares text and calendar, records the publishing receipt, archives the project with a restore test of one scene, writes the retrospective (real cost versus estimate) and finalises world_state.json for series. Open it after cinatech-11-export has produced a tested export package. It is the last hub. Triggers - انتشار، منتشر کن، بایگانی، پس‌نگری، جشنواره، رسید انتشار، آرشیو پروژه"
---

# انتشار — cinatech-12-release

Answer the owner in Persian. Keep technical names, file names and statuses in English.

Purpose: get the tested export files to their destinations only with the owner's explicit permission per destination, prove what was published, archive the project so it can be restored, learn from real cost versus estimate, and hand over to the next episode. Manual publishing by the owner is the preferred way.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۱۲ از ۱۲: انتشار و بایگانی** | قبلی: ۱۱ نسخه‌های خروجی | بعدی: پایان پروژه

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Changing any export file or the master. A file that needs a change goes back to `cinatech-11-export` or `cinatech-10-qc`.
- Approving the master, or creating destination versions.
- Deciding to publish. Only the owner gives decision 5, once per destination and per file hash.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub and what to do when one is missing (do not improvise any of them):
  - A tested export package in `11_EXPORTS/` with a per-file check (dimensions, duration, loudness, size) and hashes. Missing: `cinatech-11-export`.
  - `master_approved` with hash in state. Missing: `cinatech-10-qc`.
  - `state/rights.csv` closed by QC, with no expired row. Missing or expired: `cinatech-10-qc`, then the hub that owns the asset.
  - Destination list in state. Missing: `cinatech-00-studio` asks the owner.

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 1 | Rights, destination and festival conditions, decision 5 | internal method A | always, before anything else | per-destination go / no-go table |
| 2 | Text and calendar | `social`, `copy-editing` | a public destination exists | captions, descriptions, posting calendar |
| 3 | Publish | internal method B | decision 5 given for that destination and that hash | published item |
| 4 | Receipt and address | internal method B | after each publish | row in `12_release/publish_log.csv` |
| 5 | Archive and restore test of one scene | internal method C | always | `12_release/archive_manifest.csv`, restore result |
| 6 | Retrospective | internal method D | always | `12_release/retrospective.docx` |
| 7 | Finalise `world_state.json` | internal method E | series only | episode marked `CANON` |

### Internal method A: conditions check and decision 5

1. For each destination, read its current conditions (format, length, premiere and exclusivity rules, AI-disclosure rule, music-licence territory). If you have not read the rule now, mark it `UNVERIFIED`; never state a rule from memory as fact.
2. Festival conditions are checked before any public showing: many festivals restrict earlier public release. If any festival is planned, list which public destinations would break its conditions and show the conflict to the owner before step 3.
3. For each file to publish, compute its hash (`state_check.py hash`) and compare with the hash tested by `cinatech-11-export`. Different hash: `BLOCKED`, back to `cinatech-11-export`.
4. Check each `rights.csv` row used by this film: territory and duration cover this destination, expiry date is in the future.
5. Ask the owner for decision 5 per destination, naming the file, its hash and the destination. A permission for one destination or one file does not cover another. `master_approved` is not decision 5.

### Internal method B: publishing and receipt

1. Preferred: the owner publishes by hand. Give the owner the exact file path, the text, the settings and the disclosure flags to set.
2. If the owner asks the agent to publish through a connected tool, that upload also needs decision 3 (which service, which data, which files) and, if the service charges, decision 4 through `~/.claude/skills/cinatech-tool-state/references/paid-requests.md` with an estimate first. Never sign in, enter credentials or accept terms on the owner's behalf.
3. After publishing, record one row in `12_release/publish_log.csv`: date and time, destination, address (URL or submission ID), file name, `sha256`, who published, decision 5 reference, disclosure flags set, receipt or screenshot path.
4. Confirm that the address really shows the item. If you cannot check, the row status is `UNVERIFIED`.

### Internal method C: archive and restore test

1. List what is archived: master, exports, `08_post/edit.json`, `state/`, every `shot.json`, selected takes, locked assets, sound stems and mix, rights evidence, reports, prompts. Write `12_release/archive_manifest.csv` with relative path, size, `sha256`, and storage location of each copy.
2. Target: three copies, on two kinds of media, one outside the machine. An off-machine cloud copy is an upload and needs decision 3 (and decision 4 if paid). Record the copies that really exist; do not write the target as if it were done.
3. Restore test: pick one scene. Copy its files from the archive copy (not from the working folder) into an empty folder, verify every hash against the manifest, and rebuild that scene's cut from `edit.json` locally. Compare frame count and hash or visual match with the same range of the master.
4. Record the result. A failed or skipped restore test means the archive is `UNVERIFIED` and the hub is not accepted.
5. Never delete working files as part of archiving. Deletion is a separate request from the owner.

### Internal method D: retrospective

1. From `state/cost.csv` and `state/requests.csv`: real cost per hub, per model and per usable second, against the estimate of `route:final`. Report differences as numbers, including failed attempts and unresolved `UNKNOWN` requests.
2. Accepted versus generated count per model; where quality rejections clustered; which checks caught late errors.
3. What to change next time: route, model, budget ceiling, order of work. Mark each lesson with its evidence.
4. Draft in Markdown in the scratch folder and convert to Word with `~/.claude/skills/cinatech-11-export/scripts/to_word.py`. Save `12_release/retrospective.docx`.

### Internal method E: finalise `world_state.json` (series)

1. Confirm the published episode equals the approved master (same hash chain).
2. Propose to the coordinator: parent episode, version of each asset at the end of the episode, state of each character (costume, injury, carried object), changed locations, and tag `WIP` changed to `CANON`.
3. Any later change to this episode makes consumers of that fact in the next episode `STALE`.

### Checklists where no skill exists

- Festival submission: conditions read and dated; premiere status; required format and subtitle files; fee (decision 4); submission ID recorded in `publish_log.csv`.
- Press kit: synopsis, stills (ordered from `cinatech-06-image` through `cinatech-11-export`, not made here), credits, AI-disclosure statement, contact chosen by the owner.
- Platform-native statistics: read by hand by the owner or from the platform page; record date and numbers in the retrospective. No automatic collection is assumed.

## Conditional skills

| Skill | Open only when |
|---|---|
| `launch` | the owner asks for a launch plan |
| `marketing-plan` | the owner asks for a marketing plan |
| `public-relations` | the owner asks for press outreach |
| `analytics` | the owner asks for measurement setup or analysis |

Open each only if that exact job is requested.

## Ask the owner

- Decision 5 for each destination and file hash.
- Whether the owner publishes by hand (preferred) or wants the agent to.
- Festival plans, if not in state.
- Where the off-machine archive copy lives.

## Never ask

Destinations, budget, approved master, rights rows and anything else already in `state/project_state.json`.

## Outputs

- `12_release/publish_log.csv`
- `12_release/archive_manifest.csv`
- `12_release/retrospective.docx`

## What to record in state

Through the coordinator, using `state_check.py write` (never by editing `state/` files directly from the hub):

- Each decision 5: destination, file hash, date.
- Each publish: address, hash, status.
- Archive locations and the restore-test result.
- Real cost totals against estimate.
- For series: `state/world_state.json` set to `CANON`.
- One line in `state/events.jsonl` and one entry in `گزارش‌ها/پرونده_پروژه.md`.

## Acceptance

No new FilmGuard gate is issued here; Gate D was passed on the master in `cinatech-10-qc` and must still hold for the same hash.

- Every published file has exactly the hash that was approved and tested.
- Every publish has a decision 5 recorded before it and a receipt after it.
- The restore test of one scene succeeded from an archive copy.
- `retrospective.docx` exists with real numbers.
- For series: `world_state.json` is `CANON`.

## Owner decisions

- (5) Permission to publish: required for every destination, tied to the output file hash and the destination.
- (3) Permission to send to an external service: required if the agent uploads anything (publishing tool, cloud archive).
- (4) Permission to spend: required for festival fees, paid promotion or paid storage.
- (1) Technical result: the hash and restore checks, by a reviewer who did not make the file.
- (2) Artistic choice: the release text the owner accepts.

One decision never implies another.

## On FAIL / UNVERIFIED / BLOCKED

- `FAIL` (wrong hash, failed restore, conditions broken): stop that destination, report with evidence, return to the owning hub. Other destinations continue only if unaffected.
- `UNVERIFIED` (rule not read, address not checked, restore not run): do not mark the hub accepted; say what is missing.
- `BLOCKED`: no decision 5, expired or revoked rights row, festival conflict undecided, export hash mismatch.
- Never unpublish or delete a published item without the owner's explicit request.

## N/A cases

- Step 2 is `N/A` for a private delivery with no public text.
- Step 7 is `N/A` for a single film.
- Festival and press-kit checklists are `N/A` when not planned.
- Steps 5 and 6 are never `N/A`.
- Record each `N/A` with its reason.

## Next hub

None; this is the last hub. For a series, the next episode starts at `cinatech-00-studio` and reads `world_state.json`. A cover or still request goes through `cinatech-11-export` to `cinatech-06-image`.

## Cost and context

Usually free and local. Possible costs: festival fees, paid storage, paid promotion, each with its own decision 4. Read `publish_log.csv`, `cost.csv`, `requests.csv`, `rights.csv` and the export report; do not load the `shot.json` files except for the restore-test scene.
