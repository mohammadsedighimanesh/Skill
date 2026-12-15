# Continuity, versions and the STALE table

Reference for the coordinator and every CinaTech hub. Use it whenever an accepted input changes.

## Meaning

- `STALE` = one of the inputs of an accepted item changed after acceptance.
- **Review** = looking again, at no cost.
- **Regeneration** = only when the review rejects the item **and** the owner gives permission (a new decision 4 through `paid-requests.md` if it costs money).
- `STALE` never triggers automatic regeneration and never deletes anything. Accepted outputs are never overwritten; a new version gets a new number, and the previous version stays.
- `STALE` is tied to identity by ID **and** hash. A file name is not identity.
- Only the coordinator marks items `STALE`, through `state_check.py write`. A hub that notices a change reports it.

## Main table

| Change | What becomes `STALE` (review) | What probably needs regeneration |
|---|---|---|
| Text of a dialogue line | Voice take of that `LINE`, shot duration, animatic, subtitles, mix of that range, teaser if it contains the line | The voice take. The clip only if the mouth of that speaker is visible in that range, and then lip correction is tried first. |
| Voice take (same text) | Timing of the line, lip sync of that range, mix | Lip sync of that range. |
| Character, costume, location or prop | Only consumers of the **replaced version**: frames, clips, plates, Element mapping. The previous version stays. | Frames and clips in which the difference is visible. |
| Start frame | Takes of that clip, and the real frame chain after it until the dependency is cut | That clip. Later clips only if their joining frame changes. |
| End frame | Takes of that clip; the start frame of the next clip if it was made from it | That clip. |
| Selected take | Every usage of it in `edit.json`, both boundaries of every usage, start frame of the next clip, lip sync, effects, colour, sound in that range, the cover if taken from it, the master | If the last used frame has the same hash, the next clip need not be regenerated. |
| Model or mode | Plan and estimate of clips not yet made. An approved clip is not touched. | Nothing. In continuous motion one test join is required. |
| Shot duration | Animatic, edit, sound, subtitles | The clip only if something longer than the existing take is needed. |
| Edit order | The neighbour pairs that changed (compare the pair list before and after), mix, subtitles | Nothing, unless a new join is rejected. |
| Shot removed | The new pair of the two neighbours, mix. The shot becomes `RETIRED`. | Nothing. |
| Shot moved | All new pairs. Example: in A B C D E, if B moves after D, the three pairs AC, DB and BE are reviewed. | Nothing, unless a join is rejected. |
| Music or mix | Master, all exports, teaser, cue sheet | Master and exports (local render). |
| Destination specification (for example horizontal to vertical) | `master_spec.md`, export fit, framing of all shots | If new framing is needed, return to `route:feasibility`. Cropping from the horizontal master is evaluated first. |
| Expiry or revocation of a licence or consent | Every asset and output linked to that `rights.csv` row; publishing becomes `BLOCKED` | Replacement of that asset, then the chain of the "character" row. |

## Finishing additions (Resolve, upscaling, finishing contract)

| Change | What becomes `STALE` (review) | Note |
|---|---|---|
| `edit.json` changed after it was imported into Resolve | The Resolve timeline (and anything rendered from it) | Re-import or re-compare with the seven-field check before any render is used. |
| Parent take changed (new version or different hash) | Its upscaled derivative | An upscaled file never replaces the take. It is a derived asset with its own hash and the parent hash. |
| Any parameter of `finish_profile` changed (finishing path, upscale tool, model, factor, scope, handles, exchange format, input colour) | Every derived asset that consumed that parameter | The owner approves `finish_profile`; a change needs a new approval. |
| New `edit_rev` recorded (including one confirmed from a Resolve candidate) | Sound, subtitles, upscaled ranges and master, **per changed usage only** | Unchanged usages (same seven fields for the same `edit_id`) stay as they are. |

How to find the changed usages: `python ~/.claude/skills/cinatech-tool-state/scripts/state_check.py edit-diff <project_dir> ...` compares two edit revisions per `edit_id` on seven fields: take, hash, track, source range, record range, source frame rate, `time_map`. Equal cut count and equal total length do not prove equality: a one-frame slip keeps the length and changes the picture. Byte equality of two timeline files is not a criterion either.

Cut authority: after import into Resolve for finishing, the cut is not changed in Resolve. If it was, the exported Resolve timeline is only a candidate: it is compared with the current `edit.json` on the basis of `base_rev`, the differences are shown to the owner, and until the owner confirms, the master is `BLOCKED`. Only after confirmation is a new `edit_rev` recorded and the row above applied.

## Series continuity

`state/world_state.json` holds, for each episode: the parent episode, the version of every asset at the end of the episode, the state of every character (costume, injury, carried object), changed locations, and the tag `WIP` or `CANON`.

- After picture lock: `WIP` is recorded so the next episode can start.
- At the end of `cinatech-11-export` (step 9, after the clean-up): it becomes `CANON`.
- Any later change in an earlier episode makes the consumers of that same fact in the next episode `STALE`.

## Procedure when something changes

1. Identify the change and the exact version or hash that was replaced.
2. Read the row(s) above; list the consumers from `shot.json`, `edit.json` and the asset records. Stop following the chain where the dependency is cut (same hash on the joining frame, or no usage).
3. The coordinator marks those items `STALE` and records the reason in `events.jsonl`.
4. The owning hub reviews each item at no cost (the reviewer is not the maker). Result: `PASS` again, or `FAIL`.
5. Only for `FAIL`: ask the owner for permission to regenerate. Paid work follows `paid-requests.md`.
6. A `STALE` item blocks what depends on it: a `STALE` master may not be exported or published until it is reviewed.
