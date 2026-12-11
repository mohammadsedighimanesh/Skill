# Remotion template (book-to-video)

Reusable: `theme.ts` (fill from 00_visual-style.md), `lib.ts` (word-level `cue()`, motion-language eases),
`components/Backdrop.tsx` (living sky texture tier), `ui.tsx` (Glass, KWords kinetic text, Pill),
`gfx.tsx` (Ray, Sun, Molecule, WavePath, Eye, glow defs), `Subtitles.tsx`, `Main.tsx` (scene groups,
0.4s crossfade, 3% push-in, background blending).

Per episode: write `src/scenes/scenes.tsx` from the shot list (one component per camera set-up) —
`scenes.example.sky.tsx` is the worked example; copy its patterns, not its content. Then set the
`SCENES` table in `Main.tsx`.

Timing: `python ../../scripts/build_timeline.py ... --out src/timeline.json` (plan mode before narration,
audio mode with Whisper word timestamps after). Style frames: `node scripts/stills.mjs out t1 t2 ...`.
