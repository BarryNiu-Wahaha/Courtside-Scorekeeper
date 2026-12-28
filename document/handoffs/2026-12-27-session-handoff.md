# 2026-12-27 CourtSide UI and project-local skill

Main baseline 7f7acc1. Isolated worktree .local/main-refresh. The independent readability and iPad prototype branches have separate histories.

Redesigned the dashboard heading and filters, restyled scoring and admin surfaces, trimmed redundant copy and styles, consolidated dashboard and profile filter handlers, and kept the player profile open below its game report. Rebuilt Front.html. Six edited UI source files fell from 102904 to 102233 bytes (LF). Whole-project 50% reduction has not been established.

Installed the standalone principle-subtract-before-you-add skill and its MIT license under .agents/skills from cursor/plugins at 2f87c854fe3e2fcda44ca86b46ede35aad3c46b7, pstack/skills/principle-subtract-before-you-add.

Verification: 85 Node tests passed, Python ran 88 with 31 skipped, Edge dashboard regression passed including nested dialog return, desktop density, phone layout and saved-game navigation. Public homepage returned HTTP 200. Existing deployment's commit was not identified. Git publication target is origin/main. No production deployment performed.

Next: validate courtside readability on a physical iPad. Database migration and restore status remain open from the previous handoff.
