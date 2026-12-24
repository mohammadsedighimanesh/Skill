---
name: cinatech-tool-resolve
description: "سیناتک، ابزار کمکی: کار با DaVinci Resolve. CinaTech conditional specialist skill (not a hub) for DaVinci Resolve, used under cinatech-08-post. Covers readiness and edition detection, building a Resolve project from the finishing contract, importing media and the locked timeline with a frame-accurate seven-field check, Super Scale, base LUT, QC markers, render queue for the picture-only finish, and bringing a Resolve timeline back as an edit.json candidate. Called from cinatech-08-post (finish, finishing test, manual-cut edit) and cinatech-10-qc (markers). Everything is UNVERIFIED until the finishing test passes. Triggers - داوینچی ریزالو، ریزالو، اصلاح رنگ، سوپر اسکیل، تایم‌لاین ریزالو، رندر نهایی، گرید"
---

# داوینچی ریزالو — cinatech-tool-resolve

Answer the owner in Persian. Keep technical names, file names and statuses in English.

## Read this first: status of this skill

- **One real run exists (2026-12-24, one 12 s shot).** Read [references/finish-lessons.md](references/finish-lessons.md) before connecting; it lists the calls that worked and the silent failures. Everything not listed there has not been run: every other procedure, call and expected behaviour below comes from the vendor's local `README.md` and `DaVinciResolveScript.pyi`, not from execution. Everything is `UNVERIFIED` until the "finishing test" (below) passes. Never tell the owner a Resolve step "works"; say it is documented and untested.
- API calls may return `False` or an error status (free edition, insufficient hardware, missing Extras package), and the vendor documentation mentions partial application before an error. **After every change, re-read the real value** and compare it with what you intended. A `True` return is not evidence.
- Requirements for the live connection: Resolve must be running and fully loaded; Preferences > System > General > External scripting must be set to Local; per the vendor's product page, external scripting requires DaVinci Resolve Studio.
- The owner installs DaVinci Resolve by hand on each computer and says the licence is Studio (2026-12-12). This is not yet confirmed by the probe: run `scripts/resolve_probe.py` once Resolve is open and record the edition it reports. Until then treat Studio-only features as `UNVERIFIED`. `python tools/setup_tools.py` in the skill package reports whether Resolve and its scripting modules are found.
- Local references (read-only): `C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\README.md` and `DaVinciResolveScript.pyi` in the same folder.

## Purpose

Give Claude Code and Codex one small, fixed, reviewed set of Resolve operations for the Resolve finishing path (path B of `post:finish`): preparation and repetitive work by the agent, taste and final colour by the owner. This skill is not a hub: it decides no route, spends nothing, and records nothing in state itself.

## Who may call it and with what scope

Open it only from these places. Wave one and `cinatech-02-route` never open it; `cinatech-06-image` and `cinatech-07-video` never open it.

| Caller | When | Scope of that call |
|---|---|---|
| `cinatech-08-post`, finishing test | first time a finishing path is used | Step 0, then test projects only, with test names |
| `cinatech-08-post`, entry `finish` | `finish_profile.finishing_path` is `resolve` | Steps 0-5: create a derived project version, import, repetitive work, queue the render of that version |
| `cinatech-08-post`, entry `edit` | only when the owner cuts by hand in Resolve (`cut_authority: resolve`) | Step 0, import of selected takes, Step 6 |
| `cinatech-10-qc` | owner wants findings on the timeline | Step 0 (read) and markers only |

Each call is limited to its own job. Permission to import media is not permission to replace a grade. A QC call never changes settings, grades, clips or the render queue. Before `Step 0` you may run `scripts/resolve_probe.py` (read-only) from this skill folder, only when the caller's scope allows contact with Resolve and the owner has Resolve open.

## Connection methods

| # | Method | Use | Condition |
|---|---|---|---|
| 1 | Official Python scripting: `import DaVinciResolveScript`, then `scriptapp("Resolve")` | **Primary** | Resolve running; External scripting = Local; Studio per the product page |
| 2 | File exchange: the agent writes OpenTimelineIO, EDL or LUT files and the owner imports them from the Resolve menus | **Fallback**, and the safe way with the free edition | no live connection needed |
| 3 | Community MCP server `davinci-resolve-mcp` | **Not installed. Optional, later.** | only after a security review through `skill-manager`, compact server only. **Never its database-editing server.** |

Notes on method 1, from the local README (not executed): since 21.1 Resolve ships its own Python 3.14 in which `import DaVinciResolveScript` works without environment variables; with another Python, add `%PROGRAMDATA%\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules` to the module path. The import alone is not a connection: the app object must be obtained and may be `None`. A headless `-nogui` mode exists; do not use it unless the owner asks. The official script is not harmless by nature: only the operations in this skill are allowed.

## Free vs Studio

| Capability | Free | Studio | Source |
|---|---|---|---|
| Picture ceiling | UHD 3840x2160, up to 60 fps, 8-bit formats | up to 32K and 120 fps, 10-bit formats | product page |
| External scripting | listed under Studio on the product page | yes | product page |
| Super Scale | listed under Studio | yes | product page |
| Temporal and AI noise reduction, UltraNR | listed under Studio | yes | product page |
| Magic Mask, Speed Warp | under the Studio neural engine | yes | product page |
| Basic colour and editing tools | yes | yes | product page |
| Price | free | 295 USD | product page |

These numbers are not hard limits for every format; check each codec separately. With the free edition, path B runs by method 2 (file exchange plus the owner's manual work), and upscaling is one of: Resolve's ordinary resize, an approved external tool, or none. Buying Studio is the owner's decision; never recommend it as required.

## API calls used (names checked in the local `.pyi`, behaviour UNVERIFIED)

| Job | Call | Note |
|---|---|---|
| Edition, version | `Resolve.IsStudio()`, `Resolve.GetVersionString()` | record the result in `finish_profile.resolve`; unknown stays `UNKNOWN` |
| Import media | `MediaPool.ImportMedia` | compare returned items with the requested list; a shorter list means missing media |
| Import timeline | `MediaPool.ImportTimelineFromFile` | formats: AAF, EDL, XML, FCPXML, DRT, ADL, OTIO. Option `setProjectSettings` defaults to True and changes project settings: set it explicitly and re-read the settings afterwards |
| Build timeline from ranges | `MediaPool.CreateTimelineFromClips` with clipInfo `mediaPoolItem`, `startFrame`, `endFrame`, `recordFrame` | second way if file import is not exact. Whether `endFrame` is inclusive must be settled by a one-frame test first |
| Export timeline | `Timeline.Export` | AAF, EDL, DRT, OTIO, FCPXML 1.8 / 1.9 / 1.10. The export does not necessarily keep every imported property |
| Upscale | `MediaPoolItem.SetClipProperty('Super Scale', ...)` | 1 = off, 2-4 = factor ("2x Enhanced" takes extra sharpness and noise-reduction arguments). It is on the media pool item, so it affects every usage of that clip |
| Colour | `Graph.SetLUT`, `Graph.ApplyGradeFromDRX`, `TimelineItem.SetCDL` | node index starts at 1. `SetCDL` is on `TimelineItem`, not `Graph`. A DRX grade replaces the existing graph |
| Markers | `Timeline.AddMarker` | QC findings; put the finding ID in `customData` |
| Render | `Project.SetRenderSettings`, `Project.AddRenderJob` | queued does not mean finished; follow the job to its real end |

Reading back: use the matching getters (`GetClipProperty`, `GetLUT`, `GetCDL`, `GetMarkers`, `GetSettings`, `GetRenderJobStatus`). In this installed version the `.pyi` exposes `Project.GetSettings()` / `Timeline.GetSettings()` (dict); the single-key `GetSetting(name)` appears only in the README's older list. Not seen in the API: any call that moves colour wheels or curves directly. So agent colour work is limited to LUT, CDL values and ready grade files; fine colour is the owner's manual work. Do not use `Timeline.CreateSubtitlesFromAudio`, `CreateMagicMask` or `Stabilize` from this skill unless `cinatech-08-post` asks and the finishing test covered them (Persian subtitle quality is `UNVERIFIED`).

## Steps 0-6

Every step ends with: re-read what you changed, write the evidence file, return the call output (see "Output of every call").

### Step 0: readiness

1. Is Resolve running? If not, ask the owner to open it; do not start it yourself.
2. Connect; read `IsStudio()`, version string, current project, current timeline, current project library.
3. Confirm with the caller which project, timeline and library are the target. If the open project is not the target, stop and ask.
4. If the connection does not answer: switch to file exchange (method 2) and explain to the owner in plain Persian what they must import by hand. Do not retry in a loop and do not change preferences.

### Step 1: project

1. Create a new project with dimensions, frame rate and colour settings from `master_spec` and the approved `finish_profile`. Use a unique name with ASCII letters only, containing the `edit_rev`.
2. An existing project is never overwritten or re-used for a different `edit_rev`. If the name exists, pick a new version name.
3. Re-read the effective settings and compare every value with the contract. Any difference: stop.

### Step 2: import and frame-accurate check

1. Source is the locked `08_post/edit.json` only (`locked: true`). Record its `edit_rev`.
2. Before import, verify every take file exists and its `sha256` equals `take_sha256` in `edit.json`.
3. Import media, then the timeline file, with `setProjectSettings` set explicitly (False unless the caller says otherwise). Re-read the project settings; they must still equal Step 1.
4. Check for missing or offline media. Any missing item: stop.
5. Seven-field comparison for every `edit_id`: take, hash, track, source range, record range, source frame rate, `time_map`. Ranges are half-open; use the `timebase` and `timeline_start_f` of `edit.json`. Equal cut count and equal total length are not enough. Also look at the frame on both sides of each join.
6. Any difference means stop and `BLOCKED`. In the simple path only straight cuts are allowed; speed changes, transitions and multiple tracks are either supported with proof or refused with a reason.

### Step 3: repetitive work

1. Super Scale: only after Step 2 has passed, only if `finish_profile.upscale` names it and it is approved. It applies to the media pool item and therefore to every usage of that take. Never leave Super Scale and an external upscale both active on the same clip. Re-read the property.
2. Base LUT: before any grade change, record a backup version of the grade. Never apply a LUT or grade file twice: read the current LUT first and skip if it is already there.
3. Markers: one marker per finding, with the finding ID so that a repeated run does not create a second marker. A marker is a proposal, not a permission to change the master.

### Step 4: the owner's manual work

Shot-to-shot matching and the final look on the Color page are the owner's artistic choice (decision 2). Give the owner a short list of what to look at: skin tones, shots from different models next to each other, grain consistency, upscaled ranges, titles. Wait for the owner to say the look is final. Do not grade "to taste".

### Step 5: render

1. Queue a picture-only render (no audio) to a new destination path; never overwrite an existing file. Settings come from `master_spec`.
2. Record the job ID. Follow the job until it really finishes or fails; "queued" is not "done".
3. On resume, check the job status first so that the same version is not rendered twice. Record a partial file as partial; never present it as the finish.
4. Measure the output with `ffprobe` (dimensions, rate, frame count, bit depth, colour tags, no audio stream) and compute its `sha256`.

### Step 6: return (timeline back to `edit.json`)

1. An exported Resolve timeline is a **candidate**, never a new revision by itself.
2. Compare it semantically with the current `edit.json` on the basis of `base_rev` (seven fields per `edit_id`). Byte equality of two timeline files proves nothing; colour changes or renamed exchange files do not change the cut.
3. Any difference: master is `BLOCKED` until the owner sees the differences and confirms. Then the coordinator records a new `edit_rev`, and sound, subtitles, upscaled ranges and master become `STALE` per changed usage (`~/.claude/skills/cinatech-tool-state/references/stale-table.md`).
4. A candidate built on an old `base_rev` is refused.

## Finishing test (gate for this skill)

Run by `cinatech-08-post` at the start of finishing, on existing clips; no new paid clip. Four tests, each with a deliberately broken sample that must be rejected: (1) upscale quality against ordinary resize; (2) import into Resolve with a repeated take, fractional rate and non-zero start; (3) round trip, including a one-frame slip and a stale base; (4) a short complete finish, including a failed render and a resume without double render. Until these pass and are recorded, every result of this skill is `UNVERIFIED`. They are enough to start, not proof of real delivery.

## Forbidden actions

- Deleting a project or a timeline.
- Copying a grade over an existing grade without a backup version.
- Changing the cut after picture lock.
- Editing the Resolve database or project files directly, by any tool.
- Overwriting an existing project, timeline or render file.
- Changing Resolve preferences, or installing the community MCP, from this skill.
- Opening Resolve for `route`, `image` or `video` work.

## Permissions

- Local project, local media and local render cost nothing and send nothing out: no decision 3 or 4.
- Installing Resolve Extras packages is a download: ask the owner first.
- Final colour is decision 2 (owner). A changed cut needs the owner's confirmation before a new `edit_rev`.
- Decision 1 on the result belongs to a reviewer who did not make it.

## Output of every call

Return to the caller, and save as a JSON evidence file in the caller's folder (for finishing: under `08_post/`):

- target project, timeline and library names;
- `edit_rev` used;
- settings as read back from Resolve;
- job ID (if any);
- result per operation: `PASS`, `FAIL`, `UNVERIFIED`, `BLOCKED`, with intended value and value read back;
- paths of evidence on disk (probe output, comparison table, `ffprobe` output, hashes).

This skill never writes in `state/`. The coordinator records the result through `state_check.py write`.

## Manual-only work (tell the owner)

Fine colour correction with wheels and curves, final look, grain taste, checking Persian titles and subtitles on screen (right-to-left and joined letters in Resolve are `UNVERIFIED`), and every import in the free edition.
