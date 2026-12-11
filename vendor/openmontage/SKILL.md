---
name: openmontage
description: Use when the user wants a film, episode, documentary or video edited or produced with OpenMontage ("با اوپن‌مونتاژ", "فیلم‌نامه‌مو بخون و مونتاژ کن", "مونتاژ کن", montage, assemble footage from a script, documentary montage, trailer). Runs the local OpenMontage system in G:\AI_Tools\OpenMontage on the user's script and footage.
---

# OpenMontage (local install)

System folder: `G:\AI_Tools\OpenMontage`. Python: `G:\AI_Tools\OpenMontage\.venv\Scripts\python.exe`.

## Before anything
1. Read `G:\AI_Tools\OpenMontage\AGENT_GUIDE.md` completely and follow its pipeline rules. Run its tools from that folder with that Python.
2. Read the film project's own `CLAUDE.md` / start-here notes. They take precedence.

## Script-to-montage
1. Read the user's whole script. Ask which file if more than one could be it.
2. Inventory the footage, images, voice and music already in the film folder (read-only), and map each script scene to them. Report missing material before generating anything.
3. Pick the pipeline: existing footage plus generated pieces → `hybrid`; story/trailer → `cinematic`; documentary from real footage → `documentary-montage`. Confirm the choice and the scene plan with the user before rendering.

## Rules
- Never move, rename, overwrite or delete the user's source files. Work on copies under `projects/<project-id>/` as AGENT_GUIDE requires, then copy the final video into the film folder under a new name (ask where if unclear).
- Free and local first: FFmpeg, Remotion, Piper, and the shared tools in `G:\AI_Tools` (image-to-video MiniMax H3, lip sync LatentSync; read `G:\AI_Tools\README.md`). Piper's Persian voices are basic; keep the user's own voice files when they exist.
- Any paid provider or API key: state the cost and get a clear yes first. Never type keys yourself; the user puts them in `.env`.
- Do not upload the user's script, photos or footage to an online service without a clear yes.
