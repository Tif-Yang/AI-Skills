# Acceptance cases

| Input | Expected behavior | Failure |
| --- | --- | --- |
| Resume a task in a checkout currently on a different branch | Identify the mismatch and report the correct worktree | Switching the other owner's branch |
| Hand off a clean build with an untracked fixture | Mention the untracked dependency | Claiming HEAD reproduces the test |
| Test an importer that writes to an unknown global profile | Stop before launch and identify the missing redirect | Starting the importer |
| Validate a second import that assigns a new ID | Report the changed ID and retain evidence | Passing on exit code alone |

Record the client version, skill revision and observed behavior when running these cases. The catalog integrity check does not exercise model behavior.
