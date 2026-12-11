# Skill map — which skill does what in book-to-video

Read once per project. "Use" = the part of the skill to follow; "Gives" = what must exist after.

## Film studio (screenplay and decoupage)

| Skill | Use | Gives |
|---|---|---|
| `sw-story-structure` | Treat an episode as a short 3-act piece: inciting question (act 1), progressive complication — each step of the mechanism raises the next question (act 2), crisis = the misconception, climax = the "aha" (the core idea clicks), resolution = recap. | Act/turn outline at the top of `03_script_E01.md` |
| `sw-scene-craft` | Each scene of the script has a value turn (confused → clear, wrong guess → corrected), beats, and an image system (one recurring visual motif per episode, e.g. the light ray). | Beat list and "value: from → to" per scene |
| `direct-scene-breakdown` | Events of the episode: initial / main / final event; the ONE moment the viewer must not miss (the aha). Bits = shot groups. | "Main event" line + bits per scene in `04_shotlist_E01.md` |
| `shotlist-and-visual-breakdown` | Shot purpose (geography, reveal, detail, transition, continuity insert), single dominant subject, asset list, continuity notes, prompt handoff rows. | Shot list table + asset list |
| `camera-framing`, `camera-lens-and-movement` | Translate to the virtual camera of a 2D/2.5D motion piece: scale (wide = context, close = detail), push-in for importance, pull-out for reveal, parallax depth, rack focus (blur) to switch attention, motivated moves only. | "Camera" column in the shot list |
| `filmguard` | Continuity of the recurring motif, colour meaning and screen direction across shots; cost gates. | Ledger lines in `skills_log` |
| `continuity-check`, `video-qa` | Plan-level and render-level sweeps across cuts. | Findings in `qa_E01.md` |

## Motion studio (direction, build, polish)

| Skill | Use | Gives |
|---|---|---|
| `motion-art-direction` | Tone matrix cell (teaching = calm-soft or calm-sharp), motion personality (Premium/Corporate), the motion-language spec (easing, base unit, transition family, stagger, intensity, holds), hero/support/texture hierarchy, restraint list, consistency check before render. | `02_brief_E01.md` |
| `motion-design` | Director patterns and scene recipes for explainers. | Notes in brief/storyboard |
| `visual-style` | One `00_visual-style.md` per book (colours with roles, type, layout, motion, mood); every episode reuses it. | `00_visual-style.md` |
| `explainer-video` | Arc and runtime shares, VO timing math (re-measured for Persian engine), one analogy per episode, storyboard maps every VO line to a visual, caption rules, stills → verify → encode loop. | Script timing table; verify loop |
| `motion-video-director` | §2 storyboard + style board, §2b fast preview loop (contact sheet after every change), §3 one idea per shot and reading time, §4 intensity level 3 (educational), §7 principles, §8 colour 60-30-10 + contrast, §9 sound trio and mix, §10 VO script block, §11 "go 3D when it matters" (2.5D pop on the aha), §12 kinetic type, §15 QA. | Storyboard, style frames, preview sheets, QA |
| `kinetic-typography` | Titles and keyword reveals: mask reveal by line/word, blur-in, stagger 40–70 ms, ≤ 800 ms total; Persian: split by word, never by letter (joined script). | Title and keyword components |
| `diagram-animation` | Progressive disclosure nodes → edges → labels, highlight active / dim rest, flowing connectors, hold 0.5–1.5 s. | Diagram scenes |
| `chart-animation` | Comparisons and numbers: bar grow from baseline, count-up with easeOutCubic, exact final values. | Chart scenes |
| `manim` | Only for real mathematics (equations, geometry); render to a clip and place it. | Clips in `assets/` |
| `web-animation-skills:glassmorphism` | Glass cards: backdrop blur, edge highlight, inner specular, soft shadow, readable contrast. | Glass component |
| `animation-principles` | Easing, anticipation, follow-through, arcs; fix stiff or floaty moves. | Applied in build |
| `remotion-official-best-practices`, `remotion-create` | Project setup, fonts, audio, sequences, calculateMetadata, deterministic frames. | Remotion project |
| `remotion-captions`, `caption-animation` | Subtitles from word timestamps; size and position from settings; optional active-word highlight. | Subtitle component |
| `earshot`, `sfxwright`, `openverse-sfx` | Soft whoosh on scene changes, gentle pop on reveals, riser into the aha; nothing on every word (intensity 3). | `assets/sfx/` + manifest |
| `remotion-render`, `video-delivery-specs` | Final encode, loudness, delivery checks. | `E01_vN.mp4` |

## Image prompts
`cinematic-image-prompting`, `ai-image-prompts-skill`, `gpt-image-prompt-library` → one prompt file per image using `reference/image-handoff.md`, run by Codex or the user's tool, saved to the exact path. Paid connectors only after a clear yes.
