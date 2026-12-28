---
name: multi-dialogue-workflow
description: Divide one deliverable across existing planning, implementation and review conversations. Use when a change crosses ownership boundaries or a reviewer needs a reproducible handoff. Keep a single-owner edit in one conversation.
---

# Multi-dialogue workflow

Start with the change that needs to be verified. A task that one person can implement and check independently needs no additional conversation.

## Agree on boundaries

Read the current handoff and check the actual working directories and branches. Look for an existing owner, test, tool or interface before proposing a new one. Assign one writer to each shared file, even when two contributors have separate copies.

| Role | Responsibility | Deliverable |
| --- | --- | --- |
| Lead | Set the goal and resolve ownership conflicts | Scope, acceptance criteria and pending decisions |
| Implementer | Make the agreed change in the assigned checkout | Candidate revision and focused check |
| Verifier | Reproduce the result without editing the candidate | Observations, discrepancies and untested cases |

Roles describe responsibilities. Use existing authorized channels. If a conversation is inaccessible or contact is outside scope, prepare a handoff the user can share.

## Hand off one reproducible result

Give the receiving owner enough information to repeat the check independently.

1. Identify the exact input revision, allowed paths and excluded operations.
2. Name the expected behavior and the artifact that demonstrates it.
3. Record the candidate revision, dependencies outside the commit, reproduction steps and actual outcome.
4. Mark unresolved questions and identify the person who can decide them. Keep merge and publication permissions separate.

If the input changes, tell the receiver which checks used the old input. Preserve work in progress. Queue coordination until a natural break unless continuing would risk data loss.

## Example

A parser author and a report designer both need a new column. The parser author owns the schema. The designer can prepare a layout against a labeled sample while the schema is under review. Once the author delivers a revision, the verifier repeats the import using that revision and reports whether the column survives a round trip. A layout screenshot alone cannot establish that result.
