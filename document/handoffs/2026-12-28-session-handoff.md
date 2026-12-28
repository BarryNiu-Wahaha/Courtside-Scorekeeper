# 2026-12-28 14:29 UTC | D:\Downloads\GCMC\Experiences&Project\ScoreKeeper\.local\main-refresh

Claims reflect this session. Check the files and Git state when resuming.

## Current objective

Equip CourtSide with short, project-local verification and release instructions. The active main worktree is .local/main-refresh. The outer checkout contains independent work on refactor/junior-readable-code.

## Completed work

UI commit c548dff reached GitHub main. Prior verification covered 85 Node tests, 57 passing Python tests with 31 skipped, and the Edge dashboard journey. Read the December 27 record for the baseline and implementation details. No deployment was performed. This session changed skill documentation only.

## Key decisions and rationale

Selected four standalone skills from Lauren Tan's pstack in cursor/plugins at 2f87c854fe3e2fcda44ca86b46ede35aad3c46b7. The CourtSide editions cover running acceptance checks, maintaining them, writing behavior assertions and sequencing releases. The existing subtraction skill covers code cleanup. Only the tailored entry points and MIT licenses belong in Git. Avoid pulling the upstream orchestration workflow into ordinary scorekeeper maintenance.

## Relevant modified files

See .agents/skills/ for the project skills. The verification entry lists the exact local build and test commands. The release sequencing entry distinguishes source publication from production deployment.

## Failed attempts and lessons

The earlier Edge check needed a site built with the publisher and a dummy API base to enable hosted navigation. Running the standalone HTML in its place gave a misleading failure. The default Python environment lacked Flask. The msba environment ran the suite successfully.

## Outstanding issues and next steps

This documentation pass checked skill names and files. Application suites were last run for the UI commit. Verify the latest UI on a physical iPad and confirm database migration and restore status separately. Whole-project 50 percent reduction remains unproven. For the next product change, run the verification entry against the affected journey and record skips alongside passes.
