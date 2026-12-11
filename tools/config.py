# -*- coding: utf-8 -*-
"""Machine-specific settings shared by all tools.

The package (registry, my-skills, tools) is the same on every computer. What differs per
machine lives in 0_System/local.json, written by install.py:

  {"targets": ["claude", "codex"]}      any of "claude", "codex"

- claude only : all skills in ~/.claude/skills, routing in ~/.claude/CLAUDE.md
- codex only  : all skills in ~/.codex/skills,  routing in ~/.codex/AGENTS.md
- both        : skills in ~/.claude/skills; hubs and system skills also copied to
                ~/.codex/skills; Codex reads specialists by full path
Without local.json the default is both if ~/.codex exists, otherwise claude.
"""
import json, os

SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SYS)
REG = os.path.join(SYS, "registry.json")
LOCAL = os.path.join(SYS, "local.json")
MY_SKILLS = os.path.join(SYS, "my-skills")
ARCHIVE = os.path.join(ROOT, "5_Archive")
HOME = os.path.expanduser("~")
CLAUDE_DIR = os.path.join(HOME, ".claude")
CODEX_DIR = os.path.join(HOME, ".codex")


def targets():
    if os.path.exists(LOCAL):
        t = json.load(open(LOCAL, encoding="utf-8")).get("targets")
        if t:
            return t
    return ["claude", "codex"] if os.path.isdir(CODEX_DIR) else ["claude"]


def skills_dir():
    """Where specialist skills live on this machine."""
    return os.path.join(CODEX_DIR if targets() == ["codex"] else CLAUDE_DIR, "skills")


def hub_dirs():
    """Every skills folder that must contain the hubs and system skills."""
    d = []
    if "claude" in targets():
        d.append(os.path.join(CLAUDE_DIR, "skills"))
    if "codex" in targets():
        d.append(os.path.join(CODEX_DIR, "skills"))
    return d


def routing_files():
    f = []
    if "claude" in targets():
        f.append(os.path.join(CLAUDE_DIR, "CLAUDE.md"))
    if "codex" in targets():
        f.append(os.path.join(CODEX_DIR, "AGENTS.md"))
    return f


def claude_settings():
    return os.path.join(CLAUDE_DIR, "settings.json") if "claude" in targets() else None
