---
name: bitwize-music
description: Use for Suno-style AI album and song production - album concept, lyrics, lyric review, music prompts, mixing, mastering, release material, promo and music video. Routes to the bitwize-music workflows kept in G:\AI_Tools.
---

# bitwize-music router

Source: `G:\AI_Tools\claude-ai-music-skills`. List `skills/`, pick the folder that matches the task, read its `SKILL.md` and follow it. `${CLAUDE_PLUGIN_ROOT}` means the source folder.

Limits:
- It is a plugin, but its hooks and MCP server are not enabled here. Where a step needs an MCP tool, do the work with normal file tools and say what was skipped.
- Python dependencies (`requirements.txt`) are not installed. Ask before installing them, in their own environment inside that folder.
- Ask before any paid service, upload, publishing or release step.
