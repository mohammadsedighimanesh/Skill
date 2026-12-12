---
name: novarvand-Motion-00-Studio
description: "نوآروند، موشن‌گرافیک، شروع و ادامهٔ پروژه: از یک موضوع یا متن تا ویدیوی موشن آماده با گویندهٔ خارج از تصویر. Project desk of the four-stage Novarvand motion line (story, storyboard and style, voice, build): takes a topic or text, keeps the project state, opens the right stage, supports «تا آخر برو» and resume. No lip-sync, no on-camera presenter. Triggers: نوآروند موشن، نوآور موشن، موشن گرافیک بساز، از موضوع موشن بساز، موشن از صفر تا صد، ادامهٔ موشن، ویدیوی توضیحی با گوینده؛ Novarvand motion, topic to motion graphics, resume motion project. Not for films with actors (cinatech-00-studio), or a whole book to video (book-to-video)."
---

# Novarvand - Motion - 00 - Studio

The owner gives a topic or a text; the line returns a finished motion-graphics video: own story, own storyboard, chosen style, voice-over, music, effects, captions and export. The speaker is only heard: never lip-sync, never a talking avatar unless the owner asks for another workflow.

Talk to the owner in Persian. Keep messages short; long material goes to files.

## Show first (Persian, one line)
«نوآروند، موشن‌گرافیک: ۱ داستان ← ۲ استوری‌برد و سبک ← ۳ صدا ← ۴ ساخت | الان: <مرحله>»

| Stage | Skill | Result | Gate |
|---|---|---|---|
| 1 | `novarvand-Motion-01-Story` | `01_story.md` | owner picks the storyline and approves the script |
| 2 | `novarvand-Motion-02-Storyboard` | `02_storyboard.md`, `02_frames/` | owner approves style frames and shot table |
| 3 | `novarvand-Motion-03-Voice` | `03_voice/narration.wav`, `timing.json` | owner listens and approves |
| 4 | `novarvand-Motion-04-Build` | `04_build/`, `05_output/*.mp4` | owner approves the preview, then final render |

Open `filmguard` too: its planning, cost and no-silent-retry rules apply to every stage.

## Start
1. If `motion/state.json` exists here, read it, say in one line what is done and continue with the next stage. Never restart approved work.
2. Otherwise ask in **one** short message only for what is missing: topic or text; audience; length (default 45 s); frame (16:9 default, 9:16, 1:1); language (default Persian); style if they already have one; voice system. Defaults are fine if the owner says «خودت انتخاب کن».
3. Create `motion/` with `state.json` and `00_brief.md`. In a scratch folder use the owner's reports location instead and tell them the path.

```json
{"project":"", "stage":1, "autopilot":false, "length_s":45, "size":"1920x1080", "fps":30,
 "language":"fa", "style":null, "voice":{"engine":null,"voice_id":null}, "engine":"hyperframes",
 "approved":{"story":false,"storyboard":false,"voice":false,"preview":false}, "spent":[], "open":[]}
```

## Two ways to work
- **Step by step (default):** stop at every gate.
- **«تا آخر برو»:** set `autopilot: true`. Choose storyline and style yourself, write down why in the file, and go through to the preview. Still stop before: any paid or cloud step (with the cost), sending the owner's text to an online service, downloading a model, or cloning a voice. Autopilot gates are marked `auto` in `approved`, never `true`.

## Changing something later
Find the earliest stage the change touches and redo only from there: wording → 1 (then new voice lines only for changed lines); look → 2; pronunciation or speaker → 3; timing, colour, text position → 4. Say what will be rebuilt and what stays before doing it. Keep the old output; name versions `_v2`, `_v3`.

## Never
- Invent facts, numbers, quotes or logos. Claims come from the owner's text or a source with a link in `01_story.md`.
- Say a voice sounds good or a video looks right without checking what can be checked; listening and taste belong to the owner.
- Mix two render engines in one piece, or render the full video before the preview was looked at.
