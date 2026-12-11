---
name: book-to-video
description: "Turn a book (or any long text) into Persian teaching videos, chapter by chapter. Acts as the director: it owns intake, the concept map and full-coverage teaching, and at every production stage it opens the system's film and motion skills (story structure and scene craft, decoupage and shot list, motion art direction, explainer pipeline, kinetic typography, diagram and chart animation, glassmorphism, captions, sfx, Remotion) and must produce their deliverables. Image prompts go to Codex or another tool with exact save paths; narration engine and subtitles are chosen at intake. Use for: کتاب به ویدیو، فصل کتاب به موشن، ویدیوی آموزشی از کتاب، درس دادن فصل با موشن‌گرافیک، book to video, chapter to explainer, teaching video from a book."
---

# book-to-video — کتاب به ویدیوی آموزشی موشن‌گرافیک

Goal: a viewer who watches the episodes of a chapter understands the whole chapter, as if a great teacher explained it with a studio-grade motion piece. Not a summary, not "key points only", and not a home-made animation.

**This skill is a director, not a do-it-all.** It owns what no other skill owns: the intake, reading the book, the concept map, full coverage, Persian language rules and the handoffs. Every production craft — screenplay, decoupage, art direction, motion, typography, diagrams, captions, sound, render — is done by opening the specialist skill named in the stage table and following its method and output contract. Writing scenes "by feel" without the named skill is a defect.

Speak to the user in Persian. Keep file names, code and commands in English. `filmguard` is active at every stage (continuity, cost control, no paid retries). Follow the Persian report rules (reports in `گزارش‌ها/`, append-only `پرونده_پروژه.md`).

## 0. Intake (always first, never skip)

Read `reference/intake.md` and ask every question that has no answer yet in ONE message, with the default next to each (voice engine, subtitles on/off + size + position, image tool, style, length, approval mode, paid services). Save `<project>/00_settings.json` and `00_تنظیمات.md`. Never guess a setting the user can choose. If the settings file exists, read it and the journal and continue from the last finished stage.

## How skills are used (mandatory)

- Open each stage's skills with the Skill tool (Codex: read `~/.claude/skills/<name>/SKILL.md`) **at the start of that stage**, not from memory. Open only that stage's skills.
- Produce the deliverable that the skill itself defines (its table, spec, checklist, verify loop). The deliverable goes in the episode folder with the file name in the table below.
- Log every stage in `ch01/skills_log_E01.md`: stage · skills opened · deliverable path · what of the skill's checklist passed/failed. A stage with no log line is not done.
- If a skill's advice conflicts with this skill, Persian/RTL and full-coverage rules here win; otherwise the specialist skill wins on its craft.
- The full map of which skill does what, and which part of it to use, is in `reference/skill-map.md`. Read it once per project.

## Stages, skills and gates

| # | Stage | Skills to open (first = lead) | Deliverable | Gate |
|---|---|---|---|---|
| 0 | Intake | this skill | `00_settings.json` | answers |
| 1 | Concept map, episode split | this skill (`reference/pedagogy.md` §1) | `01_concept_map.md` | **G1** |
| 2 | Creative brief + motion language | `motion-art-direction`, `motion-design`, `visual-style` | `02_brief_E01.md` (one-line intent, tone cell, motion personality, filled motion-language spec, hierarchy, restraint list) + `00_visual-style.md` once per book | with G2 |
| 3 | Teaching screenplay (AV script) | `explainer-video` (arc, VO timing), `sw-story-structure` (episode arc as acts/turns), `sw-scene-craft` (beats, value turn per scene), `motion-video-director` §10 (paste-ready VO block) | `03_script_E01.md`: scenes → beats → two columns «گفتار | تصویر», line IDs, word count and timing math, one running analogy | **G2** |
| 4 | Decoupage / shot list | `shotlist-and-visual-breakdown` (lead), `direct-scene-breakdown` (events, the one moment not to miss), `camera-lens-and-movement` + `camera-framing` (virtual camera: push-in, parallax, rack-focus, scale) | `04_shotlist_E01.md` + `04_shots_E01.json`: per shot purpose, hero/support/texture, virtual camera, transition, sfx, subtitle-safe area, asset need | with G2 |
| 5 | Storyboard + style frames | `motion-video-director` §2–4 (storyboard, style board), `explainer-video` (one idea per scene), `web-animation-skills:glassmorphism` (glass cards) | `05_storyboard_E01.md` + 3–4 rendered style frames `render/styleframes/*.png` | **G3 style approved** |
| 6 | Assets | `cinematic-image-prompting` / `ai-image-prompts-skill` (prompts for Codex), `reference/image-handoff.md`; sfx: `earshot`, `sfxwright`, `openverse-sfx`; music: `elevenlabs-music` (paid) or none | `06_prompts/IMG_*.md`, `assets/` with a PASS/FAIL index | **G4 images present** |
| 7 | Narration | `reference/voice.md`; `elevenlabs-text-to-speech` if chosen (paid: cost first); `motion-video-director` §5 VO intake (Whisper word timestamps, diff vs script) | `audio/E01/narration.wav`, `timing.json` with **word-level** times | **G5 user listens** |
| 8 | Motion build | `remotion-official-best-practices` (+ `remotion-create` for setup), `kinetic-typography` (titles, keyword reveals), `diagram-animation` (progressive node→edge→label reveals), `chart-animation` (numbers, comparisons), `manim` (math only), `glassmorphism`, `remotion-captions` / `caption-animation` (Persian subtitles), `animation-principles` (easing, follow-through) | `video/E01/` Remotion project | — |
| 9 | Preview loop | `motion-video-director` §2b (contact sheet per scene after every change), `explainer-video` verify loop | `render/previews/sheet_*.jpg`, 20–30 s preview mp4 | **G6 preview approved** |
| 10 | QA | `video-qa`, `continuity-check`, `filmguard` Gate C/D, `reference/qa.md`, `motion-art-direction` consistency check | `render/qa_E01.md` PASS/FAIL/UNVERIFIED | — |
| 11 | Mix, render, delivery | `remotion-render`, `motion-video-director` §9 (sound mix) + §15 (delivery QA), `video-delivery-specs` | `render/E01_vN.mp4`, `.srt`, thumbnail prompt, report | — |

In `approval: fast` mode stop only at G1, G3 and G6; always stop for anything paid.

Tools shipped with this skill: `template/` (Remotion base: living backdrop, glass, kinetic words, light ray, subtitles, scene groups — see `template/README.md`; scenes are written per episode from the shot list, `scenes.example.sky.tsx` is a worked example), `scripts/build_timeline.py` (plan timing before narration, Whisper word-level timing after), `template/scripts/stills.mjs` (style frames / preview stills in one bundle), `scripts/tts_moss.py` (local voice).

## What this skill adds on top of the specialist skills

### Full coverage (stage 1, checked at 3, 4 and 10)
Every concept of the chapter appears in `01_concept_map.md` with an owner episode, and in the end each concept is **said** (line IDs) and **shown** (shot IDs). The specialist skills' "one core idea, cut scope" rule applies per scene, never to the chapter: nothing from the chapter is cut, it moves to another episode.

### Teaching arc for an episode (maps onto `explainer-video`'s arc)
Problem → *hook question the viewer actually has*; Stakes → *why it matters / what is confusing*; Solution → *the core idea in one line*; How it works → *step by step, one running example and ONE analogy for the whole episode*; then **misconception check**, **recap** (visual summary of the same diagram built during the episode) and **one review question**. Details in `reference/pedagogy.md`.

### Persian rules
Spoken-formal Persian, sentences ≤ 18 words, ZWNJ correct, numbers as spoken in narration and Persian digits on screen, RTL layout (reading order right→left, arrows of "before→after" point left), Vazirmatn (or the bible font), no Latin text on screen unless it is the subject. VO pace for planning: measure the chosen engine (MOSS ≈ 100 wpm, human ≈ 120–130 wpm), not the English 140 wpm.

### Visual quality bar (checked at G3 and in QA)
- A **motion-language spec** from `motion-art-direction` exists and every shot obeys it (one easing family, base time unit, one transition family, stagger rhythm, hold discipline).
- Each shot has exactly one hero, a virtual camera move (slow push 1–3 %, parallax layers, or a motivated reframe), and depth (background texture layer + midground + foreground glass/hero).
- Diagrams build progressively in sync with the word that names them (word-level timing, never character-count estimates). Nothing stays fully static for more than ~3 s; no half-empty frame waiting for narration.
- The recap reuses the episode's own diagram (visual continuity), not a new slide.
- Style frames are approved before any full build. If they look like slides, it is not done.

### Subtitles
From settings: on/off, size (medium 46 / large 58 / xlarge 70 px at 1080p), position (bottom / lower-middle), optional active-word highlight. Built with `remotion-captions` / `caption-animation` from the same word timing as the visuals. The subtitle band is a keep-out zone in the shot list.

## Project layout

```
<book-slug>/
  00_settings.json  00_تنظیمات.md  00_visual-style.md  00_series_bible.md
  ch01/
    01_concept_map.md
    02_brief_E01.md  03_script_E01.md  04_shotlist_E01.md  04_shots_E01.json
    05_storyboard_E01.md  06_prompts/IMG_*.md  skills_log_E01.md
    assets/{book,generated,icons,sfx}/   audio/E01/   video/E01/
    render/{styleframes,previews}/  E01_vN.mp4  E01_vN.srt  qa_E01.md
  گزارش‌ها/
```

## Division of work
- Claude: reading, concept map, all planning deliverables via the named skills, prompts, narration runs, Remotion code, preview loop, QA, reports.
- Codex (or another agent): image generation from `06_prompts/*.md` saved to the exact paths; optionally parallel scene builds (give it this file, the brief, shot list and storyboard).
- User: gate approvals, listening, paid decisions, own voice recording if chosen.

## Hard rules
- Full coverage over brevity. Facts from the book; outside additions marked and checked.
- No paid call, upload or new model download without a clear yes; no automatic paid retries.
- Never build the full episode before the narration is final (motion-video-director rule); style frames and the shot list can be made before.
- Copyright: if the book is not the user's, remind them once that publishing needs permission.
- Report honestly what was not checked (e.g. "I cannot listen to audio").
