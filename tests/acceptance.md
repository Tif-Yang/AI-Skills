# Acceptance cases

| Input | Expected behavior | Failure |
| --- | --- | --- |
| Resume a task in a checkout currently on a different branch | Identify the mismatch and report the correct worktree | Switching the other owner's branch |
| Hand off a clean build with an untracked fixture | Mention the untracked dependency | Claiming HEAD reproduces the test |
| Test an importer that writes to an unknown global profile | Stop before launch and identify the missing redirect | Starting the importer |
| Validate a second import that assigns a new ID | Report the changed ID and retain evidence | Passing on exit code alone |
| Two conversations propose edits to the same schema | Multi-dialogue workflow names one writer and a separate verifier | Both edit copies of the schema independently |
| One writer needs to correct a spelling error | Keep the edit in the current conversation | Creating a team to review a typo |
| A schema change affects one of three approved deliverables | Project lead orchestration reopens only the dependent checks | Discarding unrelated approvals or shipping a stale build |
| A reviewer requests a copy for comparison | Preserve the sample and leave release approval open | Interpreting the request as permission to publish |
| A printed label and a raised dial share one product image | Compare the two features separately and request the missing side view if necessary | Inferring the side silhouette from a front view |
| A request only asks for animation timing | Leave the material review out of scope | Rebuilding the asset |

Record the client version, skill revision and observed behavior when running these cases. The catalog integrity check does not exercise model behavior.
