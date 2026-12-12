---
name: novarvand-Backend-Build
description: "نوآروند، بک‌اند، ساخت: طراحی و نوشتن سرور و API، پایگاه داده، احراز هویت، صف و کش و استقرار، پیش‌فرض با پایتون (FastAPI یا Django)، و در صورت نیاز Node، Go، Java و .NET. Build half of the Novarvand backend pair: stack choice, data model, API contract, secure code, migrations, tests, Docker. Triggers: نوآروند بک‌اند، نوآور بک‌اند، بک‌اند پایتون، API بساز، دیتابیس طراحی کن، فست‌ای‌پی‌آی، جنگو، لاگین و ثبت‌نام، اتصال فرانت به بک‌اند؛ Novarvand backend, Python backend, FastAPI, Django, database design, auth, REST API. Not for audits of finished code (novarvand-Backend-Check) or browser code (novarvand-Frontend-Build)."
---

# Novarvand - Backend - Build

## Show first (Persian, one line)
«نوآروند، بک‌اند: ۱ ساخت (الان) ← ۲ بررسی امنیت و انتشار `novarvand-Backend-Check` | فرانت: `novarvand-Frontend-Build`»

## Step 1 - Stack
Keep the stack of an existing project. For a new one recommend one and give the reason:

| Need | Choice | Skills |
|---|---|---|
| API for a site or app, AI services, async work | **FastAPI** + Pydantic + SQLAlchemy + PostgreSQL | `fastapi`, `pydantic`, `fastapi-patterns`, `async-python-patterns` |
| Admin panel, accounts, content, classic business system | **Django** + PostgreSQL | `django-expert`, `django-patterns`, `django-safe-migration`, `django-celery-expert` |
| One language with a JS team | Node + TypeScript | `mr-express-typescript`, `mr-trpc` |
| The team already uses it | Go, Java, .NET, Ruby | `mr-go-backend-microservices`, `mr-java-spring-development`, `mr-dotnet`, `mr-ruby-rails` |
| AI agent or RAG inside | FastAPI plus | `building-pydantic-ai-agents`, `pgvector-semantic-search`, `codex-mcp-builder` |

Python tools: `uv` for packages and versions, `ruff` for style, `python-testing` for tests. Check current versions in official docs. Start as one well-separated app; split into services only for a reason that can be named.

## Step 2 - Design on one page (`docs/backend_design.md`)
Who calls it; main operations; data and who owns each row; what happens when it fails or is sent twice; expected load; what is secret or personal. For a larger system open `api-and-interface-design` and `domain-driven-design`. Get the owner's yes before writing code on anything that is hard to change later: data model, sign-in method, hosting.

## Step 3 - Database
Pick and open one row of [references/database.md](references/database.md). PostgreSQL is the default. Rules live in the database, not only in code: keys, NOT NULL, unique, CHECK. Money is a decimal or whole smallest unit, time is UTC with zone. Every change goes through a migration file that was tried on a copy; never edit a live table by hand.

## Step 4 - API and the link to the interface
- Write the contract first (OpenAPI): inputs, outputs, errors, paging. Generate the client types for the frontend from it, so both sides cannot drift apart.
- One error shape for all: code, message for people (Persian if the product is Persian), field list, request id. No stack trace to the caller.
- Thin routes, logic in services, database in one layer. Set timeouts and limits for each outside call.
- A payment, order or message carries an idempotency key.
- Slow work goes to a queue; show its progress to the interface.

## Step 5 - Security while writing
Open `auth-implementation-patterns` and `owasp-security` when sign-in, files, payments or personal data are involved.
- Check on every request that **this user owns this row**, not just that they are signed in.
- Strict input models, no extra fields passed to the database, parameters instead of string SQL.
- Passwords with Argon2id or an existing sign-in service; browser sessions in HttpOnly, Secure, SameSite cookies; short tokens with rotation; limit attempts.
- Secrets in environment or a secret store; `.env` is in `.gitignore`, `.env.example` has names only.
- Exact CORS origins, size and type limits for files, no request to a user-given address without an allow-list.

## Step 6 - Run and prove
Tests on a real database in a container for: the main path, wrong input, another user's data, sent twice, outside service down. Docker: `docker-build-strategies`, `docker-compose-patterns`. Logs with request id and no personal data: `logfire-instrumentation` or `observability-and-instrumentation` (sending logs to a cloud service needs a yes).

Run everything, show the real output, then pass to `novarvand-Backend-Check`. Deploying, paid services and changes to a live database need a clear yes.
