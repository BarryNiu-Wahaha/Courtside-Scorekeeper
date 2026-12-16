# November 15, 2026 — employer-facing README published

## Request and delivery

The owner requested an English README that immediately explains the project's
value to employers, with an emphasis on data engineering, analytics, and product
thinking, and explicitly authorized pushing it to GitHub.

README commit `24d4dc7` was pushed directly to GitHub `main`, advancing it from
`3deee12`. Work was performed in `.local/visitor-activity` on
`feature/visitor-activity`, which matched remote main before the documentation
change. The separate root readability refactor was not merged.

The revised README leads with ownership scope and a capability/evidence table,
shows the dashboard screenshot, and explains the three user workflows. It
includes both MySQL basketball records and MongoDB visitor activity in the
architecture, describes retry safety, historical corrections, and publication
recovery, and links claims to implementation. It retains local setup and test
instructions and distinguishes descriptive analytics from future modeling and
experimentation.

## Evidence and verification

- During the assessment immediately before this edit, the public JSON snapshot
  was read without opening a browser or generating tracked visits. Revision 23
  contained 8 published games and 37 roster records. These are dataset counts,
  not active-user counts. The prior backup's 10 database game records are a
  different scope.
- Application verification earlier in this session: 85 JavaScript tests passed;
  Python discovery ran 88 tests, with 57 passing and 31 isolated-database cases
  skipped. Two JavaScript browser cases initially timed out connecting to CDP
  inside the sandbox; the unchanged complete suite passed outside it.
- The separate dashboard reduced-motion failure remains documented and was not
  retested or fixed. MySQL/MongoDB integration suites were not rerun.
- Documentation validation checked 39 local links/anchors, confirmed referenced
  files and images are tracked, and checked balanced code fences/details and
  English-only README text. `git diff --check` passed.
- The README commit contains only `README.md`. A documentation follow-up records
  this handoff and updates the tracked feature AGENTS.md. Root AGENTS.md and the
  root handoff pointer are synchronized locally, outside the published branch.

## Resume

Read the published README in this worktree rather than the root refactor's older
README. No application source, game data, private analytics, or hosting settings
were changed; no backend/site deployment was invoked. The existing Render
configuration has automatic deployment disabled.

The owner has not requested a LinkedIn post yet. The next portfolio opportunity
is a concrete analytical case study and verified usage/impact evidence. The
separate operational priority remains choosing a basketball database migration
before the documented Aiven retirement deadline; paid upgrades are not
authorized. See the November 13 handoff for deployment and backup details.
