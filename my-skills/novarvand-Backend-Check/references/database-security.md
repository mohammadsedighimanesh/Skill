# امنیت پایگاه داده (دفاعی)

For databases the owner runs. Read settings and grants; do not attack, guess passwords or copy personal rows out. Commands that change something need a yes and a tested backup.

| Check | Good state | How to see it (PostgreSQL) |
|---|---|---|
| Reachable from outside | private network or exact addresses only, never open to the world | `listen_addresses`, `pg_hba.conf`, cloud firewall |
| Connection | TLS required, certificate checked by the app (`sslmode=verify-full`) | `SHOW ssl;`, the app's connection string |
| Sign-in | `scram-sha-256`, no `trust`, a different password for each environment | `SHOW password_encryption;`, `pg_hba.conf` |
| App user | not superuser, not owner of the tables, no CREATE, only the needed rows and actions | `\du`, `\dp`, `information_schema.role_table_grants` |
| Separate users | one for the app, one for migrations, one read-only for reports | `pg_roles` |
| Public schema | `REVOKE CREATE ON SCHEMA public FROM PUBLIC` | `\dn+` |
| Row rules (several customers) | row level security on and **forced**, policy for reading and for writing, tested with two users | `relrowsecurity`, `relforcerowsecurity` in `pg_class`, `pg_policies` |
| Elevated functions | `SECURITY DEFINER` functions have a fixed `search_path` and limited EXECUTE | `pg_proc.prosecdef` |
| Queries | parameters everywhere; names of columns and sort order from a fixed list | search the code for joined SQL strings |
| Sensitive columns | passwords hashed with Argon2id; national id, health, tokens encrypted by the app, key kept elsewhere | schema and code |
| Logs | failed sign-ins and changes of rights kept; no values of personal columns | `log_connections`, `log_statement`, samples |
| Limits | `statement_timeout`, `idle_in_transaction_session_timeout`, connection limit per user | `SHOW …` |
| Backup | encrypted, other place, other account, restore tried, date written | ask for the last restore test |
| Copies | no real data in test and developer machines, or masked | ask |
| Version | still gets security updates | `SELECT version();` and the vendor's page |

**Supabase and similar:** row rules on every table in an exposed schema; the service key only on the server; check storage rules too.
**MySQL:** no anonymous user, `root` only local, `require_secure_transport=ON`, no FILE or SUPER for the app.
**MongoDB:** authorization on, own role per app, no query object taken directly from the request body.
**Redis:** never public, ACL user with limited commands, TLS outside one host, dangerous commands closed.

The test that finds the most: sign in as customer A and ask for B's row through every route that takes an id, a filter, an export or a file name.
