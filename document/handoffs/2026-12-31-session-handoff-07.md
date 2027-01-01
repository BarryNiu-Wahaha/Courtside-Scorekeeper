# 2026-12-31 | Neon production import

On feature/postgres-neon in .local/postgres-neon, baseline 62686cc. After linking, the owner authorized importing the verified November 14 backup to Neon production. Verified the free plan, organization, project, branch, direct read-write endpoint and client TLS. Confirmed an empty public schema. The isolated MySQL restore used the checksum-verified dump.

The dry run compared all rows and the public snapshot, rolled back and left an empty schema. The second transfer repeated comparisons and committed all eleven tables. Fresh connections verified table counts, deleted record count, audit sequence and snapshot parity including revision 23. Temporary MySQL was shut down. Keep original backups private.

No Render switch, GitHub push, new publication or paid upgrade. Tests for the app link are recorded in the preceding handoff. Production checks were read-only after transfer. No synthetic score writes to production. The dump cannot establish whether there were later unpublished writes. Next, test the API on an isolated branch and obtain explicit approval for deployment and Render cutover. Do not rerun the initial import against the populated database. Restart Codex to load Neon MCP.
