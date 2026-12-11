---
name: higgsfield-video-prompting
description: Exact prompt-writing rules for Higgsfield video models — MAGI-2, Seedance 2.5/2.0, Kling 4.0/3.0, Happy Wan / Happy Wan Prime, DoP — taken from Higgsfield's official help center and prompt guides (checked 2026-12-10). Use when writing or reviewing any video prompt for these models, choosing a model/mode, or planning credits.
---

# Higgsfield video prompting (official rules, 2026-12-10)

Sources: higgsfield.ai/creator-hub/help-center/ai-models/* and blog guides:
`magi-2-prompt-guide-10-prompts-and-settings-that-work`, `seedance-2-5-prompting-guide`,
`happy-wan-prompt-guide`, `Kling-3.0-is-on-Higgsfield-User-Guide-AI-Video-Generation` (Kling 4.0+3.0),
`ai-video-prompt-mistakes`, `ai-video-camera-control`. Re-check them if a rule seems outdated.

## Project rules first
- Prompts in English; replies to the owner in Persian script.
- Run `filmguard` before frames/video prompts. No paid generation without the owner's explicit "yes":
  state model + credit cost first (`higgsfield generate cost ...`). MCP/CLI always spend credits
  (Unlimited plans apply only on the website).
- Dialogue language: write the line in the target language (Persian) — models translate poorly.

## Rules shared by all models
1. Fixed things first, motion second: subject → scene → action → light → camera → sound.
2. One main action and ONE camera move per shot. Never "orbit while zooming and tilting".
3. Concrete words, not mood words: "warm desk lamp from the right", not "moody lighting".
   Camera as physical setup: lens/FOV, distance, height, named move (dolly in, truck left, arc, crane up,
   pull back wide, handheld follow, locked-off). Rule out the competing move ("no zoom").
4. Dialogue: quote it word for word, name the speaker, give tone and a time range; "lips still outside the lines".
   Voiceover: mark off-screen, lips don't move.
5. Sound line always: name each sound tied to its action, loudest first; music = instrument+mood or "No music".
   Silence = turn audio off (not only in the prompt).
6. Blocking: say where each person is (screen-left/right, x%), which way they face, keep the 180° axis;
   "never mirrored / never swap sides". Name every hand-contact point (prevents fused fingers).
7. Props get a route: where an object is at each second. Things that leave exit through a real exit
   (door, frame edge), never fade.
8. End with LOCKS: what must not change (same face/clothes/props, no text/logos/extra people, never looks into lens).
9. References: one job per reference ("face from Image 1, outfit from Image 3; location and light come from text").
   Matching set (same outfit, similar light, several angles) — a smaller deliberate set beats a cluttered one.
10. Iterate one change at a time; test short/low-res first, then final.

## MAGI-2 (Sand.ai, only on Higgsfield)
- Specs: 4–30 s, 1080p only, 25 fps, 16:9/21:9/4:3/1:1/3:4/9:16, audio+video in one pass. 2.5 cr/s (10 s = 25 cr).
- Modes (one per generation): Text · Frames (start, optional end; end needs start) ·
  References (≤10 images, 5 videos, 5 audio; video total ≤30 s, audio ≤30 s). Insert with @, refer as `Image 1`, `Video 1`, `Audio 1`.
- Six-part order: SUBJECT (1 subject + 2–3 fixed details) · SCENE (specific place, foreground/background) ·
  ACTION (one continuous movement) · LIGHT (source, direction, color) · CAMERA (one framing, one move) · SOUND.
- Length 60–120 words for a simple shot; several hundred for dialogue with timing. Labeled blocks work well:
  SCENE CONTEXT / CAMERA AND LENS / CHARACTER / LOCATION MAP / FIRST FRAME AND SPATIAL BLOCKING / ACTION TIMING (0.0s–3.6s…) /
  VOICE AND DELIVERY / PHYSICS / LIGHTING / AUDIO / POSITIVE LOCKS.
- Start frame: describe what is already in the image plus the motion; a different scene changes the image.
  Animate a still: separate WHAT MOVES and WHAT STAYS STILL lists.
- Start+end frame: same setting/light/character in both; describe the in-between; "first frame is exactly the start image,
  last frame exactly the end image"; lock the architecture.
- Long clips (>15 s): timed shot list — Setting / Characters / Music once at top, then per shot: time range, framing+move,
  one action, quoted dialogue, sounds, cut type ("cut on action" / "hard cut").
- Budget table: 4–10 s → 1 movement, ≤10 words, static or 1 gentle move · 10–15 s → 1–2 actions, 8–16 words ·
  15–30 s → 3–4 actions, 15–40 words. Main shots ≥3 s; inserts ~1 s.
- Same character across clips: identical description words each time, same screen side.
- Weak at: very fast motion, 2D animation, busy soundscapes, inventing story (spell it out).

## Seedance 2.5 / 2.0 (ByteDance) — realistic human motion
- 2.5: 4–30 s, ≤1080p (Pro/Plus+), any ratio 9:16–21:9, ≤50 refs (30 img, 10 video, 10 audio), better adherence.
  2.5 Edit = region edits of an existing clip (480–720p). 2.0: 4–15 s, up to 4K, ≤9 img/3 video/3 audio. Fast/Mini for drafts.
- Simple prompt order: subject+action → setting+lighting → camera move → mood/style; add `SFX:` line.
- Full structure (labeled sections, one block of text): GLOBAL STYLE (genre, grade, film stock/digital, exclusions) ·
  SCENE (one-line logline) · CHARACTERS (or "Image N is X") · LOCATION · FIRST FRAME AND BLOCKING ·
  Shot 1/Shot 2… (type + action, end with "Hard cut") · OPTICS/CAMERA per shot · PHYSICS · LIGHTING · AUDIO last
  ("No music, no discernible dialogue" unless needed). Optional: event track with timed wind/waves, STILLNESS LOCK, LENS LOCK.
- Reference roles: @character (face), @style (light/palette), @motion (camera from a clip), @audio (sync/lip-sync).
  Across generations: save the character as an Element (@ Elements).
- Genre and lighting settings shift pacing/contrast more than prompt text. Exclusions prevent more failures than more description.
- Check 5–8 s mark (where drift appears). Jerky cuts → generate last/first frames and use first+last-frame for the transition.
- Prototype at 720p short, then same prompt at 1080p/4K. Audio toggle does not change cost.

## Kling 4.0 / 3.0 (Kuaishou) — stylized, multi-shot, motion transfer
- 4.0: 3–30 s, 720p/1080p, 21:9–9:16, up to 10 keyframes, auto multi-shot, ≤15 refs (≤10 img, ≤5 video, Elements, voice refs),
  stereo audio, voice in 9 languages; tabs Frames / References / Edit video. Test at 720p.
- 3.0: 3–15 s, up to 4K, ≤5 shots (Auto/Custom), start/end frame, Elements, native audio; Turbo for drafts.
  Genres: General, Action, Horror, Comedy, Noir, Drama, Epic. Speed ramps: Linear, Auto, Flash In/Out, Slow-mo, Bullet Time, Impact, Ramp Up.
- Blocks (only what's needed): Scene · References (@, what must match) · Camera (lens, distance, one move per shot) ·
  Action timing (0–2s, 2–4.5s) · Physics · Lighting · Audio ("No music, no dialogue") · Locks.
- 3.0: one action + one move per shot; three events → three shots in Custom. Tag the Element in every shot it appears and describe
  only its action. With an end frame, describe motion that can arrive at it. Chain scenes: last frame → next start frame.
- 4.0 Frames: keyframes set the moments; prompt describes action and camera between them. Edit: say what changes AND what stays.
- Motion Control: character image (arms/hands visible, space around body, clear background) + motion video without camera cuts.

## Happy Wan / Happy Wan Prime (Alibaba, new on Higgsfield, Dec 2026)
- 2–45 s, up to 1080p. Modes: References (≤50 img, 10 video, 10 audio; video and audio each ≤45 s total) · Frames · Edit · Extend.
  Happy Wan 1.75–6.75 cr/s; Prime (faster) 2.25–9.25 cr/s. 10 s 720p ≈ 35 cr.
- Order: subject, setting, action, then camera, sound, lighting, style. One camera move per shot (several → jitter).
- Strong: camera work, wide shots, physics/fights, water/fire/weather/particles, acting+sound, anime, single 45 s take.
  Weak: hands and small objects morph, style consistency across generations, exact product detail.
- References mode, labeled blocks: SCENE (one paragraph start→end) · REFERENCES (`@image1 : character ref, owns face, body, costume; 100% match`)
  — don't describe the reference's look, spend words on action/camera · DIALOGUE (exact line, time "35.8–38.8s", voice description,
  "mouths rest closed between lines") · FORMAT ("strictly N shots, hard cuts at 5s, 8s… and nowhere else") ·
  SHOT PLAN per shot: CAMERA (position, height, move) / VIEW (distance, FOV) / FRAME (angle, framing, subject position) / LAYERS ·
  LOCKS (props route, one bottle, direction of travel).
- Place each person ("the man on the right") or actions blend. Speakers facing away: turn heads to profile before speaking.
- Frames: "opens exactly on the start frame and ends exactly on the end frame"; same framing → "locked off on a tripod";
  time the beats; separate light change from action.
- Extend: "Continue the video from its last frame with ONE new shot"; reuse refs and the continuity line; Extend keeps the last camera angle.
- Edit: one opening line of the job ("keep it exactly as it is and add one man"), blocks KEEP / ADD / ACTION / LINES / SOUND / LOCKS.
- Test one shot at 720p before the full sequence.

## Higgsfield DoP (native image-to-video)
- Needs a keyframe image; motion comes from a preset (Effects, Basic/Epic Camera Control, Mix). 3 or 5 s.
- Prompt describes the scene with details; Enhance expands it. Soft result → sharper keyframe; wrong motion → change preset.

## Model choice (help center)
Realistic human motion → Seedance · multi-shot/stylized/motion transfer → Kling · first/last-frame control → Wan ·
camera-as-the-point → DoP / Cinema Studio · long single takes with physics → Happy Wan · steady shots with exact sound/dialogue → MAGI-2.

## Our assets → which mode, which flags (Shahnameh project)
Every character/location has: approved reference images, a voice file (Persian), and a Blender 3D scene.
Blender gives two different inputs — decide which one the shot needs:
- **Blender still render (PNG)** = exact first/last frame (composition, pose, set). Use as `--start-image` / `--end-image`.
- **Blender previz video (MP4, clay/grey render of camera + blocking)** = camera path and timing. Use as `--video-references`
  and say in the prompt: "Video 1 sets ONLY the camera path and blocking timing; its grey look, materials and light are ignored".
- Reference images = identity (face, costume, demon chest-strap rule, props). Voice file = timbre + lip-sync.

### Hard CLI constraints (from `higgsfield model get`, 2026-12-10)
| Model (job_type) | Frames + references together? | Audio refs | Modes / notes |
|---|---|---|---|
| `magi_2` | **No** (start/end frame XOR refs) | yes (≤5, ≤30 s) | 1080p only, 4–30 s |
| `happy_wan` / `happy_wan_prime` | **No** | yes (≤10, ≤45 s) | `--mode generate / video_edit / video_extend`; extend takes no image/audio refs; 480p/720p/1080p |
| `seedance_2_5` | **Yes**, only in `--mode omni_reference` | yes | ≤50 refs, ≤30 images incl. frames; t2v takes no refs; `--draft true` for cheap test |
| `kling4_0` | images incl. frames ≤10, total ≤15 | no audio refs (voice via Elements/`kling_element_ids`) | `--mode image-to-video / reference-to-video / video-edit` |

### Decision rule for a shot
1. Start frame is approved and must be kept pixel-exact →
   - all assets at once (frame + character images + voice + Blender previz): **Seedance 2.5 omni_reference**.
   - MAGI-2 / Happy Wan: Frames mode only (frame carries identity); put the Persian line as quoted text; if voice must match
     exactly, fix afterwards with local LatentSync (`G:\AI_Tools\LatentSync`).
2. No fixed frame, identity + voice + camera matter → References mode: character images + voice audio + Blender previz video
   (MAGI-2, Happy Wan, Seedance omni_reference).
3. Long single take with physics (fight, storm, fire, water) → Happy Wan. Exact dialogue/foley in a steady shot → MAGI-2.
   Multi-shot ≤15 s with Elements → Kling. Continue an existing clip → Happy Wan `video_extend` or Seedance `video_extension`.

### Prompt skeleton when all assets are attached (write in English, dialogue in Persian)
```
SCENE — <one paragraph: who, where, what happens start→end>.
REFERENCES —
Image 1 : <character> — owns face, body, costume; 100% match. (Image 2: back view / Image 3: prop …)
Video 1 : Blender previz — sets ONLY camera path, framing and blocking timing; ignore its grey materials and light.
Audio 1 : voice of <character> — use this exact voice and its timing for the line; no other voices.
[Seedance omni: "The video opens exactly on the start image."]
DIALOGUE — exactly ONE line in Persian, word for word: 2.0–5.0s <character>: "<متن فارسی>"; mouths closed outside the line.
CAMERA — <lens/FOV, height, ONE move>, matching Video 1.
ACTION TIMING — 0–2s … / 2–5s … (one action per beat, contact points named).
LIGHTING — <one named source, direction, colour>.
AUDIO — <sounds loudest first, tied to actions>. No music.
LOCKS — same face/costume as Image 1; <character> stays screen-left; no text, no logos, no extra people.
```
Reference naming: MAGI-2 → "Image 1 / Video 1 / Audio 1"; Happy Wan → "@image1"; Kling 4.0 → `<<<image_1>>>` becomes @ tags.

### Command pattern (PowerShell; prompt kept in a UTF-8 file)
```powershell
$p = Get-Content -Raw -Encoding UTF8 .\prompt_S05-SH007.txt
higgsfield generate cost seedance_2_5 --mode omni_reference --prompt $p --start-image .\frame.png --image-references .\char_front.png --image-references .\char_side.png --audio-references .\voice.wav --video-references .\blender_previz.mp4 --duration 5 --resolution 720p
# show the cost to the owner, wait for an explicit yes, then the same line with `generate create ... --wait`
```
Same pattern for `magi_2` / `happy_wan` (drop `--start-image` when using references, or drop references when using frames).
Always run `generate cost` first and report model + credits; test at 720p / short duration before final.
