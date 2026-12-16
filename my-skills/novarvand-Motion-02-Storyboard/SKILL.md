---
name: novarvand-Motion-02-Storyboard
description: "نوآروند، موشن‌گرافیک، مرحلهٔ ۲: انتخاب سبک (شیشه‌ای، اپلی، مینیمال، سینمایی، وایت‌برد، کاغذی، سه‌بعدی، داده، تایپوگرافی) و استوری‌برد نما به نما با قاب نمونه. Picks the visual style and builds the shot table plus 3-4 real style frames before any animation. Triggers: استوری برد موشن، سبک موشن، موشن شیشه‌ای، گلس موشن، طرح اپلی موشن، قاب نمونه؛ motion storyboard, style frames, glass motion style. Not for film storyboards (film-studio) or web pages (novarvand-Frontend-Design)."
---

# Novarvand - Motion - 02 - Storyboard

Input: approved `01_story.md`. Output: `02_storyboard.md`, `02_frames/`, and `style` in `state.json`.

## Show first (Persian, one line)
«نوآروند، موشن، مرحلهٔ ۲ از ۴: استوری‌برد و سبک | قبلی: `novarvand-Motion-01-Story` | بعدی: `novarvand-Motion-03-Voice`»

## Step 1 - Style
If the owner named one («شیشه‌ای بزن»), use it. Otherwise show the Persian list from [references/styles.md](references/styles.md) and recommend two that fit the story, with one reason each. A reference picture or video from the owner wins over the list: describe its colour, light, type, shape and rhythm in numbers, and take the manner, not the artwork.

Read the chosen style's row and open at most two of the skills named there.

Before locking the look, read [references/look-rules.md](references/look-rules.md) (how to avoid the generated look).

Lock in the file: 5 colours with hex and role, 1-2 typefaces (Persian font with the needed weights, licence noted), corner radius, line weight, depth, one easing family, one transition family, how much moves at once. Every adjective becomes a number.

## Step 2 - Shot table

| نما | خط‌ها | زمان | قاب و ترکیب | حرکت اصلی | ورود / خروج | متن روی تصویر | صدا |
|---|---|---|---|---|---|---|---|

- Give every shot a one-line picture brief: «بیننده **[شیء]** را می‌بیند که **[کار]** را در **[جا]** انجام می‌دهد و **[ایده]** معلوم می‌شود». If the brief only describes boxes and labels, rethink the shot.
- Cut the film where the thought changes, not at equal lengths. Usually 4-8 seconds a shot; one long shot that transforms is often better than three cuts.
- One hero in a frame. Say where the eye is at the end of a shot and start the next one there.
- Choose the link between shots on purpose: match, push, morph of the same object, or a clean cut.
- Right-to-left: Persian text enters and reads from the right; timelines and arrows follow the reading direction unless the subject says otherwise (graphs keep the usual axis).
- Text on screen: at most 6-8 words, held at least 0.3 s a word plus 0.5 s. Captions are separate and do not repeat it.
- Keep text inside 90% of the frame; for 9:16 keep clear of the top 12% and bottom 22%. In pixels: 16:9 (1920×1080) text inside x 96-1824, y 72-988; 9:16 (1080×1920) inside x 72-1008, y 140-1700.
- In the shot, things appear in the order the voice names them: first the ground or frame, then the main shape, then the highlight on the word, then a 0.8-1.2 s hold.

## Step 3 - Style frames
Make 3-4 **real still frames** in the engine that will be used later (opening, the turn, the densest shot, the ending), with the real Persian words and fonts. Run the «two-second test» on each: hide the text; the picture alone must still show the tension of the shot. Look at each picture yourself: letters joined and in the right order, nothing cut, contrast of at least 4.5:1 for text, glass readable over its brightest background. Fix before showing. Frames are made with code for free; generated pictures need the owner's yes with the cost.

## Gate
Send the frames and the table. Ask: «سبک و نماها تأیید است؟» After yes set `approved.storyboard`. A new style later means new frames, not a new story.
