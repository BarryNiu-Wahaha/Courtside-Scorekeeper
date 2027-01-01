# CourtSide

[Repository guide](document/README.md) · [Session handoffs](document/handoffs/)

**An end-to-end basketball data platform: from courtside capture to trustworthy analytics.**

I built CourtSide for a university basketball team to record games, maintain an official history, and explore player and team performance. The project connects offline event capture, Python ingestion, SQL data modeling, a Flask API, public dashboards, and MongoDB visitor analytics.

**My scope:** data contracts, database design, ingestion and correction workflows, metric definitions, frontend and backend implementation, testing, and cloud deployment.

[**Live dashboard**](https://courtside-team.pages.dev/) · [**Scorekeeper**](https://courtside-team.pages.dev/Front) · [Architecture](#architecture) · [Engineering decisions](#engineering-decisions) · [Try-it-yourself](#try-it-yourself)

## What this project demonstrates

| Capability | Evidence in this project |
| --- | --- |
| **Data engineering** | Validate complete uploads before writing; use transactions, stable identities, duplicate-safe imports, and versioned corrections to maintain reliable records. [Ingestion code](scorekeeper_pipeline/database.py) · [SQL schema](sql/schema.sql) |
| **Analytics and statistical reasoning** | Define the right unit of analysis, calculate weighted rates, distinguish missing values from zero, and restrict estimates to sufficiently complete data. [Calculations](site/analytics.js) · [Metric definitions](docs/public-dashboard.md#metric-definitions) |
| **Product thinking** | Design distinct workflows for scorekeepers, administrators, and viewers; support unreliable connectivity and video-based recording; instrument usage to inform future improvements. [Recording guide](docs/scorekeeper-guide.md) · [Visitor analytics](docs/visitor-activity.md) |
| **Engineering reliability** | Preserve retry payloads, audit corrections, recover from publication failures, and test failure cases across the browser, API, and database layers. [Repository logic](scorekeeper_remote/repository.py) · [Tests](tests) |

**Stack:** Python · SQL / PostgreSQL / MySQL · MongoDB · Flask · JavaScript · Docker · Render · Cloudflare Pages



![CourtSide dashboard with team performance, player leaders, and season filters](docs/assets/dashboard-current.png)

*Screenshots use demonstration data and show the implemented interface. The live dashboard contains the published team records.*

## The product and its users

- **Scorekeepers** record 13 types of game events, manage substitutions and playing time, and correct mistakes. Local saving and JSON backups support recovery; the standalone recorder works offline. Adjustable clock speeds support recording from video.
- **Administrators** maintain the official roster, review and correct uploaded games, and publish updated statistics through a separate authenticated workflow.
- **Players and visitors** explore season, year, and career summaries, player profiles, shooting splits, and individual game reports without signing in.

The public dashboard updates after a game is uploaded and published. Browser-based game recording is live; public results are published snapshots.

<details>
<summary><strong>See the recording and game-report interfaces</strong></summary>

![Scorekeeper with the active lineup, game clock, event buttons, and play history](docs/assets/scorekeeper-current.png)

The recorder keeps the original time and lineup when a statistical event is corrected, allowing affected statistics to be recalculated.

![Individual game report with team comparisons and player box scores](docs/assets/game-box-current.png)

Game reports include player plus/minus when complete lineup history is available.

</details>

## Architecture

```mermaid
flowchart TB
    Recorder["Scorekeeper browser"] --> Local["Local storage / JSON backups"]
    Recorder -->|"Finished game upload"| API["Flask API · Render"]
    Recorder -->|"CSV export"| CLI["Python validation and import CLI"]
    Admin["Admin interface"] -->|"Roster and corrections"| API
    API -->|"Validated transaction"| SQL[("PostgreSQL or MySQL · official game records")]
    CLI -->|"Validated transaction"| SQL
    SQL --> Publisher["Python snapshot publisher"]
    Publisher -->|"Allowlisted JSON and site assets"| Public["Public dashboard · Cloudflare Pages"]
    API -->|"Official roster"| Recorder
    Public -->|"Selected usage events"| Collector["Visitor ingestion API"]
    Recorder -->|"Hosted mode only"| Collector
    Collector --> Mongo[("MongoDB · visitor events")]
    Mongo --> Reports["Admin-only activity reports"]
```

The API and importer use PostgreSQL when `DATABASE_URL_UNPOOLED` or `DATABASE_URL` is set. The MySQL backend remains available for existing installations. See [PostgreSQL migration and rollback](docs/postgresql.md). Each play has a composite `(game_id, event_id)` key; participation records track each player's appearance and minutes, and lineup snapshots support historical plus/minus. See the [core schema](sql/schema.sql) and [remote extensions](sql/remote.sql).

The public dashboard reads a static JSON snapshot, keeping public reads independent of backend availability. MongoDB stores optional usage events separately, with its own retention policy. Visitor reports are accessible only through authenticated admin endpoints.

## Engineering decisions

### 1. Make repeated uploads safe

A courtside connection can fail after the server has accepted a game. The client therefore retains the exact pending payload for a retry, and the server recognizes an unchanged submission.

For CSV imports, the entire file is validated before any database write. An InnoDB transaction and game-row locking protect the import; conflicting event contents roll back the batch. Reimporting a game does not double its score, and an older CSV cannot reactivate a voided event.

**Inspect:** [Validation](scorekeeper_pipeline/validation.py) · [Transactional imports](scorekeeper_pipeline/database.py) · [Upload client](src/remote.js)

### 2. Preserve history through corrections

Player IDs remain stable when names, jersey numbers, or roster membership change. Event and participation records retain historical attributes.

Administrator corrections require the expected game version, preventing stale edits from silently replacing newer records. Prior documents are retained in an audit table. Participation snapshots also carry a revision and content hash to reject stale or conflicting updates.

**Inspect:** [Correction and audit logic](scorekeeper_remote/repository.py) · [Roster and participation model](docs/roster-lineups.md)

### 3. Separate a successful save from a successful publication

Saving a game and publishing the website are separate outcomes. If publication fails, the database retains the committed game and marks publication as pending. An administrator can retry publishing without submitting the game again.

The publisher selects explicitly allowed public fields. Upload documents, audit history, credentials, and visitor activity are excluded from the public statistics snapshot.

**Inspect:** [Publication state](scorekeeper_remote/repository.py) · [Public artifact builder](scorekeeper_remote/publishing.py)

## Analytics with explicit assumptions

| Analytical question | Implementation choice |
| --- | --- |
| What counts as a game played? | Count actual appearances, including zero-stat appearances; exclude unused bench players. |
| How should shooting rates be combined? | Divide total makes by total attempts instead of averaging game percentages. |
| Can every game contribute to pace and efficiency? | Require sufficient recording completeness; pace also requires reliable duration. Weight aggregate ratings by possessions and pace by duration. |
| What does missing history mean? | Preserve unavailable values and label partial minutes. Do not infer historical lineups. |
| What can plus/minus support? | Calculate it from the lineup saved at each scoring event and display it in individual game reports when coverage is complete. |

A practical data-quality decision: the first recorded game's unreliable duration is treated as unavailable. It remains in basic statistics but is excluded from pace calculations.

**Product usage analytics** adds anonymous page views, player/game opens, selected actions, and approximate active time. Event IDs make retries duplicate-safe; MongoDB applies a 90-day retention policy. Browser opt-out and DNT/GPC signals are respected. Reports distinguish browser/session counts from people and document measurement limits.

Visitor collection is enabled on the hosted deployment; local builds default to disabled. See the [event contract, reporting definitions, and privacy controls](docs/visitor-activity.md).

Current analytical work covers descriptive statistics and product usage measurement. Predictive modeling, causal inference, and validated product experiments are future work.

## Verification

Local verification on **December 31, 2026** used demo games and isolated databases.

| Check | Result |
| --- | --- |
| JavaScript suite, including two browser-driven checks | **85 passed** |
| Python discovery | **57 passed**, 31 database tests skipped in this run |
| Separate database runs | **24 MySQL and 7 MongoDB tests passed** |
| Browser journeys | **5 passed** across offline scoring, corrections, dashboard, uploads and visitor activity |

The dashboard suite passed in Chrome and Edge, including rapid report reopening, reduced motion and score persistence after navigation. Tablet and phone checks used emulated viewports. See the [verification record](document/handoffs/2026-12-31-session-handoff-02.md) for scope and the [project verification steps](.agents/skills/create-verification-skill/SKILL.md) for commands.

Tests cover duplicate and conflicting imports, rollback, stale corrections, uncertain upload outcomes, zero-stat appearances, missing metrics, visitor deduplication, and access restrictions.

```sh
node --test tests/*.test.cjs
python -m unittest discover -s tests
```

Use a current Node.js runtime; Node.js 24 and Python 3.12 match the container configuration. The JavaScript suite includes headless browser checks using Microsoft Edge on Windows or a Chromium executable configured with `EDGE_PATH`. Python dependencies are listed in `requirements.txt`. See the [deployment guide](docs/remote-deployment.md#working-locally) for test setup and the [visitor guide](docs/visitor-activity.md#local-verification) for isolated MongoDB testing.

## Try it yourself

### Record a game locally

```sh
git clone https://github.com/BarryNiu-Wahaha/courtside-scorekeeper.git
cd courtside-scorekeeper
node build.cjs
python -m http.server 8000 --bind 127.0.0.1
```

Open **http://127.0.0.1:8000/Front.html**. Select a squad and five starters, start the clock, and record plays. Local recording requires no database or API credentials. The standalone `Front.html` can also be opened directly in a desktop browser.

### Inspect the ingestion pipeline

Export an event CSV from a locally recorded game, then validate it:

```sh
python -m pip install -r requirements.txt
python -m scorekeeper_pipeline validate path/to/game_events.csv
```

Validation runs without a database connection. The [pipeline guide](docs/mysql-pipeline.md) covers local MySQL setup, imports, migrations, and analytical queries.

### Explore the implementation

| Directory | Responsibility |
| --- | --- |
| [scorekeeper_pipeline/](scorekeeper_pipeline) | CSV contracts, validation, import CLI, and MySQL transactions |
| [scorekeeper_remote/](scorekeeper_remote) | Flask API, authentication, corrections, publication, and MongoDB visitor reporting |
| [sql/](sql) | Relational schemas, migrations, and analytical queries |
| [src/](src) | Recording engine, lineups, persistence, and upload behavior |
| [site/](site) | Public analytics, administration, and visitor instrumentation |
| [tests/](tests) | Unit, API, database integration, and browser checks |

Edit the recorder in `src/` and regenerate `Front.html` with `node build.cjs`.

[User guide](docs/scorekeeper-guide.md) · [API guide](docs/remote-api.md) · [Cloud deployment](docs/remote-deployment.md) · [Design decisions](docs/superpowers/specs)
