---
name: novarvand-Backend-Check
description: "نوآروند، بک‌اند، بررسی: ممیزی امنیت، پایگاه داده، کارایی، تست و آمادگی انتشار برای سروری که نوشته شده. Review half of the Novarvand backend pair: evidence-based findings on security (OWASP), data, speed, failure handling and release readiness, each with file, proof and fix. Triggers: امنیت بک‌اند، بررسی امنیت سایت، ممیزی API، دیتابیس کند است، آمادهٔ انتشار هست؟، بررسی کد سرور؛ Novarvand backend check, security audit, slow query, production readiness, API review. Only for code and systems the owner may test. Not for writing a new server (novarvand-Backend-Build)."
---

# Novarvand - Backend - Check

Reads first, changes nothing without a yes. Live systems are only tested when the owner says they own them and agrees to that test; never load-test or attack production.

## Show first (Persian, one line)
«نوآروند، بک‌اند: ۱ ساخت `novarvand-Backend-Build` ← ۲ بررسی (الان)»

## Step 1 - Map
List entry points (routes, webhooks, jobs, admin, files), where sign-in and ownership are checked, where data leaves, where secrets come from. Say what could not be seen.

## Step 2 - Five passes
Run the passes the owner asked for; by default all.

| Pass | Look for | Skills |
|---|---|---|
| **امنیت** | another user's row reachable by changing an id; missing sign-in on one route; injection; unsafe file or address; weak session; secrets in code or git history; open CORS; old packages with known holes | `owasp-security`, `security-and-hardening`, `sharp-edges`, `django-security` |
| **پایگاه داده** | missing constraints and indexes, N+1 queries, risky migration, too-powerful database user, untested backup | [references/database-security.md](references/database-security.md), `sql-optimization-patterns`, `design-postgres-tables`, `mysql` |
| **خطا و تکرار** | no timeout, retry that pays twice, half-finished writes, swallowed errors, job that can run twice | `error-handling`, `find-bugs` |
| **کارایی** | measure first: slowest routes, query count and time, memory; no limit on list size | `async-python-patterns`, `redis-core` |
| **انتشار** | health check, logs without personal data, rollback, migration order, limits, alerts | `production-audit`, `shipping-and-launch`, `docker-compose-patterns` |

Use scanners the project already has (dependency audit, secret scan, static checks). Tell the owner what a new tool does before installing it.

## Step 3 - Prove or drop
For each finding: the path from input to harm, the file and line, and a safe test in a local copy that shows it. Not proven → write «احتمالی» and what would prove it. Do not fill the report with general advice. Found a secret: name the place and type, never print the value, and advise replacing it, because deleting the line does not make it safe.

## Step 4 - Report

| شدت | مورد | فایل:خط | چه اتفاقی می‌افتد | اثبات | اصلاح |
|---|---|---|---|---|---|

Severity: **بحرانی** (data or money of others now), **زیاد** (needs one ordinary condition), **متوسط**, **کم**. End with what was tested, what was not, and one line: آماده / آماده با شرط / آماده نیست. Passing this check is not proof that the system is secure; for payment, health or large personal data recommend an independent test.

## Step 5 - Fix (after a yes)
One finding at a time: a test that fails, the smallest fix, the test passes, the whole suite passes. Then look for the same mistake elsewhere.
