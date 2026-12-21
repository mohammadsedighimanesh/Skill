# Local project contract

Use MOTION as the project motion directory. Keep state.json and brand.json there. On migration merge the fanoos namespace without erasing any legacy values. Read series_map.json as an ordered list, leaving existing chapter numbers intact. Keep introductions separately keyed. In state.fanoos store pipeline, status, current_episode, episodes keyed by chapter-qualified ID with revision, mode, paths, source hashes, decisions, approvals, blocks, costs and next step. Record both the operator and a timestamp for every actual approval.

Tool selection lives at brand.tools.{scene_image,voice,motion,face_video,export}. Store tool, model, settings, paid, cost_note, who, sent_online, approved_at. Null means unknown. Keep service identifiers local and credentials outside the file. A missing tool used only by a later step is not a reason to interrupt writing. Store series, brand, roles, fonts, palette, voice chain, verified watermark, plate and signature paths, channel and public site addresses in the project. Verify the source package using its documented checker and copy only the required approved assets. Verify checksums again before delivery. See the sibling 06-Export references/contract.md for the exact schema.

Route only explicit Fanoos work and marked projects here. Resolve other skills at the current skills root first and the configured shared specialist directory next. Never auto-install dependencies. Open the target sibling by full name:
0 fanoos-Motion-00-Studio
1 fanoos-Motion-01-Plan
2 fanoos-Motion-02-Script
3 fanoos-Motion-03-Storyboard
4 fanoos-Motion-04-Voice
5 fanoos-Motion-05-Build
6 fanoos-Motion-06-Export

For the offline HTML use python -B scripts/map.py MOTION NEW_FILE.html. Preserve the prior map before replacing the project display with the validated new file. The table is populated only from public-facing tool fields. Review any free text before sharing.

