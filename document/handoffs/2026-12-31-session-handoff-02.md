# 2026-12-31 | CourtSide verification maintenance

Goal: audit the project verification steps on main, based on e4cf6a9 (confirmed on origin). The separate readability and iPad worktrees were outside this check.

## Findings and changes

- Chrome reproduced the historical reduced-motion failure. A rapid keyboard reopen inherited the previous pointer animation because dialog close events are queued. site/public.js now cancels an existing entrance synchronously before deciding whether to animate. The deterministic rapid-reopen test failed before the fix.
- tests/browser-dashboard.cjs now scores through the UI and verifies the reloaded score, one event and persistence across navigation. The player return path checks identity, period and category.
- tests/browser-visitor-activity.cjs now opens a game from the visible mobile player profile. The previous test clicked a hidden overview control.
- Updated the verification skill and README with the affected browser journeys and isolated database commands.

## Verification

Built Front.html with node build.cjs. No tracked build difference. See [verification steps](../../.agents/skills/create-verification-skill/SKILL.md) for the commands. Node passed 85 tests. Python discovery passed 57 and skipped 31. Separate loopback-only temporary instances passed all 24 MySQL and 7 MongoDB cases. These checks cover local integration behavior only.

Edge passed the offline, recording corrections and simulated remote suites. The dashboard passed on Chrome 150 and Edge 159 after rebuilding the site. The revised synthetic Flask visitor journey passed on Chrome. Physical iPad Safari remains untested.

## Publication and next steps

Local verification only. No push or deployment during this review. Next check the recording controls on a physical iPad. Production migration, backup and restore status remain open.
