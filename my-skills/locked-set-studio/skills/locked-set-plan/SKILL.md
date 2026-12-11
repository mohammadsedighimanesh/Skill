---
name: locked-set-plan
description: Part 1 of locked-set-studio. Turn a script into 5 s clips with start/end states, bridge clips for every change of place, an object bible (counts, sizes, shapes) and a Blender room+camera layout per framing. Use before making any keyframe for a locked-set film.
---

# Locked Set — Plan

Shared tools: `../../scripts/` (inside locked-set-studio).

1. **Shot list:** split each scene into 5 s clips. Per clip: ID, start state, end state, timed action (0–1.5 s, 1.5–3.5 s, 3.5–5 s), camera (LOCKED unless the script says otherwise), which framing it uses. Every relocation of a character gets its own bridge action (walk, crawl, turn) — nobody teleports.
2. **Object bible** `BIBLE/objects.md`: every still object with count, size, shape, colour, position relative to other objects (e.g. "ONE small single window, two panes, curtain each side; ONE wicker basket left of the shelf; LOW rounded shelf on short feet"). Compare with earlier episodes/scenes; one look per object for the whole film.
3. **Blender layout** (position only, never final look):
   - Build walls, window, bed, shelf, rug, door at real sizes from the bible.
   - One camera object per locked framing; fixed lens; save the .blend.
   - Character proxies (simple capsules/blocks at correct height) placed for each keyframe.
   - Render `BLENDER/<clip>_<start|end>_layout.png` plus an outline pass.
   - Gate: print `matrix_world` and `lens` of each framing camera for all its keyframes — must be identical.
   - Shapes in the final art come from the bible, not from the Blender blocks.
4. **Gate PLAN:** shot list covers every story beat, bridges exist, bible complete, layout renders present. Give the owner the list for approval before Part 2.
