---
name: principle-sequence-verifiable-units
description: Split CourtSide releases into independently checkable commits.
---

Start from current origin/main in a clean worktree. Keep each user-visible change with its regression check. Run `node build.cjs` after editing src/ to refresh the local offline file. Review git diff --cached and exclude private analytics, credentials and local fixtures. Record the tested commit and remaining skips in document/handoffs/. Confirm remote main after an authorized push. Report deployment separately.
