# locked-set-studio

Skills for AI films where the set never moves: plan → keyframes → Vivix clips.

```
locked-set-studio/
  SKILL.md                     hub
  skills/locked-set-plan/      1. script, object bible, Blender layout
  skills/locked-set-keyframes/ 2. room plate + characters, self-check (give this to Codex)
  skills/locked-set-vivix/     3. clips, stretch fix, object tracking
  scripts/                     shared check tools
  references/                  full pipeline, Codex AGENTS.md template
```
Install: copy `locked-set-studio` and each folder in `skills/` into your skills directory (Claude: `~/.claude/skills`, Codex: `~/.codex/skills`). Requirements: Python 3, Pillow, numpy, opencv-python-headless, ffmpeg.
No API keys are included; Vivix access uses your own client.
