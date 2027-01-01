---
name: create-verification-skill
description: Verify a CourtSide change before shipping.
---

From the target worktree run `node build.cjs`, `node --test tests/*.test.cjs` and `python -m unittest discover -s tests` with the project Python environment. Use demo records. Run the affected journeys below, or all for a release.

- Offline scoring and corrections — run `node tests/browser-smoke.cjs` and `node tests/browser-recording-improvements.cjs`. Check tablet and phone layouts, reload, undo, linked assists and export locks.
- Dashboard — run `python -m scorekeeper_remote.publishing --output tests/artifacts/dashboard-site --api-base https://api.example` then `node tests/browser-dashboard.cjs`. Verify one two-point play after reload and navigation, player and both filters after closing a report, and immediate reopening with keyboard or reduced motion.
- Uploads and Admin — build the same fixture with output `tests/artifacts/remote-site` then run `node tests/browser-remote.cjs`.
- Visitors — set `PYTHON` to the project interpreter and run `node tests/browser-visitor-activity.cjs` against its synthetic Flask server.
- Database coverage — run `python tests/run_mysql_tests.py` for temporary MySQL. With `VISITOR_TEST_MONGODB_URI` set to an isolated test instance, run `python -m unittest discover -s tests -p test_visitor_mongo.py`.

Browser scripts use the DevTools protocol with Edge by default. Set `EDGE_PATH` to Chrome for a second run. Record commit, commands, passes, remaining skips and physical device coverage. Deployment requires explicit authorization.
