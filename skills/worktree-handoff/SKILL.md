---
name: worktree-handoff
description: Prepare a read-only handoff when a Git task moves between worktrees, branches, or reviewers. Use for ownership and revision checks before resuming parallel work.
---

# Worktree handoff

1. Read the assignment and the checkout's collaboration rules. Identify the expected branch, owner and files in scope.
2. From the checkout, run the following read-only checks.

```sh
git rev-parse --show-toplevel
git worktree list --porcelain
git branch --show-current
git rev-parse HEAD
git --no-optional-locks status --short --branch
```

3. Compare the observed checkout with the assignment. An empty branch name means detached HEAD. If the branch belongs to a different checkout, identify the correct checkout and stop before editing. Never switch another session's branch.
4. Separate committed changes from staged, unstaged and untracked work. A commit ID alone cannot reproduce a dirty checkout. Leave pending changes in place.
5. Give the next owner a compact handoff with the revision, scope, pending files, checks performed, missing evidence and next decision. Use relative paths in anything shared.

A passing check establishes only what was tested. Record approval separately and only when the reviewer explicitly accepts the tested revision and scope.
