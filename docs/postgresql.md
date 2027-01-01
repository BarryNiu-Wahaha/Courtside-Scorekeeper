# CourtSide on PostgreSQL

The API and CSV importer use Psycopg when DATABASE_URL_UNPOOLED or DATABASE_URL is present. Omitting both selects the legacy MySQL driver. MongoDB visitor activity and static dashboard hosting are unchanged.

## Neon CLI environment

Use the linked worktree. Neon CLI writes .env.local by default. Load this file explicitly for the process you intend to connect. For example, run `python -m flask --env-file .env.local --app scorekeeper_remote.app:create_app routes` with the app secrets configured. The API, CSV importer and transfer command prefer DATABASE_URL_UNPOOLED over DATABASE_URL to preserve session locks. On Render set DATABASE_URL to the direct URL in service secrets. Do not include secrets in Git or build output. Keep test processes separate from live credentials.

## Local checks

Install requirements.txt and set PG_BIN to the directory containing initdb, postgres and pg_ctl. Run the following from the repository root.

```sh
python tests/run_postgres_tests.py
```

This creates a password-protected loopback cluster and a new database per case. The runner closes and removes the cluster on exit. It exercises imports, rollback, concurrent uploads, audit records, publication locking and snapshot consistency. The MySQL Workbench example is skipped.

## Restore an existing season

1. Keep the original dump, checksum manifest and reference public JSON private. Verify the dump checksum. Restore the trusted dump into a dedicated temporary MySQL server bound to 127.0.0.1. Freeze writes and reconcile any unpublished records before production cutover.
2. Supply MYSQL_PORT, MYSQL_DATABASE, MYSQL_USER and MYSQL_PASSWORD for the isolated source through the process environment. The transfer reads a consistent read-only snapshot. It accepts only the eleven CourtSide tables.
3. Use a new empty PostgreSQL database. For Neon select the direct, unpooled endpoint. Store the URL in the private DATABASE_URL environment variable. Remote connections require verified TLS. Publication uses a session advisory lock across the external publish step. A transaction pool cannot preserve that session. See [Neon pooling](https://neon.com/docs/connect/connection-pooling).
4. Run the dry run below with a private path to the reference JSON. It writes to the target inside a transaction and rolls back after comparison. Use only an approved target even for rehearsal. Do not run schema initialization before importing.
5. After checking the counts, run the second command to commit. Both commands compare the complete rows and public snapshot before commit. They refuse a populated target. Historical deletion flags, audit IDs, original payloads, lineups and publication revision are preserved. Only the generated snapshot timestamp is excluded from comparison.

```sh
python -m scorekeeper_pipeline.to_postgres --snapshot PATH_TO_REFERENCE_JSON
python -m scorekeeper_pipeline.to_postgres --snapshot PATH_TO_REFERENCE_JSON --apply
```

For a blank installation without historical data use `python -m scorekeeper_remote migrate` instead. Keep production secrets out of command arguments, logs and Git.

## Cutover and recovery

After deployment authorization, configure the Render service with the direct DATABASE_URL secret and deploy the tested revision. Verify roster and public snapshot parity before admitting writes. Test duplicate upload, correction, deletion, restore and publication on an isolated branch. Keep the previous public snapshot available while writes are paused. Take regular independent PostgreSQL backups and verify recovery into another isolated database.

If validation fails, freeze new writes and retain the target for investigation. Revert the service revision and configuration only if the previous backend is reachable and all new writes have been reconciled. The retired Aiven endpoint is not a working fallback. Keep recording offline until a verified backend is available.
