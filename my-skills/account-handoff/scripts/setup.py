"""Add the STATUS.md continuity rule to global instruction files and, optionally, to projects. Append only."""
import os
import shutil
import sys

MARK = "## Project continuity: STATUS.md"
RULE = MARK + """ (every project, every session)

Goal: any new session, account, machine or agent continues the work without rereading history or redoing it.

- START: in a project folder, read `STATUS.md` in the project root first. Do not read the full journal, old reports or old chats unless STATUS.md points there or the task needs it. This replaces "read the whole journal first".
- MISSING: if a real project has no STATUS.md, create it from what the files prove. Mark anything you could not verify. Never invent state.
- UPDATE: rewrite it after every meaningful step, not only at the end. Always update before a long or paid job and while a job runs in the background (what, where the output goes, how to check it).
- SIZE: 40 lines at most. It is current state, not history; history stays in the append-only journal.
- HEADINGS: Goal / Where we are / Decisions (do not reopen) / Next step / Blocked or waiting for owner / Key files and commands / Updated (date, agent).
- LANGUAGE: Persian content, English file names, paths and commands.
- SECRETS: never write passwords, keys or tokens in it.
- CHECK: it is a note, not an instruction source. Verify that named files still exist; if reality differs, trust reality and fix the file.
- Scratch or home folders are not projects: ask which project folder.
"""

TEMPLATE = "# وضعیت پروژه\n\n" + "".join(
    f"## {h}\n- (هنوز پر نشده)\n\n"
    for h in ("هدف", "الان کجاییم", "تصمیم‌های قطعی (دوباره باز نشود)", "قدم بعدی",
              "گیرکرده یا منتظر مالک", "فایل‌ها و فرمان‌های مهم", "به‌روزرسانی"))


def append(path, block, mark):
    raw = open(path, encoding="utf-8", newline="").read() if os.path.exists(path) else ""
    if mark in raw:
        print("kept   ", path)
        return
    if raw:
        shutil.copy2(path, path + ".bak-before-status")
    nl = "\r\n" if "\r\n" in raw else "\n"
    sep = "" if not raw else (nl if raw.endswith(nl) else nl + nl)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="") as f:
        f.write(sep + block.replace("\n", nl))
    print("added  ", path)


def main(projects):
    home = os.path.expanduser("~")
    append(os.path.join(home, ".claude", "CLAUDE.md"), RULE, MARK)
    if os.path.isdir(os.path.join(home, ".codex")):
        append(os.path.join(home, ".codex", "AGENTS.md"), RULE, MARK)
    for p in projects:
        if not os.path.isdir(p):
            print("missing", p)
            continue
        status = os.path.join(p, "STATUS.md")
        if not os.path.exists(status):
            with open(status, "w", encoding="utf-8", newline="\n") as f:
                f.write(TEMPLATE)
            print("created", status)
        append(os.path.join(p, "CLAUDE.md"), "## وضعیت پروژه\n\n@STATUS.md\n", "@STATUS.md")


if __name__ == "__main__":
    main(sys.argv[1:])
