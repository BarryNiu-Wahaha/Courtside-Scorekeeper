# 2026-12-16 | Repository organization and courtside discovery

Shared baseline is origin/main at eb39927. Prepare documentation on chore/organize-courtside. The root readability branch has separate work and its own September 27 record.

- Centralize session records in document/handoffs/ and require a new record after every session. Keep design specs, implementation plans and the remote execution ledger in docs/.
- Moved five local files into .local/private/ and visual checks into .local/design-previews/. Preserve the existing source layout and build paths.
- The Web App should support one courtside scorer on iPad. Confirm essential stats, team switching versus possession history, clock duties and offline needs before implementing gestures.
- README and document Markdown file targets passed. Publication target is GitHub main. Verify with git log origin/main. No application tests for documentation and local file sorting. No deployment.
- Next operational check is the database migration and restore status mentioned in the November 13 record.
