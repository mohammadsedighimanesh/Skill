---
name: account-handoff
description: انتقال کار بین اکانت‌ها، چت‌ها و سیستم‌ها با کمترین توکن. Keep projects resumable after switching Claude account, chat, machine or agent. Use when the user says they are changing account, the usage limit is near, "ادامه بده" in a project without state, "وضعیت پروژه", "انتقال بین اکانت", "handoff", "save where we are", or asks to set this up on another computer.
---

# Account handoff

State lives in files inside the project, never in the chat, so any account or agent can continue.

## Set up a computer (once)

Run with the owner's consent; it only appends, and backs up first:

```
python -X utf8 scripts/setup.py                      # global rule for Claude Code and Codex
python -X utf8 scripts/setup.py "D:\Project A" ...   # also STATUS.md + @STATUS.md for these projects
```

Then fill each new `STATUS.md` from evidence only (journal, recent outputs). Mark what is unverified.

## Before switching account (or when a limit is near)

1. Rewrite `STATUS.md`: Goal, Where we are, Decisions, Next step, Blocked or waiting for owner, Key files and commands, Updated. Max 40 lines, Persian content, no passwords or keys.
2. List anything still running (command, output path, how to check it).
3. Tell the owner the one sentence for the new account: «ادامه بده».

## After switching (new account or chat)

1. Start a **new** chat in the project folder. Do not resume the long old chat: its whole history is read again.
2. Read `STATUS.md` only. Open the journal or old reports only if it points there.
3. Check that the files it names exist; if reality differs, trust reality and fix the file.
4. Say in two or three lines where things stand and do the next step.

## Keeping token use low

- Keep project `CLAUDE.md` and `STATUS.md` short.
- Turn off plugins, connectors and skills the project does not need; they are listed at the start of every chat.
- Connectors and sign-ins belong to the account: reconnect only the ones the next step needs.
