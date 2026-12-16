# CourtSide repository guide

Start with the [project overview](../README.md) and the newest [session handoff](handoffs/). Each session adds a dated handoff. For multiple sessions on one day, read the highest numbered suffix last.

| Task | Start here |
| --- | --- |
| Change courtside recording | [Source](../src/) and [scorer guide](../docs/scorekeeper-guide.md). Rebuild Front.html with `node build.cjs`. |
| Change the dashboard or admin pages | [Hosted pages](../site/) |
| Trace game data | [Import](../scorekeeper_pipeline/), [database](../sql/) and [API](../scorekeeper_remote/) |
| Check behavior | [Tests](../tests/) and [verification notes](../docs/) |
| Review design and implementation | [Specs](../docs/superpowers/specs/) and [plans](../docs/superpowers/plans/) |

Keep real game files, private configuration and local drafts outside the published repository.
