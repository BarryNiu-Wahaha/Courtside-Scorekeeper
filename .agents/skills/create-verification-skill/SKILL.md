---
name: create-verification-skill
description: Verify a CourtSide change before shipping.
---

1. Pick the affected user journey. For scoring, record a basket, reload, and confirm the score and event survive exactly once. For dashboard changes, open a player, open a game, then close it and check the profile and filter.
2. From the main worktree run `node build.cjs`, `node --test tests/*.test.cjs` and `python -m unittest discover -s tests` using the project Python environment. Database integration requires an isolated test database.
3. For hosted navigation run `python -m scorekeeper_remote.publishing --output tests/artifacts/dashboard-site --api-base https://api.example` then `node tests/browser-dashboard.cjs`. Use demo fixtures. Check narrow and tablet widths for changed controls.
4. Record the commit, commands, pass counts, skips and unverified devices. A production deployment needs explicit authorization.
