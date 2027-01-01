# 2026-12-31 | Application size and recovery

Local main baseline 1493c29. The chosen measure counts Git blob bytes for src, site, both Python packages, sql, build.cjs, scripts/build-site.cjs and tracked Front.html. Application size fell from 433646 to 315848 bytes. Handwritten files went from 320210 to 315848 bytes. Explanatory comment and docstring lines fell from 59 to 1. Build markers use explicit template tokens. The standalone HTML now builds locally and the publisher builds it on a clean checkout when missing.

Node passed 85 tests. Python discovery passed 57 with 31 skipped, then isolated MySQL passed 24 and MongoDB passed 7. Offline smoke passed on a clean index export. Corrections, remote and dashboard checks passed. The visitor backup assertion failed under concurrent load and passed on a separate run. Physical iPad untested.

The old Render-configured Aiven hostname did not resolve. Aiven retired free MySQL on December 21. Account deletion and later unpublished writes remain unconfirmed. Verified the November dump checksum and all 11 table fingerprints on an isolated restore. Rebuilt public games, roster and revision matched the hosted snapshot. Recovery files are private and outside Git.

Local changes only. No deployment, paid upgrade or remote database writes. Next evaluate a replacement with the isolated migration and concurrency tests before switching the API. Keep the original dump for audit and deleted records.
