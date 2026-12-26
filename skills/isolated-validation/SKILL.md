---
name: isolated-validation
description: Plan or run a reproducible check of a stateful application using synthetic data and disposable writable directories. Use for save migration, import or compatibility tests.
---

# Isolated validation

Identify what the application reads and where it writes saves, caches and logs. Check for global paths, shared databases and network sync before launching.

1. Pick the smallest synthetic fixture that exercises the change. Record expected fields, invariants and the input digest.
2. Give each run a fresh temporary directory. Copy the fixture into it and redirect every writable location using documented application flags or process-local settings.
3. If a write destination is unknown, stop before launching and report the missing isolation mechanism. Do not use the active profile to discover it.
4. Run the narrow check. Capture the exit code and compare the actual output with each invariant. Confirm the original fixture has the same digest.
5. Report the revision, command with portable paths, expected and observed results, and anything untested. Keep raw logs local. Remove only scratch data created by this run unless needed for review.

For a migration, include a second pass over the migrated copy. A second migration that silently changes an identifier is a failure even when both runs exit successfully.
