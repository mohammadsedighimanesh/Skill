# Look rules: a film, not slides

Collected 2026-12-16 from two open-source skills: `explainer-video` by iart-ai (the section «The look: a film, not slides»)
and the director playbook of doorlessai/explainer-video (MIT, rewritten here). Use with the style row from `styles.md`.

## What makes a motion video look «generated»
A dark navy or black ground with a blue, purple or neon accent and a glow; a small diagram in the middle; a sentence
under it; a step number in a corner; three identical rounded boxes. Each of these is allowed only if the subject asks for it.

## Rules
1. **Ground and colour come from the subject.** Choose light or dark for this subject, then one accent from the subject
   or its brand. Alternate light and dark scenes on purpose (a bright room, a sky, long afternoon shadows, a lit model),
   not dark by habit.
2. **A physical picture instead of a dashboard.** Turn the idea into an object doing something in a believable place:
   a tank draining through valves, a tower rising through clouds, a paper boat on a dark sea. Boxes and progress bars
   only when the subject is software.
3. **The subject fills the frame.** About 80% of the width and 60-70% of the height. Labels small, beside it. If a frame
   shows more empty ground than subject, move the camera in. Code on screen: font size about
   `0.8 × frame width / (0.6 × longest line in characters)`, at most about 72 px at 1080p.
4. **No chrome.** No `01 / 05`, «مرحلهٔ ۲», corner tags, chapter labels or progress bars.
5. **Type budget.** One big phrase or number and at most one short supporting line per beat, about six words, large.
6. **One stage for the whole film.** Keep the object where the mechanism happens on screen from first to last; the inner
   parts open inside it or the camera moves into it. A new layout per step reads as slides.
7. **Motion carries across cuts.** What has arrived keeps working while the next thing enters; an element of one beat
   becomes the start of the next (it shrinks to a corner, the camera pushes into it, it turns into the next shape).
8. **The camera has a reason.** Move to show scale or change the viewer's relation to the object; hold still when the
   moment needs weight. No floating just to keep pixels busy.
9. **Two-second test.** Hide all text for two seconds: light, scale and action must still tell the tension.

## Ideas into pictures
| Idea | Picture |
|---|---|
| cause and effect, a pipeline | packets travelling along a line between stations |
| before / after, A versus B | a split stage, opposing colours |
| growth or crash over time | a line drawn with a moving tip and the value beside it |
| geography, supply | a map, a route arc, pins |
| layers of a system | an isometric stack or layers pulled apart in depth |
| software, terminal | one window, typed text, cursor zoom |
| chance, compounding | many dots falling into buckets (seeded, the same every render) |
