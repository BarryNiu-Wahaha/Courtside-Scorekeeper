# 2026-12-31 | PostgreSQL and Neon migration

Goal: recover the basketball backend on managed PostgreSQL. Work is in .local/postgres-neon on feature/postgres-neon, branched from local main 3d28555 including both unpublished changes above origin/main e4cf6a9. Outer checkout remains detached. The obsolete readability branch was deleted locally and remotely with authorization.

Implemented PostgreSQL schema, Psycopg via direct DATABASE_URL with verified remote TLS, API and importer support, repeatable snapshots and session publication locks. Preserved MySQL as an alternate driver. The transfer tool requires an empty destination and defaults to rollback. See docs/postgresql.md.

Verified the November backup checksum and a local isolated transfer. All eleven tables matched row for row. The regenerated public snapshot matched apart from generation time. An attempted second load was rejected. Temporary servers were stopped. No new cloud database or persistent local server.

Tests: Node 85 passed serially after two browser timeouts in parallel. Python discovery 60 passed, 31 skipped. Isolated MySQL 24 passed. Isolated PostgreSQL 19 passed 23 with one MySQL Workbench example skipped. MongoDB integration and device checks not rerun. No live Neon checks.

No GitHub push, deployment or paid service. Neon access pending. Next connect Neon, verify free project and direct endpoint, reconcile possible unpublished writes after the backup, repeat the transfer on an empty approved target and verify before requesting Render cutover authorization. Keep private data and credentials outside Git.
