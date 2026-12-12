---
name: cinatech-06-image
description: "سیناتک، مرحلهٔ ۶ از ۱۲: قاب‌های هر کلیپ. CinaTech hub (image). Makes the consumable frames of each clip - start, end, bridge - plus locked-set clean plates and promotional stills, through one images_manifest.csv that yields a Word order sheet for the owner and a Codex handoff folder; every frame passes FilmGuard Gate C with an independent reviewer. Open per clip after cinatech-02-route (final) or a pilot permit; followed by cinatech-05-previs (match) or cinatech-07-video. Triggers - قاب شروع، قاب پایان، قاب پل، بستهٔ تصویر، سفارش تصویر، پلیت، تحویل Codex، پوستر."
---

# تصویر — cinatech-06-image

Answer the owner in Persian. Keep skill names, file names, IDs and statuses in English.

This hub says "these are exactly the pixels that go to the video model". Per clip it orders, receives and reviews only the frames the chosen mode needs, and records each accepted frame with path, hash, version and source. It also makes the clean plates of a locked set and, on request of `cinatech-11-export` or `cinatech-12-release`, promotional stills.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۶ از ۱۲: قاب‌های هر کلیپ** | قبلی: ۵ استوری‌برد و چیدمان Blender | بعدی: ۷ ساخت ویدیو

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Character, costume, location design and reference sheets: `cinatech-03-assets`.
- Changing the shot plan, the model or the mode: `cinatech-02-route`.
- Generating or reviewing video; extracting the last frame of a take: `cinatech-07-video`.
- Cameras, layout, storyboard: `cinatech-05-previs`.
- Upscaling approved frames. See the upscale rule below.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub:
  - `route` of the clip from `cinatech-02-route` entry `final`, or the temporary pilot permit (at most 3 clips). Missing: go to `cinatech-02-route`; do not choose a mode here.
  - Locked assets with version and hash. Missing or STALE: go to `cinatech-03-assets`.
  - The board frame and its prompt from `cinatech-05-previs` entry `board`. Missing: go to `cinatech-05-previs`.
  - Locked set only: cameras (`matrix_world`, `lens`) from previs `layout`. Missing: no plate may be made.
  - Continuous chain only: the selected take of the previous clip and its real last frame from `cinatech-07-video`. Missing: this clip is BLOCKED.

## Rules of this hub

1. Only needed inputs. Make only the frames the chosen mode requires. In a reference-driven or continuation mode an end frame is not mandatory; do not order it "just in case".
2. Continuous chain. Inside one continuous move, the start frame of the next clip is the real last frame of the selected take of the previous clip, extracted by `cinatech-07-video` from the original take and identified by take ID, frame number and hash (source `last_frame_of:SC01-SH003-C01-T02`). Never an upscaled, retouched or regenerated copy. This holds until the next cut.
3. Upscale. Upscaling an image is allowed only before its approval, and the upscaled frame is reviewed again from zero as a new version. The frame sent to the video model is the approved file itself, byte for byte (same hash).
4. Review does not transfer. A PASS on an image says nothing about the video made from it. Gate C is run again on the clip in `cinatech-07-video`; never copy an image verdict into a take.
5. Board prompt is the base. Only technical changes are made to it, and each change is versioned.

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| 1 | Order list from the shot plan: which frames this clip's mode needs, with source | internal method A | always | rows in `images_manifest.csv` |
| 2 | Prompt per frame, from the board prompt | `cinematic-image-prompting` | frame source is `generated` | English prompt in the manifest, versioned |
| 3 | Image package: Word order sheet and handoff folder | internal method B | at least one row to generate | `image_order_vNN.docx`, `HANDOFF_IMG_YYYY-MM-DD_NN/` |
| 4 | Generation of the approved rows | the worker or tool named in the manifest | decisions 3 and 4 for these rows; FilmGuard Gate B before each clip's production | `out/output_vN.png` |
| 5 | Acceptance of every frame | `frame-continuity-review` | always; reviewer is not the maker | PASS / FAIL / UNVERIFIED with evidence, acceptance report per frame |
| 6 | Promotion of accepted files to the shot folder | internal method C | frame is PASS | `shots/SC01-SH003/C01/frames/start_v1.png` etc. |

### Internal method A — order list

1. Read the clip's `route` (model, interface, mode) from its `shot.json`.
2. From the mode list the required inputs: start only; start and end; references only; continuation.
3. For each required frame set the source: `generated`, `storyboard_promoted`, or `last_frame_of:<take id>`.
4. `last_frame_of`: no order row for generation; take the file `cinatech-07-video` extracted, verify take ID, frame number and hash, and go straight to step 5 (the review still runs).
5. `storyboard_promoted`: allowed if the board frame matches in dimensions, identity and geometry; it still needs Gate C in step 5, and then the same file becomes the consumable frame.
6. Write the remaining rows into `images_manifest.csv` with exact output dimensions of the video input.

### Internal method B — image package ("one list, two deliveries")

The same `images_manifest.csv` produces both deliveries; the coordinator owns the original. Columns: image id, ordering hub, purpose, Persian description, English prompt, references with hash, dimensions and aspect ratio, acceptance criteria, suggested tool, estimated cost, status, version, output hash.

1. Delivery for the owner: `<hub>/image_order_vNN.docx` — one section per image with the same columns and thumbnails of the references. The owner approves which rows are ordered.
2. Delivery for Codex (approved rows only):
   ```
   HANDOFF_IMG_YYYY-MM-DD_NN/
     AGENTS.md              rules for the worker (English)
     00_INDEX.md            table: folder, image id, purpose, status
     images_manifest.csv    the shared list (copy; coordinator owns the original)
     NN_<image-id>/
       prompt.txt           full English prompt
       ACCEPT.md            acceptance criteria (Persian)
       ref_01_<name>.png    reference images
       out/                 output_v1.png, output_v2.png ... never overwritten
     REPORT_codex.md        what was made, what is uncertain, self-check result
   ```
   In the owner's existing template three files carry Persian names (`۰۰ فهرست`, `پذیرش.md`, `گزارش_codex.md`); keep those names where the project already uses them.
3. `AGENTS.md` rules: nothing outside this folder is changed; output exactly at the requested dimensions; every version is a new file; self-check against `ACCEPT.md`; write the report file. General folder rules: `~/.claude/skills/blender-higgsfield-film/references/codex-handoff-folder.md`.
4. Locked set only, added to the package: "the plate's pixels are the final canvas; only the character, the hand-held object and the light change" (`~/.claude/skills/locked-set-studio/references/codex-AGENTS-template.md`), folders `PLATES/`, `BLENDER/`, `BIBLE/objects.md`, and the self-check of section C of `locked-set-keyframes` (zero-pixel shift of the room).
5. Return: the coordinator reviews each output independently, records the result in the original manifest and in `shot.json`, and writes the exact defect for the next version in that image's folder. The worker's self-check is input, not a verdict.

These folder files are working tools; the "Word only" rule covers what the owner reads (the order sheet and the result report).

### Internal method C — promotion to the shot folder

1. Copy the PASS file unchanged to `shots/SC01-SH003/C01/frames/` as `start_vN.png`, `end_vN.png` or `bridge_vN.png`. No resize, no re-encode, no upscale.
2. Compute the hash (`state_check.py hash`); it must equal the hash of the reviewed file.
3. Ask the coordinator to record path, hash, version, source and review evidence.

## Conditional skills

| Skill | Open only when |
|---|---|
| `locked-set-keyframes` | locked set: one clean plate per framing and keys painted on the plate |
| `higgsfield-image-shots` | a reference for shot size is needed |
| `higgsfield-gpt-image-2` | that model is the tool; for its prompt format |
| `higgsfield-generate` | generation is executed in Higgsfield |

## Ask the owner

- Which rows of the order sheet may be ordered (decisions 3 and 4).
- Artistic choice between acceptable versions of a frame.
- For a promotional still: text, destination and size, if the requesting hub did not give them.

## Never ask

Anything already in state: the clip's mode and model, output dimensions, asset versions, the board prompt, budget ceiling.

## Outputs

- `shots/SC01-SH003/C01/frames/start_v1.png`, `end_v1.png` (and bridge frames), with an acceptance report per frame
- `images_manifest.csv`, `<hub>/image_order_vNN.docx`, `HANDOFF_IMG_YYYY-MM-DD_NN/`
- Locked set: one clean plate per framing. Promotional stills, poster, thumbnail on request of `cinatech-11-export` or `cinatech-12-release`.

## What to record in state

Through the coordinator, using `state_check.py write` — never by editing `state/` files directly from the hub:

- per frame: path, hash, version, source (`generated`, `storyboard_promoted`, `last_frame_of`), review evidence and reviewer;
- the asset versions and reference hashes the frame consumed;
- the paid request record of each generation (`intent_id`, estimate, result);
- manifest status per image.

## Acceptance

FilmGuard Gate B before the production of each clip; FilmGuard Gate C for every frame, by a reviewer independent of the maker:

- identity of each character against the locked asset version; costume; location;
- exact output dimensions of the video input (pixel count, aspect ratio);
- no extra element, no extra person or limb, no stray text; correct screen direction;
- locked set: room pixels unchanged against the plate; same matrix and lens for all keys of one framing;
- `last_frame_of`: hash and frame number equal the record of the selected take;
- promotional stills: additionally a legibility check of the text.

## Owner decisions

- (1) Technical result: the independent reviewer, bound to the file hash.
- (2) Artistic choice: the owner, between versions that passed.
- (3) Permission to send to an external service: needed for every generation outside this machine — also when Codex generates on its own subscription at no credit cost.
- (4) Permission to spend: per request, after an estimate.
- (5) Permission to publish: not here (a poster is published by `cinatech-12-release`).

One decision never implies another. A PASS frame is not permission to generate its video.

## On FAIL / UNVERIFIED / BLOCKED

- FAIL: write the exact defect in that image's folder. The next version needs a new permission; it is a new file with a new number. The failure stays inside this clip. No automatic paid retry.
- UNVERIFIED: evidence is insufficient (no independent reviewer, dimensions not measured, upscaled copy not re-reviewed). The frame does not go to video.
- BLOCKED: previous clip has no selected take, asset not locked, permission missing. Name the hub that supplies it.
- An UNKNOWN paid request blocks resubmission until the owner decides (`~/.claude/skills/cinatech-tool-state/references/paid-requests.md`).
- A changed start or end frame after acceptance makes the takes of that clip and the real frame chain after it STALE (`~/.claude/skills/cinatech-tool-state/references/stale-table.md`). Review first; regenerate only if the review fails and the owner allows.

## N/A cases

- End frame: N/A in reference-driven or continuation modes. Clean plate: N/A outside a locked set.
- A clip whose start frame is `last_frame_of` needs no generation; steps 2-4 are N/A, step 5 still runs.

## Next hub

`cinatech-05-previs` entry `match` (only for a complex camera or body move), otherwise `cinatech-07-video` for the same clip. Cover and still requests come back here from `cinatech-11-export`.

## Cost and context

- Show an estimate before every paid request and follow `~/.claude/skills/cinatech-tool-state/references/paid-requests.md`. Codex on its own subscription costs no credits but still needs decision 3.
- Capabilities and prices are per interface; anything not tested on this project stays UNVERIFIED.
- Work one clip at a time: read that clip's `shot.json` and its assets only. Owner reports are Word only, in `گزارش‌ها`.
