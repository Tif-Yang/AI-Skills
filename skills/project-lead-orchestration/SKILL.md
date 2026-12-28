---
name: project-lead-orchestration
description: Coordinate an existing project with multiple workstreams, dependencies and review decisions. Use to plan stages, resolve blocked handoffs or summarize delivery status across teams. For a single change, use a smaller handoff.
---

# Project lead orchestration

Keep the delivery plan tied to observable results. Read the current assignments, project instructions and accepted revisions before proposing work. Verify any reported status against the latest available evidence. If a status is unavailable, say so.

## Build a short plan

Keep one row per deliverable. Identify the owner, current input, next measurable result and dependency. Name one person responsible for changing each shared interface.

| Deliverable | Owner | Input | Evidence needed | Decision |
| --- | --- | --- | --- | --- |
| Import format | Data maintainer | Approved field list | Round-trip fixture | Review missing fields |
| Preview | Interface maintainer | Sample record | Narrow and wide renders | Confirm layout |
| Release | Integrator | Reviewed revisions | Matching build and test record | Await release approval |

Use separate rows when two outputs can be accepted independently. Keep a shared dependency visible in both rows. Do not dispatch an already active assignment again.

## Respond to changes

- **New evidence.** Record the exact version, check and result. Mark the work ready for review only within the tested scope.
- **Failed check.** Keep the failing case and the smallest reproduction. After repeated failures, change the hypothesis or ask for an independent review through an authorized channel.
- **Changed input.** Identify consumers of the old revision. Reopen the affected checks and let independent work continue.
- **Busy contributor.** Leave a non-urgent update for a natural break. Do not interrupt a running build or switch a shared checkout.
- **Idle contributor.** Check whether a deliverable is missing before proposing more work. Completed assignments can remain idle.

## Report the decision

Report what changed, the supporting evidence, what remains unverified and the next decision. When an approval arrives, record its scope and revision. Approval to retain a sample, merge a change and publish a release are distinct decisions.

For example, a new schema invalidates the import result if a required field changes. Keep the layout review if its inputs are unaffected. Hold the release until the updated import check passes and the release is authorized.
