# Fix-package folder for Codex (or any image tool)

WORKSHOP_YYYY-MM-DD/
  AGENTS.md      English rules: edit nothing outside this folder; per subfolder read prompt.txt + پذیرش.md,
                 use image1_اصلی.png as base canvas (keep camera, set, unchanged people), use image2.. as refs,
                 save خروجی_v1.png (next _v2…, never overwrite), same size as image1, self-check against پذیرش.md,
                 write گزارش_codex.md (what changed, what is uncertain). Project rules copied in.
  00_فهرست.md   table: folder, shot, fault, status (در انتظار Codex)
  NN_Sxx_SHyyy/  image1_اصلی.png, image2_<ref>.png…, prompt.txt, پذیرش.md

After return: Claude reviews each output independently with frame-continuity-review (side-by-side with refs,
equal scale) → PASS: archive old 01_قاب_آغاز.png, install new; rebuild Blender for that shot if blocking changed;
update status, progress table, journal. FAIL: write exact fault back into the subfolder for v2.
