# Episode image lock (قفل تصویری قسمت)

Rule of CinaTech since 2026-12-18, written at the owner's request after a children's episode made in Vivix changed a puppet's costume colour in the middle of production and a character jumped from a bench to another person without walking there.

**Principle.** Every still image the episode needs is made, checked and approved for the whole episode before the first video clip of that episode is made. After the lock nothing in a frame may change silently: not a costume, a colour, a finger, an eye, a body size, an object in the room or the place where somebody stands. Video is made only from locked frames. This applies to every video model (Vivix, HappyWan, Higgsfield, Kling, MiniMax H3 or any other) and to children's programmes in particular.

The rule is used by `cinatech-03-assets` (part 1), `cinatech-05-previs` (part 2), `cinatech-06-image` (parts 3-5) and `cinatech-07-video` (part 6). The locked-set skills (`locked-set-keyframes`, `locked-set-vivix`) follow it too.

## Part 1 — identity spec of every character and object (cinatech-03-assets)

The bible of each asset is a measurable spec, not a description. One `bible.md` per asset with these sections, every value explicit:

1. **Body and size.** Height (in heads and in cm, or relative to a named object), head-to-body ratio, build, and the size of the character next to every other main character (one comparison line each). For puppets and cartoon figures: proportions of head, body, arms, legs.
2. **Face.** Eye count, shape, colour (hex), size and spacing; eyebrows; nose shape and size; mouth and teeth; ears; skin or fur colour (hex); marks, freckles, scars and on which side.
3. **Hands and limbs.** Number of fingers on each hand (cartoon figures often have 4: write it), nails, gloves; number and shape of legs and feet; tail, wings, horns, antennae if any.
4. **Hair or fur.** Shape, length, parting side, colour (hex), accessories.
5. **Costume per state.** Every garment and every part of it (collar, buttons with their count, pockets, belt, shoes, hat, pattern) with its hex colour and material. One section per costume state: `costume_A`, `costume_B` ... Each state gets its own sheet and its own lock.
6. **Hand-held objects** that belong to the character (bag, stick, toy) with size and colour.
7. **Things that must never appear** (wrong finger count, glasses, second tail, logo).

Objects and locations get the same treatment: every object in the room is listed with count, size, colour (hex), material and its fixed place (`BIBLE/objects.md` style, also outside a locked set). Nothing may appear, disappear, move, grow or shrink unless the script says so.

`03_assets/palette.csv` holds every colour of every asset in one place: `asset_id, state, part, hex, tolerance_deltaE`. The default tolerance is ΔE2000 ≤ 5 (a difference the eye does not notice at normal viewing); the owner may set a stricter value per part.

Sheets made in this hub: character turnaround (front, side, back, three-quarter), expression sheet, hand sheet (both hands, fingers counted), costume sheet per state, size line-up of all main characters side by side, location reference from every planned camera side, prop sheet. Every sheet is reviewed against the spec item by item before lock.

## Part 2 — state of everything, shot by shot (cinatech-05-previs, board)

`05_previs/shot_states.csv`, one row per entity per shot per moment. It is written from the locked script and shot list and checked against the Blender layout. Columns:

| Column | Meaning |
|---|---|
| `scene` | scene id, e.g. `SC03` |
| `shot` | shot id, e.g. `SC03-SH004` |
| `order` | running number of the shot in the edit order |
| `moment` | `start` or `end` of the shot |
| `entity` | asset id of a character or object, e.g. `ASSET-CHR-01` |
| `state` | asset version and state, e.g. `ASSET-CHR-01@v2/costume_A` |
| `mark` | where it is: a named mark from the Blender layout (`bench_left`, `door`) or `x,y` in metres |
| `pose` | `sitting`, `standing`, `walking`, `lying` ... |
| `holding` | what is in its hands, `none` if empty |
| `action` | for an `end` row: what happens during the shot that explains every difference from its `start` row |
| `path` | for a change of `mark` inside a shot: the route walked, e.g. `bench_left>middle>table` |
| `cut` | for a `start` row: `continuous` (default) or `time_jump:<reason approved by the owner>` |

Rules checked by `scripts/check_continuity.py states`:

1. **No jump between shots.** In the same scene, for every entity present at the end of shot N and the start of shot N+1, `state`, `mark`, `pose` and `holding` are equal. A difference is allowed only when the start row of N+1 says `cut=time_jump:<reason>` and the owner approved it.
2. **No teleport inside a shot.** If `mark` changes between start and end of the same shot, `path` must name the route and `action` must say the movement. Otherwise a bridge shot is planned: the character is shown walking (or the movement is shown another way) from the old mark to the new one.
3. **No silent change inside a shot.** Any difference of `state`, `pose` or `holding` between start and end of a shot must be explained in `action` (for example `takes the cup from ASSET-CHR-02`).
4. **No appearing or vanishing.** An entity present at the end of shot N and missing at the start of shot N+1 of the same scene, or the other way round, is reported; it is accepted only with an `action` (left, entered) in a neighbouring shot.
5. **Costume changes are planned.** A change of costume state is visible in this table with the shot where it happens; it never happens without a row that says so.

The owner reads this table as a Word summary (one line per shot: who is where, in what, holding what) and approves it before any frame is ordered.

## Part 3 — all frames of the episode first (cinatech-06-image)

1. The order list covers **every shot of the episode at once**, whatever model will animate it: start frame, end frame (where the mode uses one), bridge frames, clean plates, and the frames of continuous chains (see part 6).
2. Each frame prompt is built from `shot_states.csv` (who, where, which state, holding what) plus the locked sheets and plates. A frame shows exactly the state of its row.
3. The end frame of shot N and the start frame of shot N+1 are made as a **pair** and reviewed side by side: same place, same pose, same costume, same objects, same light, unless the table says `time_jump`.

## Part 4 — checks of every frame before approval

Reviewer is not the maker. For each frame:

1. **Identity spec** item by item against `bible.md`: finger count on each visible hand, eyes, nose, mouth, ears, hair, size relative to other characters and to known objects, every costume part.
2. **Colour**: `scripts/check_continuity.py colors` measures ΔE2000 of each listed part (box in `05_previs/color_boxes.csv`) against `palette.csv`. Over tolerance is FAIL.
3. **Objects**: every object of the location bible is where it should be, with its count and size; nothing extra.
4. **Blender**: framing, camera, character marks and object scale match the layout render of that shot (overlay or side-by-side). Locked set: room pixels unchanged against the plate.
5. **Neighbour pair**: end of N against start of N+1 (part 3.3).
6. Fix stiff or broken images (frozen faces, melted hands, wrong eyes, broken edges) before approval, as a new version.

## Part 5 — the lock

1. `06_image/episode_board_vNN.docx`: the whole episode in edit order, one row per shot with its start and end frames next to each other, the costume state and the relevant sheet thumbnails. The owner sees the whole episode at once.
2. On the owner's yes, every frame is hashed and recorded; `state/project_state.json` gets `episode_image_lock` with version, date, frame count and the hash of the manifest.
3. After the lock any change goes through a **change request**: name what changes, list (from `shot_states.csv`) every shot that shows it, regenerate and re-review all of them, mark every take made from the old frames STALE, and lock a new version. Nothing is changed in one shot only.

## Part 6 — video only from locked frames (cinatech-07-video)

1. Gate: no clip of the episode is ordered before `episode_image_lock` exists. A missing or STALE frame blocks the clip.
2. Continuous chains: the start frame of the next clip is planned and locked in part 3 like every other frame. After the take is made, its real last used frame is compared with that locked frame (identity spec, colour ΔE, mark, pose, holding). If it matches, either may be used and the owner chooses; if not, the take is rejected or the owner decides; the locked frame never drifts.
3. Every take is checked on several frames (start, middle, end, and every frame where a hand or face is large) for the same identity spec and colour boxes. Colour or costume drift inside a take is FAIL.
