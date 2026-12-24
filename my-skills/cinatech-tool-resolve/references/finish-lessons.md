# Resolve finishing: what was run and what was learned

Run once on 2026-12-24, one 12 s shot (E001 B018), Resolve Studio 21.2.1.7, Windows. The formal finishing test (four tests with broken samples) has NOT been run, so other uses stay UNVERIFIED. Working scripts: `../scripts/examples_B018/` (shot-specific paths; copy and adapt, never run as they are).

## Connection
- With two Resolve instances open, plain `scriptapp("Resolve")` can reach the hung one and return None. Read the UUID of the right one with `bmd.getappuuid()` in its Console, then `scriptapp('Resolve','localhost',8.0,UUID)`. The UUID changes at every restart. Never kill an instance you did not start.
- Open the page first (`OpenPage('edit')` or `'deliver'`) before building or rendering.

## Timeline
- `AppendToTimeline` clipInfo `endFrame` was exclusive: 0-215 gave 215 frames. Read the durations back every time.
- A still PNG got 120 frames whatever was asked. For an overlay use a ProRes 4444 movie of the full length.
- `SetClipProperty('Super Scale', 2)` worked and read back as 2.
- Tag or convert untagged 720p sources as BT.709; ffmpeg otherwise assumed BT.601 when making PNGs.

## Look (Fusion comp per clip)
- **Silent failure:** the render ignored the whole comp and gave the ungraded clip, with job status Complete, while stills looked right. Fix: after `Unlock()`, connect `MediaOut1.Input` to another tool and then to the final tool. Always inspect a frame of the rendered file for the grade and bars.
- Do not call `Output.GetValue()` from outside; Resolve crashed right after it was used (cause likely, not proven).
- Set points with `SetInput('Center',[x,y])`. `VideoQuality` in `SetRenderSettings` returned False; leave it out.
- The Kodak 2383 LUT expects Cineon log input. Bake a cube from Rec.709 first (`look.py`).
- FilmGrain strength .055 was far too strong at 1080p; .012 was right.
- Pick the aspect ratio from the picture: 2.39:1 cut a head or the sack, 2.00:1 kept both.

## Sound
- Approved dialogue goes in at its approved times (or fitted to visible lips, see T08 below), model audio is removed, then check offset by cross-correlation (`sync.py`). Loudness by ebur128; balance by the owner's ear.

## Extra person or object
- `clean.py` patches a small area from neighbouring clean frames shifted by the measured camera drift. Look at every fourth frame in the final render.

## Second run, native 1080p take (T05, same day)
- The same look, comp and sound scripts worked on a new take. Leave Super Scale off for a 1080p take.
- A new take needs new sound timing: read heel contacts, sack landing and the cut frame from numbered contact sheets; never reuse the old frame numbers.
- A one-frame smudge right after the cut was fixed by blending only the static background from the next frame, with a soft mask that stops before the hair.
- For a slow push on a close shot set the Transform `Pivot` to the top edge, otherwise the hair is cut.
- An approved line is not moved as a block to fit a take. If the mouth is seen and the model says the same words, fit the voice to the lips with `voice_fit.py` (next section); otherwise the take fails or the owner decides. Check each line's offset separately.

## Our voice on the model's lips (T08, 2026-12-24, accepted by the owner)
- The owner refused a version whose mouths were repainted with LatentSync and accepted the untouched picture with the approved voice speed-fitted to it. Method: shot-reconstruction `references/video-guide.md`, step 15; tool `scripts/voice_fit.py`.
- In Resolve: untouched take on V1 (ProRes copy, BT.709), `OUT_voice.wav` on the dialogue track, steps, sack, air and score on their own tracks. The score ducking must be rebuilt from the fitted voice, not from the old times.
- Media pool items are found by file name: a changed stem needs a new file name (`_v2`, `_v3`) and a new timeline, or the old sound is used again.
- Right after `ImportMedia` a clip's `Frames` property can still be empty: wait and read again (T08).
- Final offsets are measured against the fitted voice file, not against the approved file.

## Look sheet from T08 (outside idea, LABS `8DVWyRjdcXA` 2:50, reworded; NOT tested on a second shot)
The outside creator measures other people's films and feeds the numbers to the model. Here the numbers come from our own accepted take and are used only to check and to match shots in Resolve. Tool: `shot-reconstruction/scripts/look_numbers.py` (median per shot, 8-bit scale, U/V 128 = neutral). T08, same crop 1920:960:0:60 for both files:

| B018 T08 | YLOW | YAVG | YHIGH | SATAVG | UAVG | VAVG |
|---|---|---|---|---|---|---|
| raw take, shot 1 (wide, 1-214) | 57 | 113.5 | 167 | 11.2 | 123.7 | 133.5 |
| raw take, shot 2 (king close, 215-288) | 57 | 115.7 | 205 | 8.8 | 125.3 | 131.7 |
| graded cinematic_v3, shot 1 | 52 | 117.1 | 177 | 12.0 | 122.2 | 134.9 |
| graded cinematic_v3, shot 2 | 56 | 126.7 | 213 | 7.8 | 124.6 | 131.9 |

- Compare raw with raw and graded with graded, only for the same place, daylight and similar shot size: the two accepted shots of T08 already differ by 10 in YAVG and 36 in YHIGH, so a number alone never fails a take. A cave or night scene needs its own accepted sheet.
- Crop the black bars away first, or YLOW reads 16.
- No pass limit exists yet; write one only after two or three accepted shots. The owner's eye decides.

## Ideas from outside, read 2026-12-24, NOT tested here
From the captions of two channels (Artlist, Dankieft) and one Blender channel (theblenderender). Presenters' claims: nobody here saw or heard their results. Each idea was criticised before it was written here and stands in the reworded form that survived. Try one at a time and move a line up into the sections above only after a run of ours proves it. None of them may move an approved dialogue line, a cut or a locked frame count.

Sound (Artlist V10 `8LV1bqf8ZVo`, a 2020 general sound-design lesson; V6 `BycobCP0Y-E`; Dankieft M `Zo8KaTs0l6k`):
- For each moment the owner marks as a key moment, build it from three to five layers taken from the approved effect groups, each placed on a contact measured from the take (heel, landing, cut). Not every moment: only the marked ones.
- An effect or an ambience may start a few frames before a cut. Never inside a spoken phrase, and never by moving a line or the cut.
- Pan only a source that really moves away from the centre of the picture; dialogue stays centred. Listen to the mix in mono before accepting it.
- Distance is a lower level and fewer highs, on effects only. A cave is reverb, not a low-pass filter. Approved voices are not filtered.
- Music and narration never come from the model; they go in at the edit. The model's own ambience may be used only from stretches of its track that hold no speech (its track carries its own Persian speech, which is removed as written under "Sound" above).
- Write each effect by its cause and its frame (one step, one sound).

Picture:
- The look chain stays as it is above: a cube baked from Rec.709 through Cineon to Kodak 2383, grain .012 at 1080p. The outside order (colour space transform to log first, base, white balance, print LUT, look, skin, vignette, glow, grain; Artlist V11 `OsKRyMGaY28`, V5 `xO6M4Wq-z2M`) would convert twice in front of that cube. A transform node as the first node is a free test on one shot with sky, nothing more.
- Our takes come in three encodings (measured with ffprobe: T06 Happy Wan H.264 8-bit with an sRGB transfer tag; T07 Seedance 2.6 HEVC 10-bit tagged BT.709; T04 Flash 720p untagged). Set the input transform per source from the file's own tags; one setting for all is wrong, and a log round trip on 8-bit sky can band.
- Order inside one scene: match base and white balance to the neighbouring shots, then the look, then grain last. Titles and the logo sit above the grain.
- Do not ask the image model for film grain in words; give graded stills as style reference and add the grain here (Artlist V5 13:00).
- Handheld feel: a camera-shake effect in Resolve on an accepted take, after the lip stage and before the grain. Free and reversible. Never shake built into the Blender guide (shot-reconstruction video-guide, step 5): the model copies it for good and it can hide the cut from `take_qc.py`.
- NOT adopted: trimming or speed-correcting slow motion that the model added (Dankieft M 19:00). A guided take that runs slow fails `take_qc.py`, and a new take needs a new yes from the owner; retiming is possible only on a shot with no line on the lips and with the owner's yes.
- A slow push-in and a letterbox (Dankieft M 19:00): the push is already in the T05 notes above (pivot at the top edge); the aspect ratio stays the one picked from the picture.
