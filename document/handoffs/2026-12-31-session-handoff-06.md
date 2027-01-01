# 2026-12-31 | Neon connection

Goal: link the specified existing Neon project to the PostgreSQL app using the official prompt. Worktree .local/postgres-neon, branch feature/postgres-neon at baseline 62686cc. No changes to main or the detached checkout's application.

Verified project and organization through Neon CLI 9.26.0, initialized with agent codex, and confirmed the enabled Neon plugin, seven skills and MCP configuration. Restart Codex to load the server. The private .env.local and .neon files are ignored. The API, CSV CLI and transfer command prefer the direct unpooled setting. See docs/postgresql.md.

Live read-only connection to the default production branch confirmed PostgreSQL 18, client TLS with verify-full, and session advisory lock acquisition and release. The server-side SSL view reported false, so client TLS was verified directly via libpq. No tables in public at connection time. Node passed 85 tests serially. Python discovery passed 61 with 31 isolated database tests skipped. No rerun of the full local recovery suite for this configuration change.

No GitHub push, Render change or paid service. No production import during setup. Next confirm scope for transferring the verified backup and resolving any later unpublished changes before cutover.
