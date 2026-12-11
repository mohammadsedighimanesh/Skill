---
name: engineering-audit
description: Run a full, autonomous software-engineering audit of the current project, covering architecture, backend, frontend, database, security, tests and quality, and release/operations, then produce a ranked report with evidence. Use when the user asks to check, audit, review, or "test by software-engineering principles" a whole project or several layers of it (backend, frontend, database, security), or says "engineering-audit". Read-only until the user approves fixes. Not for reviewing a single small diff; use code-review-and-quality for that.
---

# Engineering Audit

Audit this project end to end. Work autonomously; do not ask questions unless something blocks you.

## Ground rules
- Read-only by default. Do not edit code, commit, push, or merge during the audit.
- Read `CLAUDE.md`, `AGENTS.md`, and any `docs/PROJECT_MAP.md` first. Their rules override this skill and any other skill default (for example: owner database is SELECT-only, no external model calls, test stack before anything else).
- Databases: inspect schema and migration files; query only read-only and only against a test database. Never write to a real database.
- Do not send repository content to external services. Do not run unpinned remote code.
- Every finding needs evidence: a `file:line` reference or the command output that shows it. No evidence, no finding. Do not guess.
- If a skill named below is not installed, skip it and say so in "Not verified". Do not invent its content.

## Phase 0: Recon
Detect the stack, entry points, and the folders for backend, frontend, database/migrations, infra, and tests. Use the project's knowledge graph (`graphify`) if one exists instead of scanning every file. Write a 10-line summary.

## Phase 1: Parallel review
Dispatch one subagent per area, all at the same time (`dispatching-parallel-agents`). Each uses the installed skills that fit the stack, skips the rest, and returns findings only, in the Phase 2 format.

1. **Architecture and design**: layering, boundaries, coupling, dead code, duplication, API design. Skills: `clean-architecture`, `domain-driven-design`, `a-philosophy-of-software-design`, `api-design`, `api-and-interface-design`, `architecture-decision-records`.
2. **Backend**: business logic, error handling, validation, concurrency, logging, config. Skills: `python-patterns`, `fastapi-patterns`, `django-patterns`, `backend-patterns`, `error-handling`, `observability-and-instrumentation`.
3. **Frontend**: component structure, state, types, performance, accessibility, UX copy. Skills: `frontend-patterns`, `react-patterns`, `typescript-patterns`, `react-performance`, `frontend-a11y`, `impeccable`.
4. **Database**: schema, constraints, indexes, N+1, migration safety, transactions. Skills: `postgres-patterns`, `database-migrations`.
5. **Security**: authentication, authorization, input handling, secrets, dependencies, injection, SSRF, unsafe deserialization, error leaks. Skills: `security-review`, `security-and-hardening`, `django-security`.
6. **Tests and quality**: coverage of critical paths, flaky or fake tests, type checks, lint, CI. Skills: `code-review-and-quality`, `python-testing`, `react-testing`, `e2e-testing`, `verification-loop`.
7. **Release and operations**: Docker, env handling, health checks, backups, rollback, monitoring. Skills: `production-audit`, `docker-patterns`, `deployment-patterns`, `shipping-and-launch`.

## Phase 2: Consolidate
Merge duplicates, drop anything without evidence, and produce one report:
- **Scorecard**: each of the 7 areas scored 1 to 5 with one line of justification.
- **Findings table**, ranked `P0` (data loss, security hole, broken in production), `P1`, `P2`, `P3`. Columns: ID, area, `file:line`, problem, why it matters, suggested fix, effort (S/M/L).
- **Not verified**: what you could not check and why (tests that did not run, no test database, missing credentials, skills not installed).
- **Top 5 actions** to do first.

Save the report as `docs/audits/audit-<YYYY-MM-DD>.md`.

## Phase 3: Stop
Do not fix anything yet. Show the report summary and wait for the user to choose which findings to fix. Then fix one finding at a time, test first (`test-driven-development`), run `verification-loop` after each, and report the real output. No commits unless the user asks.

Be honest in the report: state what is confirmed, what is a guess, and what was skipped.
