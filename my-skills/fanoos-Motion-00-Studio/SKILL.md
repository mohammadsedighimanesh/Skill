---
name: fanoos-Motion-00-Studio
description: "فانوس موشن، ادامهٔ فانوس، نقشهٔ فانوس را نشان بده. Fanoos workflow, project resume and offline pipeline map. Use to select a chapter, revision and next gate. Not for unrelated motion projects or automatic publishing."
---

# Fanoos workflow, project resume and offline pipeline map

## Recover before routing
Use an explicit project path or the closest root containing motion/brand.json with pipeline=fanoos-Motion. Never take over another workflow simply because motion/state.json exists. Read the project status, journal and the current episode manifest first. A named episode wins over the last active pointer. Keep legacy state fields. Store a fanoos namespace with active chapter/episode, revision, mode, last completed step, pending approvals and manifests keyed by chapter plus episode. A chapter may have a separate introduction. Never renumber the published lessons.

For a new series create motion/state.json, motion/brand.json and one episode manifest at a time. See references/contract.md for the minimum information. Build the tool table from accountable choices, using unknown values where needed. Do not import credentials. For an existing film compare effective source paths with delivery filenames, timing, approval hashes and corrections. Do not assume the root mix is current. Keep earlier editions and working renders out of the published catalog.

## Dispatch
Open just the sibling needed now. Missing episode scope or chapter mapping goes to 01-Plan. An approved map goes to 02-Script, approved script to 03-Storyboard, approved frames to 04-Voice and the complete timed assets to 05-Build. Only the accepted clean render goes to 06-Export. A ready film may skip earlier work if evidence exists. Explicit requests for a dry planning test can use copies labeled unapproved. For a chain, continue within authorization, stop at missing owner decisions and resume from receipts. Do not interpret the latest file as an approval.

For the map command run scripts/map.py with the project motion directory and a new HTML destination. The template references/pipeline.html is offline. Read current settings and display tool choices, blockers and costs without voice IDs or private paths. Return a local link. If a platform lacks an installed runtime, pass the manifest and inputs to the other operator without sending them automatically.
## Shared operating rules
Speak to the owner in Persian. Open filmguard before media work. Read project STATUS.md, the append-only journal, motion/state.json, motion/brand.json and the selected episode manifest. Use explicit project scope on both hosts. An approval applies to one revision and task only. A new draft, a newer timestamp or an approved logo is not approval of a script, voice, master or sample. Follow the current owner's instructions over inherited defaults.

Read tools for all required by the next stage. Each entry declares tool, model, settings, paid, cost_note, who, sent_online and approved_at. If a required choice is missing, send one concise Persian table comparing available options, estimated cost and data sent, with one recommendation. Accept an alternative named by the owner. Record their decision in project settings. Do not select a paid tool yourself. Before every paid, cloud or upload action obtain explicit consent for the exact scope and cost. A model switch or retry needs a fresh decision. Never retry an uncertain write. Unknown cost is not zero.

Claude normally prepares text, storyboard, image prompts and narration. Codex normally handles images, animation, face video and delivery. Either host may execute a supported step. Otherwise prepare a local handoff with responsible operator, input file, exact prompt, settings, required filename and destination. Do not upload the handoff.

## Save and resume
Use relative paths and role keys from project data. Do not copy voice IDs, private URLs or secrets into generic instructions, logs or public documents. Keep each prior revision. Write a new version for changed work and invalidate only affected downstream dependencies. Record file hashes, status, explicit approvals, open risks, costs and the next action in the episode record. Update project status and append a dated journal entry. Deliver a Persian Word report according to the project rules. Stop at a missing dependency or an unresolved quality gate with a concrete recovery option.
