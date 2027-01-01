# CourtSide

- Read `README.md` and the latest session handoff in `document/handoffs/` before resuming work.
- Stack: vanilla JavaScript, Flask, PostgreSQL or MySQL for basketball records, and optional MongoDB for anonymous visitor activity.
- Check the current branch/worktree first. Visitor analytics is on main; do not accidentally merge the separate readability refactor.
- Preserve existing game data, backups, CSVs, and unrelated changes. Never commit credentials or publish private analytics.
- Edit `src/` for the scorekeeper, then rebuild `Front.html` with `node build.cjs`. Hosted pages live in `site/`.
- Run relevant tests: `node --test tests/*.test.cjs` and `python -m unittest discover -s tests`. Use isolated databases for integration tests; report skips and known failures honestly.
- Keep session handoffs current. Deployment and paid services require explicit authorization.
- `simple ds` means use the readable-data-science skill; `grill me` means use the grilling skill.


## Session workflow

- Before work, inspect git status, worktrees and the target branch. Use current origin/main for shared changes. Preserve independent branches and staged work.
- Every session, including reviews and planning, must end with a new file in `document/handoffs/`. Use YYYY-MM-DD-session-handoff.md, adding -02, -03 etc. for additional sessions that day. Never overwrite an earlier session.
- Include the goal, branch and baseline, decisions, changes, verification and skips, publication status, unresolved questions and next action. Keep private details out of Git. Keep plans and specs in docs/superpowers/.
- Update this status at milestones and synchronize AGENTS.md with the active worktree. GitHub pushes, deployment and paid services each need applicable authorization.

## 当前进度（2026-12-16）

- 先整理目录和交接，再用 grill me 确认需求。目标是让一名业余篮球比赛计分员在场边用 iPad 快速准确地记分。先做 Web App，后续考虑手机和应用商店。
- 左右滑动切队、球权统计、个人数据粒度和计时职责仍需确认。确认前保留现有计分流程。
- 访客功能已合并 main。11 月交接记录了部署、验证和备份情况。独立可读性重构不得混入 main。
- 紧急待核实：上次记录的 Aiven MySQL 免费层停服日为 2026-12-21。先核实迁移状态、最新备份和隔离恢复结果。未授权付费升级。

## 2026-12-27

Dashboard and scorekeeper UI refresh on main. See document/handoffs/2026-12-27-session-handoff.md for verification, skill provenance and deployment status.

## 2026-12-31

Use .agents/skills/create-verification-skill/SKILL.md for release checks. Chrome and Edge passed the dashboard regression for rapid reopening and reduced motion. See document/handoffs/2026-12-31-session-handoff-02.md for database coverage and outstanding device checks.

Front.html is generated locally with node build.cjs. The November SQL backup passed isolated restore and public snapshot comparison. The old database endpoint failed DNS resolution. See document/handoffs/2026-12-31-session-handoff-03.md before migration.

## PostgreSQL migration, 2026-12-31

This worktree is feature/postgres-neon, based on local main 3d28555. See docs/postgresql.md. DATABASE_URL_UNPOOLED takes precedence over DATABASE_URL for direct PostgreSQL, otherwise the MySQL path remains available. Keep backups and connection strings outside Git. Production cutover is pending.

Neon CLI linked the existing production branch locally. Use explicit environment loading from .env.local for an intended Neon session only. Do not load live credentials for tests. Local app connection and session lock verified. No Render cutover.

Neon production import completed and verified on 2026-12-31. See the -07 handoff. Do not repeat the import. Render cutover remains pending.
