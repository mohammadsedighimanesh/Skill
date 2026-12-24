# کنترل هدف و حرکت در فیلمنامه (purpose and movement audit)

Owner rule, 2026-12-24, in the owner's words: «تو هیچ فیلمنامه‌ای نباید صحنه‌ای بدون دلیل توی فیلم رها بشه، یعنی بدون مقصد باشه، بدون تکلیف باشه. هر صحنه یه تکلیف یا یه مقصدی داشته باشه یا یه حرکتی یا یه کاری بخواد انجام بده … از اول کنترل بشه.» and «افراد … چه جلو چه عقب میرن، یهو ثابت نشن. مسیرشون درست باشه … جمعیت یا حیوان یا هر چیزی که اونجا وجود داره بی هدف نباشه.»

This audit runs on every screenplay the hub reads or writes, before the shot list is accepted and before Gate A. A finished screenplay brought by the owner gets it too. It is our own lesson from E001 (31 findings in a script that had already passed three review rounds for dialogue, continuity and arithmetic).

## Two questions

1. **Every scene has a job.** For each scene write one line: what is different at its end (something is done, decided, learned, lost, or someone arrives or leaves), and what it hands to the next scene. A scene with no such line is reported to the owner as a candidate to cut or merge; do not cut it yourself.
2. **Every mover in the scene has a job.** A mover is any person, group (crowd, companions, soldiers), animal, or carried or moving object (load, weapon, garment, food, dust). For each one, in each scene where it is present, the text must give or clearly imply:
   - where it comes from (or that it is already there, and since when),
   - why it is there: its task or goal in this scene,
   - its path, and every stop or turn with a visible cause,
   - its end state: where it is and what it holds when the scene ends, or where it exits to.

## What counts as a hole

| Code | Hole |
|---|---|
| a | Left standing with no stated reason or task. Standing still is allowed only with a stated job (guards holding a line, a king who refuses to rise) |
| b | Present in one scene and unaccounted for in the next: where did it go, how did it get here |
| c | Moving with no origin, no destination or no reason |
| d | Geography contradicts itself: sides, distances, which way the sun and the shadows fall, who stands between whom |
| e | The script sentence and the shot note disagree on who moves where |

Typical finds: a load set down and never picked up; a child forgotten while a danger is on stage; an animal that lies down and never leaves, then "arrives" again; a crowd that climbs with loads to no stated place; bystanders who close in at night and "arrive from below" next morning; a raised hand never lowered; a blocker placed on the wrong side of the road.

## Method

1. Read the script scene by scene in film order with the shot list beside it. Do not fix dialogue in this pass.
2. Fill the movement ledger, one row per mover per scene: `scene, mover, kind, from, purpose, path and stops, end state, status`. Status is `OK` or a finding number. Save it as `01_development/movement_ledger_vNN.csv`.
3. Write each finding: scene, line or shot ID, who or what, the problem in one sentence, the smallest fix, the shots it touches, and a class:
   - `CLEAR`: the text or the shot notes already imply the answer; fix by a description sentence.
   - `AMBIGUOUS`: two readings; choose the one the shot notes and accepted takes support, and say so.
   - `OWNER`: the text gives no destination or task and one would have to be invented, or the fix changes what the audience sees. Offer one recommended option; never write it in as decided.
4. Smallest fix first: a description sentence, then an addition to an existing shot note, and only last a new shot (owner decision, because it adds time and cost). Never add or change a spoken line here.
5. Second pass by another agent: give it the script and shot list and the five hole codes, not your findings. Merge the two lists afterwards. In E001 the two passes overlapped on the big holes and each found about a third the other missed.
6. Show the owner the merged findings with the proposed text in place; apply after the owner's answer; send the new revision to the reviewer; then Gate A.
7. Carry the result forward: the ledger is the input for step 7 of the shot-list rules (path of every person in every shot row) and for the motion map in `cinatech-05-previs`. Geography questions that the text cannot settle (an overview map, where a rock stands relative to an accepted take) are listed for the Blender guide, not solved by wording.

## Acceptance (part of Gate A)

- Every scene has its one-line job.
- Every mover in every scene has a ledger row with origin, purpose, path and end state, and no row is left as a hole without either a fix in the text or an owner decision recorded as "left open".
- No mover's end state in one scene contradicts its start in the next scene where it appears.
- The second reviewer has made an independent pass and has read the revision that contains the fixes.

If the owner chooses to leave a hole open (an ellipsis), record it in the ledger with the owner's decision and date; it is then not a failure.
