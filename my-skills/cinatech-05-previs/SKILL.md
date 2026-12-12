---
name: cinatech-05-previs
description: "سیناتک، مرحلهٔ ۵ از ۱۲: استوری‌برد و چیدمان Blender. CinaTech hub (previsualization). Designs every shot before money is spent - 3D layout and cameras in Blender, storyboard, animatic, and camera matching to an approved start frame. Three entries - layout (after cinatech-02-route feasibility, conditional), board (after cinatech-03-assets and cinatech-04-voice), match (after a PASS start frame from cinatech-06-image, conditional). Followed by cinatech-02-route (pilot or final), or cinatech-07-video after match. Triggers - پیش‌نمایش، چیدمان، استوری‌برد، انیماتیک، تطبیق دوربین، پریویز، اتاق ثابت، بلندر."
---

# پیش‌نمایش — cinatech-05-previs

Answer the owner in Persian. Keep skill names, file names, IDs and statuses in English.

This hub says "where everyone stands in this shot and where the camera is". It owns scene geometry, cameras and their matrices, layout renders, storyboard drafts, the animatic and the motion reference video. It spends nothing: its purpose is to find problems before a frame or a clip is paid for.

## Stage line (always show first)

Begin the first reply of this hub, and every report, with this one line in Persian, filling in the entry name when the hub has entries:

> **سیناتک، مرحلهٔ ۵ از ۱۲: استوری‌برد و چیدمان Blender** | قبلی: ۴ گفتار | بعدی: ۶ قاب‌های هر کلیپ

Add ✓ after the previous stage only if state records its acceptance. The number is the order of first use; if the real next hub differs (see "Next hub" below), write the real one.

## Not this hub's job

- Consumable frames (start, end, bridge) and clean room plates: `cinatech-06-image` (made on this hub's cameras).
- Ordering or generating video: `cinatech-07-video`.
- Character, costume, location design: `cinatech-03-assets`.
- Per-shot model and mode plan: `cinatech-02-route`.
- Final edit, colour, upscale in DaVinci Resolve: `cinatech-08-post`.

## Before you start

- Open `filmguard` and keep it active.
- Open `cinatech-tool-state` (read `~/.claude/skills/cinatech-tool-state/SKILL.md`; Codex uses the same path) and run its "session start" procedure: lock, `validate`, read `state/project_state.json`. If you are not the coordinator, you are a worker: write only inside your own handoff folder and report.
- Prerequisites of this hub, per entry:
  - `layout`: locked shot list and output of `cinatech-02-route` entry `feasibility`. Missing: `cinatech-01-development` or `cinatech-02-route`.
  - `board`: assets at least in draft (stand-ins are allowed) from `cinatech-03-assets`; locked or guide voice takes from `cinatech-04-voice` unless the film is silent. Missing: open that hub; do not invent a look or a line reading.
  - `match`: a start frame with PASS at Gate C from `cinatech-06-image`. Missing or not PASS: stop; do not match a camera to an unapproved frame.
- Blender tool check: Blender is used through the Blender MCP if it is connected. Its connection is UNVERIFIED until you have tried it in this session with a read-only call. If it fails, report BLOCKED for `layout` / `match` and say so; do not claim a layout exists.

## Entries

| Entry | When | Conditional? | Result |
|---|---|---|---|
| `layout` | after `route:feasibility`, in parallel with assets and voice; for a locked set BEFORE any plate | yes | `.blend`, layout renders, `matrix_world` and `lens` of every camera |
| `board` | after assets and voice | never N/A | board frame per shot, `animatic_vNN.mp4`, owner's creative approval |
| `match` | per clip, after the start frame is PASS | yes | motion reference video for that clip |

Decide per scene whether Blender pays off. It does for: a fixed set with more than a few clips; a move the model gets wrong without a guide; a crowded scene where positions matter. It does not for: a simple static shot; a face close-up; an exterior whose geometry costs more than two extra takes.

## Steps

| # | Step | Skill to open | Condition | Output |
|---|---|---|---|---|
| L1 | Locked room: room, one fixed camera per framing, object book | `locked-set-plan` | entry `layout`, fixed location with locked cameras | `05_previs/layout/*.blend`, camera table, object book |
| L2 | Other scene: simple proxy-geometry layout | internal method A; or `blender-higgsfield-film` (its stage 2 only) | entry `layout`, complex scene that is not a locked room | `.blend`, layout renders, `matrix_world` and `lens` per camera |
| B1 | Storyboard frame for every shot | `short-drama-storyboard` + `camera-framing` | entry `board` | `05_previs/board/SC01-SH003_draft.png` |
| B2 | Animatic | internal method B | board frames exist | `05_previs/animatic_vNN.mp4` |
| B3 | Creative approval of the animatic | — (owner) | B2 done | approval recorded against the file hash |
| M1 | Camera built from the final start frame; motion reference video | `blender-matched-previz` | entry `match`, complex camera or body move | `05_previs/match/SC01-SH003-C01_previz.mp4` |

### Internal method A — simple proxy-geometry layout (Blender)

1. Confirm the Blender MCP answers (read-only summary of the open file). Inspect before changing anything; never modify an existing scene destructively without the owner's yes.
2. Set scene units to metres and the project frame rate and output aspect ratio from `master_spec.md`.
3. Block the space with primitives at real scale: floor, walls, door and window openings, main furniture. No materials or detail.
4. Place one stand-in per character (a simple figure about 1.7 m, or as the bible says) at the marks the shot list gives; name objects by asset ID.
5. Add one camera per framing, named by shot ID. Set the lens from the shot list; frame the shot.
6. Read `matrix_world` and `lens` of every camera and save them in `05_previs/layout/cameras.csv`.
7. Render one layout still per camera (viewport or workbench quality is enough) into `05_previs/layout/`.
8. Save as a new `.blend` version; never overwrite an accepted file. Compute hashes.

### Internal method B — animatic

1. Collect one board frame per shot (several for a long move): a drawn draft, a layout render, or a promoted stand-in.
2. Take each shot's duration in frames from the shot list; do not round to seconds.
3. Lay the frames in shot-list order at those durations at the project frame rate.
4. Place the guide audio: locked or guide takes from `04_voice/` at their line positions. Silent film: no voice track.
5. Render locally to `05_previs/animatic_vNN.mp4` (FFmpeg; no cloud, no cost).
6. Check with `ffprobe`: total frames equals the sum of shot durations; frame rate matches. Write a shot/time table beside it.
7. Show the owner. Record timing changes as proposals for `cinatech-01-development`; do not edit the locked shot list here.

### Fusion note

Fusion (inside DaVinci Resolve) is only an optional alternative for a single simple shot: parallax of stills or a simple camera move, and only if the owner asks for it. It does not replace the `.blend` contract: a stable multi-shot set, real scale, rigged stand-ins and the `.blend` file that `locked-set-plan` and `blender-matched-previz` require do not come out of it. Do not open Resolve from this hub.

## Conditional skills

| Skill | Open only when |
|---|---|
| `seedance-storyboard-grid-to-video` | a multi-panel board sheet is wanted; use only its sheet-building part |
| `continuity-check` | a neighbouring shot exists and the join must be checked on the board |
| `blender-higgsfield-film` | a non-locked-room scene needs a layout; only its stage 2 |

## Ask the owner

- Whether a scene is worth a Blender layout (give the cost in time).
- Creative approval of the animatic; any timing change they want.
- Whether a bought (generated) board is wanted instead of layout renders or simple drawings.

## Never ask

Anything already in `state/project_state.json` or the shot list: frame rate, aspect ratio, shot durations, lens notes, routes, which scenes are locked sets.

## Outputs

- `05_previs/board/SC01-SH003_draft.png`
- `05_previs/animatic_vNN.mp4`
- `05_previs/layout/*.blend` (plus layout renders and the camera table)
- `05_previs/match/SC01-SH003-C01_previz.mp4`

Generated board images are ordered with the shared image package of the design ("one list, two deliveries": `images_manifest.csv` → `05_previs/image_order_vNN.docx` and a `HANDOFF_IMG_YYYY-MM-DD_NN/` folder), as written in `~/.claude/skills/cinatech-06-image/SKILL.md`.

## What to record in state

Through the coordinator, using `state_check.py write` — never by editing `state/` files directly from the hub:

- path and hash of each `.blend`, layout render, board frame, animatic version and previz video;
- per camera: shot or framing ID, `matrix_world`, `lens`;
- the owner's creative approval bound to the animatic hash;
- N/A decisions for `layout` and `match` with the reason;
- whether the Blender MCP connection was actually verified in this session.

## Acceptance

- `layout` (locked set): matrix and lens are identical for all keys of one framing; one fixed camera per framing. Reviewed by the coordinator.
- `board`: every shot has a frame; animatic timing equals the shot list, frame for frame.
- `match`: overlay of the first frame on the start frame; one mid-move contact point; the end of the move. If the generated frame has the wrong screen direction, do not match the camera to it — the frame is rejected and goes back to `cinatech-06-image`.
- The reviewer is not the maker of the file under review.
- The creative approval of the animatic does not replace FilmGuard Gate B, which is still run before the production of each clip.

## Owner decisions

- (1) Technical result: coordinator or independent reviewer, with evidence.
- (2) Artistic choice: the owner approves the animatic.
- (3) Permission to send to an external service: only if a board image is generated outside this machine.
- (4) Permission to spend: only for a paid generated board; Blender and local renders cost nothing.
- (5) Permission to publish: not used here.

One decision never implies another. An approved animatic is not permission to generate any frame or clip.

## On FAIL / UNVERIFIED / BLOCKED

- FAIL at `board`: redo that shot's frame or timing as a new version. A shot that cannot be staged goes back to `cinatech-01-development` with the reason.
- FAIL at `match`: fix the camera, or reject the start frame (wrong side, wrong geometry) back to `cinatech-06-image`.
- UNVERIFIED: scripts of `locked-set-studio/scripts` and the corrected `locked-set-*` paths have not been run and tested in the design review; treat their result as UNVERIFIED until checked on this project. The same holds for the Blender MCP connection.
- BLOCKED: Blender unavailable, start frame not PASS, assets or voice missing. Name the hub that supplies it.
- Changed shot duration, dialogue or asset after approval: the animatic becomes STALE (`~/.claude/skills/cinatech-tool-state/references/stale-table.md`); review first, rebuild only if the review fails.

## N/A cases

`layout` and `match` are N/A for a simple shot; record the reason per scene or clip. `board` is never N/A.

## Next hub

After `board`: `cinatech-02-route`, entry `pilot` (optional) or `final`. After `layout` alone: back to `board`. After `match`: `cinatech-07-video` for that clip.

## Cost and context

- No credits. Blender is free but slow; a board from layout renders or simple drawings is cheaper than a bought board.
- Read one scene's shots at a time; do not load every `shot.json`. Inspect a Blender scene progressively, not by dumping it.
- Owner reports are Word only, in `گزارش‌ها`; `.blend`, CSV and MP4 files are working files.
