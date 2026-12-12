# Upscaling method — reference of cinatech-08-post

Read this only from `cinatech-08-post`, at step 10-b (finishing test) and at finish step 5. Nothing in this file has been run on this machine. Every tool result is UNVERIFIED until the finishing test, and every command below is a TEMPLATE to be confirmed at first run: check the tool's own help output before using a flag, and record the confirmed command in the project.

## 1. When upscaling is allowed

| Place | Rule |
|---|---|
| `cinatech-03-assets`, `cinatech-06-image` | A frame may be enlarged only BEFORE it is approved, and the enlarged frame is reviewed again. The start frame sent to a video model is the approved frame itself. |
| `cinatech-07-video` | Forbidden. The last used frame is extracted from the original take. |
| `cinatech-08-post` entry `edit` | No final upscaling. Only a limited trial when a mask or track fails at original resolution; it never replaces the take. |
| `cinatech-08-post` entry `finish`, steps 1-3 | Work at original resolution (lip sync and effects are lighter and safer there). |
| `cinatech-08-post` entry `finish`, step 5 | The only place for final upscaling: after frame-rate conform, before final colour. |
| Any other hub | Forbidden. No hub outside the design's contact points opens an upscaler. |

Upscaling is a separate decision. It runs only if `finish_profile.upscale` names a tool, model and factor with status `approved`. `none` is a valid profile and a valid outcome of the test.

## 2. Scope

- Only the used ranges of the locked `edit.json`, plus handles. Never whole takes, never unused takes.
- Range per edit item: `[src_in_f - handle, src_out_f + handle)`, half-open, clamped to the frames that really exist in the source. `handles_f` comes from `finish_profile`; record requested and really available handles at head and tail.
- Each used range is processed as its own job. A method that looks at neighbouring frames must never see frames from the other side of a cut.
- A take used twice (two edit items) gives two ranges, unless they overlap; then process the union once and record both items.

## 3. Candidates to compare in the finishing test

| Candidate | Status on this machine | Note |
|---|---|---|
| Plain resize (FFmpeg scaler, or Resolve's ordinary resize) | available | The baseline. Every other candidate must look better than this in playback to be worth using. |
| Real-ESRGAN (local) | installed by `tools/setup_tools.py` (portable ncnn-vulkan build); path in `~/.claude/cinatech_tools.json` | See sections 4 and 5. Frame-by-frame. Speed tested on a synthetic clip only; quality on real footage `UNVERIFIED`. |
| Super Scale in DaVinci Resolve | only if the probe confirms Studio; the owner says the licence is Studio (2026-12-12), not yet confirmed by the probe | Factors 2, 3, 4 or "2x Enhanced", with sharpness and noise-reduction settings. Set through `cinatech-tool-resolve`, after import and verification, never together with an external upscaler on the same clip. |
| A temporal method such as RealBasicVSR | UNVERIFIED on this machine; source not read, quality and speed unknown | Optional, only with the owner's permission to install and test. It uses neighbouring frames, so the cut rule of section 2 matters most here. |
| Cloud upscaling (`upscale_video` in the Higgsfield connection) | UNVERIFIED; specifications and price not read | Sends files and costs credits each time: decisions 3 and 4 and the paid-request procedure. Not a default candidate. |
| No upscaling | always available | A valid result. Choose it when no candidate beats the baseline or any of the four checks fails. |

The tool is not fixed in advance. The known faults of these tools (texture flicker, plastic skin, a changed face) only show by watching.

"Improving quality" is not the same as enlarging. Noise and compression-block reduction, sharpening, light-flicker removal and grain matching between models are separate jobs. Real-ESRGAN does only the first two, as a side effect. Do not promise the others from an upscaler.

## 4. Real-ESRGAN facts (documentation level only)

- It enlarges images and video frames. Native model factors are 2 or 4; another factor is made by a secondary resize.
- It works frame by frame. The repository guarantees nothing about temporal consistency, real faces or text.
- Optional face repair with GFPGAN (`--face_enhance`). It rewrites faces, so it is a direct risk to check 1 ("same face"). Keep it off unless the test shows it is safe on this film's faces.
- The ncnn build tiles the image and, by the repository's own words, may show inconsistency between tiles. Its linked executable package is dated 2022; latest release is 0.3.0.
- Its own video script defaults to the anime model and writes 8-bit `libx264` `yuv420p`. That output is not a master intermediate. For a master: extract frames yourself, upscale the frames, and encode yourself with the codec of `master_spec`.
- Licence: the code is BSD-3-Clause. The licence of the model weights is not stated on the pages read. Record this in `rights.csv` as an open item before a commercial release.
- Cost: free, local. Processing time on this machine is not measured.

Official models named in the repository:

| Model | Use according to the repository | Factor |
|---|---|---|
| `RealESRGAN_x4plus` | general images; default of the Python script | 4 |
| `RealESRGAN_x2plus` | general images | 2 |
| `RealESRGAN_x4plus_anime_6B` | anime images; smaller model | 4 |
| `realesr-animevideov3` | anime video; very small | 4 (documented also for 1 to 3) |
| `realesr-general-x4v3` | general scenes; very small; denoise strength adjustable with `-dn`; "performance may be limited" | 4 |

Flags named in the design (use no others without reading the tool's help first):

| Flag | Meaning |
|---|---|
| `-n` | model name |
| `-i` | input (file or folder) |
| `-o` | output folder |
| `-s` / `--outscale` | final output scale |
| `-t` / `--tile` | tile size (confirm the meaning of its values from the help output) |
| `--face_enhance` | GFPGAN face repair |
| `--fp32` | full precision instead of half |
| `-dn` | denoise strength, for `realesr-general-x4v3` |

Model choice is a test result, not a default. Starting candidate for live-action or photoreal output with the installed build: `realesrgan-x4plus` (see section 5 for factor 2). The anime models are candidates only for animated films.

## 5. Installation

Real-ESRGAN is installed by `tools/setup_tools.py --install` of the skill package (the owner approved this on 2026-12-12). It is the portable `realesrgan-ncnn-vulkan` build, release v0.2.5.0 (file dated 2022-04-24) from the official repository `xinntao/Real-ESRGAN`; the download is checked against a recorded sha256 before it is unpacked. It needs no Python environment, only a Vulkan graphics card.

- Find the program: read `realesrgan` in `~/.claude/cinatech_tools.json` (written by the setup tool). On the owner's main computer it is `G:\AI_Tools\RealESRGAN\realesrgan-ncnn-vulkan.exe`. If the file or the key is missing, tell the owner to run `python tools/setup_tools.py --install` in the package folder; do not download it yourself by another route.
- Models that come with it (in `models/` beside the program): `realesrgan-x4plus` (photoreal, native factor 4), `realesrgan-x4plus-anime`, `realesr-animevideov3` (animation, factors 2, 3, 4). There is no photoreal x2 model in this build: for factor 2 on photoreal material, run `realesrgan-x4plus` and resize once to the delivery size in the encode step (step 5 below).
- Options of this build: `-i` input file or folder, `-o` output, `-n` model name, `-s` factor, `-t` tile size (0 = automatic), `-f` output format (`png`), `-g` GPU id, `-m` models folder, `-x` test-time augmentation (slow). It has no face enhancement and no denoise-strength option.
- Run one GPU model at a time (`G:\AI_Tools\MODELS.md`).

What was tested on 2026-12-12 (RTX 3090, synthetic test pattern, not film footage): a 12-frame range of a 640x360 clip was extracted, upscaled and re-encoded; frame count and rate were preserved (12 frames, 24 fps); `realesr-animevideov3` factor 2 took about 2 s, `realesrgan-x4plus` factor 4 (to 2560x1440) about 8 s for the 12 frames. Picture quality on real footage, flicker between frames and faces are `UNVERIFIED` until the finishing test of a real project.

The PyTorch version of Real-ESRGAN (with `RealESRGAN_x2plus`, `realesr-general-x4v3`, face enhancement) is not installed. Install it only if the finishing test shows the portable build is not good enough and the owner agrees.

## 6. Generic procedure (for any frame-based upscaler)

Inputs: the locked `edit.json`, the original take file, the approved `finish_profile`, `master_spec`.

1. Measure the source with `ffprobe` (template): `ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=nb_read_frames,r_frame_rate,avg_frame_rate,width,height,pix_fmt,color_range,color_space,color_transfer,color_primaries <take>`. Compare with the take record in state. If `r_frame_rate` and `avg_frame_rate` differ, the file may be variable rate: stop and follow the variable-rate policy of `master_spec`.
2. Verify the take's sha256 equals `take_sha256` in the edit item.
3. Extract the range with handles to PNG (template): `ffmpeg -i <take> -vf "trim=start_frame=<a>:end_frame=<b>,setpts=PTS-STARTPTS" -fps_mode passthrough <work>/in/%06d.png`. `<a>` is inclusive, `<b>` exclusive. Count the PNG files: the count must equal `b - a`. If the source is deeper than 8 bits, extract 16-bit PNG and confirm the upscaler keeps the depth; if it does not, record the loss and let the owner decide.
4. Upscale the folder (template, Real-ESRGAN): `<realesrgan program> -i <work>/in -o <work>/out -n <model> -s <factor> -f png -m <models folder>`. Add `-t` or `-x` only as approved in `finish_profile`. Count the output files: same count, same order, same names apart from any suffix the tool adds.
5. If the model's native factor is not the needed factor, resize once to the exact delivery size in the encode step, not in a second upscaler pass.
6. Re-encode with exactly the same frame count and fps (template): `ffmpeg -framerate <src_fps_num>/<src_fps_den> -i <work>/out/%06d.png -c:v <master_spec intermediate codec> -pix_fmt <master_spec> <colour tags from master_spec> <derived file>`. No audio. PNG carries no colour tags, so write them explicitly. Do not use the tool's own video writer.
7. Verify the derived file with `ffprobe`: frame count equals `b - a`, rate equals the source rate, size equals source size times factor (or the delivery size), pixel format and colour tags as intended.
8. Hash the derived file with `state_check.py hash`. Report to the coordinator: path, sha256, parent take id and sha256, `edit_id`(s), range `a`-`b`, handles, tool, version, model, factor, every flag, processing time.
9. Run the four checks of section 7. Delete the PNG work folders only after the derived asset is PASS.
10. Name the derived file uniquely, without Persian letters or spaces, in the derived-assets subfolder of `08_post/`. It never replaces or sits over the take.

Plain resize (baseline) uses steps 1, 2, 7, 8 and 9 with a single FFmpeg scale-and-encode instead of steps 3 to 6.

## 7. The four checks (Gate C for every upscaled range)

Watch the upscaled range in playback beside the original, at full size, by a reviewer who did not make it.

| # | Question | How |
|---|---|---|
| 1 | Is the face the same as in the original take? | side by side on close frames and in motion; no changed eyes, teeth, age or expression; no plastic skin |
| 2 | Does texture flicker between frames? | playback at speed, watching hair, fabric, foliage, walls, grain; a single still proves nothing |
| 3 | Are text and edges intact? | Persian text still readable and unaltered; no ringing, doubled edges or tile seams |
| 4 | Are frame count and fps exactly identical? | `ffprobe` numbers of step 7, plus first and last frame matched to the source frames `a` and `b - 1` |

Without all four answers the range stays UNVERIFIED and does not enter the master. One "no" is a FAIL for that range: fall back to the baseline or to no upscaling for it, and tell the owner, because mixed methods can show as a sharpness change at a cut.

## 8. Finishing test 1: upscaling quality (acceptance table)

Run at the first use of a finishing path, on existing takes. No new clip is bought.

| Item | Content |
|---|---|
| Sample | one short piece that contains: a face with camera movement, Persian text, a repeating texture, low light, and one cut |
| Candidates | section 3: baseline, Real-ESRGAN (if installed), Super Scale (if Studio), optional temporal method, none |
| Pass criteria, in playback | the face is the same; the text is readable; there is no new flicker; frame count is equal; processing time is under the limit of `finish_profile.limits` |
| Baseline | plain resize; a candidate that is not visibly better than it is not chosen |
| Deliberately broken sample that must be rejected | a temporal process that ran across the cut (frames of two shots blended at the boundary). If the review method does not catch it, the method has failed, not the sample. |
| Result | the owner sees the candidates side by side and approves tool, model and factor, or `none`. Recorded in `finish_profile.upscale` as `approved`. An unknown value is never written as final. |

This test is enough to start, not proof of real delivery. That comes with the first complete film.

## 9. STALE and records

- Parent take changes: the derived asset is STALE.
- `edit.json` changes a used range beyond the available handles: that range is STALE.
- A `finish_profile` parameter changes (tool, model, factor, handles, codec): every derived asset that used it is STALE.
- STALE means review first. Re-run only what the review rejects.
- State is written through the coordinator with `state_check.py write`; see `~/.claude/skills/cinatech-tool-state/references/stale-table.md`.
