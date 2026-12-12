# انتخاب و مهارت‌های پایگاه داده

| Need | Database | Skills to open |
|---|---|---|
| Default, relations, reports | PostgreSQL | `postgres`, `design-postgres-tables`, `postgres-patterns` |
| Change tables safely | PostgreSQL / Django | `postgres-database-migration`, `database-migrations`, `django-safe-migration` |
| Search by meaning (AI) | PostgreSQL + pgvector | `pgvector-semantic-search` |
| Hosted Postgres with row rules | Supabase | `supabase-postgres-best-practices` |
| Existing MySQL / MariaDB | MySQL | `mysql` |
| Documents with changing shape | MongoDB | `mongodb-schema-design`, `mongodb-query-optimizer` |
| Cache, rate limit, short-lived data | Redis | `redis-core`, `mr-redis-best-practices` |
| One file, one app, local or phone | SQLite (WAL mode) | none needed |
| TypeScript access layer | any SQL | `mr-drizzle-orm`, `prisma-client-api` |
| A query is slow | any SQL | `sql-optimization-patterns` |
| Access, encryption, audit | any | `novarvand-Backend-Check` → `references/database-security.md` |

## Checks for every design
1. Write the five most common questions the app asks, then design tables and indexes for them.
2. Every foreign key has an index unless measured as useless. Look at `EXPLAIN (ANALYZE, BUFFERS)` on real-size data before adding more.
3. The app's database user cannot create or drop tables; migrations use another user.
4. Several customers in one database: tenant column in every key, plus row-level rules, plus a test that tries to read another tenant.
5. Persian text: one form of ی and ک and of digits before saving and before searching, UTF-8 everywhere, a collation tested with real names. Store dates in UTC; show the Persian calendar only in the interface.
6. Big table change: add → fill in batches → switch → remove, in separate releases, with a lock timeout.
7. A backup counts only after a restore was tried. Write how much data and time may be lost.
