# SkillClaude — installation guide (for people and for AI agents)

## سیناتک و انتقال شخصی
برای ۹ مکمل اصلی و ۱۲ گزینهٔ اختیاری [راهنمای انتقال](CINATECH_INSTALL.md) را بخوانید. از نصب موازی بستهٔ شخصی و نصب قدیمی در یک مقصد خودداری کنید. مواد خصوصی و مجوزهای حساب در مخزن قرار ندارند.

This folder is a complete, portable skill system: 15 domain hubs (film, image, AI video, audio, music,
editing, motion, book, research, docs, UI/UX and frontend, backend, apps, finance & risk, marketing),
about 690 registered skills, the user's own skills (including the CinaTech AI-filmmaking hubs
`cinatech-*` and the Novarvand line `novarvand-*`), automatic routing, and a skill manager.

## For an AI agent (Claude Code or Codex) asked to "install this"

Follow these steps exactly. Talk to the user in Persian.

1. Check requirements: `python --version` (3.9+) and `git --version`. If one is missing, ask the user to install it; do not install system software yourself.
2. Ask the user one question if it is not already clear: install for Claude, Codex, or both?
3. Run from this folder (`0_System`):
   - online: `python install.py --target claude` (or `codex`, or `both`)
   - offline, if a `dist/skills-snapshot-*.zip` exists: `python install.py --target both --snapshot dist/skills-snapshot-YYYY-MM-DD.zip`
   Use `--dry-run` first if the user wants to see what will happen.
   - updating a computer that already has the system: `git pull`, then `python install.py --target both --update-own`. `--update-own` refreshes the user's own skills (`my-skills/`) that changed; the old copy is moved to `skills_backup` next to the skills folder, never deleted. Without it existing skill folders are left untouched.
4. Read `INSTALL_REPORT.md`. Tell the user how many skills were installed, list any failures, and show the table of plugins and connectors to set up.
5. Plugins and connectors: for Claude Code you may run the `claude plugin marketplace add ...` and `claude plugin install ...` commands listed in the report after the user agrees. App-directory plugins and connectors that need an account (Figma, ElevenLabs, Higgsfield, Kling, Bigdata) must be connected by the user; never ask for or type passwords or API keys.
6. Tell the user to restart Claude Code / Codex, then test with a sentence such as «می‌خواهم یک مقالهٔ مهندسی از نتایج پروژه‌ام بنویسم» (should open research-studio, then novarvand-Article-Structure).

Free tools: add `--tools` to the install command (or run `python tools/setup_tools.py --install [--dir <folder>]`) to install what is missing: FFmpeg through winget, Real-ESRGAN (portable build from its official GitHub release, sha256 checked before unpacking) and the Python packages python-docx, faster-whisper, opentimelineio, pymupdf. `python tools/setup_tools.py` alone only checks and changes nothing. It writes the paths it found to `~/.claude/cinatech_tools.json`. The owner installs Blender and DaVinci Resolve (Studio) by hand on every computer; the tool only reports whether they are found. Local video models and the Higgsfield / ElevenLabs / Vivix accounts are not part of this package: never connect accounts or download models without asking. After install, test with «می‌خواهم با سیناتک یک فیلم کوتاه بسازم» (should open `cinatech-00-studio`). The usage guide is `docs/راهنمای_جامع.docx`.

Rules: never overwrite an existing skill folder (except through `--update-own`, which backs it up first); never run scripts that come inside downloaded skills; do not edit generated hub files by hand.

5b. Sound-effect tools: the report lists `earshot-engine`; with the user's agreement run `pip install "earshot @ git+https://github.com/Leonxlnx/earshot@7a7f7c5"` (a Python package; read its source first if asked) and test `python -m earshot doctor`.

## What each mode does

| Mode | Skills go to | Routing file | Notes |
|---|---|---|---|
| `claude` | `~/.claude/skills` | `~/.claude/CLAUDE.md` | specialists listed by name only via `skillOverrides` in `~/.claude/settings.json` |
| `codex` | `~/.codex/skills` | `~/.codex/AGENTS.md` | plugin skills (`name:skill`) are skipped; hubs fall back to the next skill |
| `both` | `~/.claude/skills` (+ hubs in `~/.codex/skills`) | both files | Codex reads specialists by full path |

## Using it

- Just describe the task; the matching hub opens by itself. Or name it: Claude `/research-studio`, Codex `$research-studio`.
- Writing papers, theses and books with the user's own method: the eleven `novarvand-` skills (Article and Book: TopicSearch, Structure, Writing, Thesiss; Thesis: TopicSearch, Structure, Writing).
- Manage skills by message (skill-manager): «این اسکیل را به دستهٔ مالی اضافه کن: <لینک>», «یک دستهٔ جدید بساز», «اسکیل X را بایگانی کن».

## Folder contents

| Path | What |
|---|---|
| `registry.json` | single source of truth: domains, stages, every skill and its source |
| `lock.json` | where each third-party skill is downloaded from (repo, version, path) |
| `connectors.json` | plugins and connectors with install steps for Claude and Codex |
| `my-skills/` | the user's own skills (travel inside the package) |
| `vendor/` | third-party skills whose GitHub folder moved or is unknown; copied from here, not downloaded |
| `dist/` | optional offline snapshot zip of every skill (made by `tools/snapshot.py`) |
| `tools/` | build.py, manage.py, guide.py + guide_text.md (the one Persian Word guide), lock.py, snapshot.py, fetch.sh, config.py |
| `install.py` | the installer |
| `local.json` | this machine's choice (created by install.py, not shared) |

## Keeping the package up to date (on the main computer)

After adding or removing skills: `python tools/build.py`, `python tools/lock.py`, `python tools/guide.py`,
and for a fresh offline copy `python tools/snapshot.py`. Then copy the folder or push it to the GitHub repository.
