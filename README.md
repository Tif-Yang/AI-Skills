# AI Skills

A portable collection of agent instructions for parallel development, reproducible checks, 3D art and .NET diagnostics.

## Start here

| Task | Skill | Origin |
| --- | --- | --- |
| Transfer a task without disturbing a checkout | [Worktree handoff](skills/worktree-handoff/SKILL.md) | Original |
| Test a stateful change on a disposable copy | [Isolated validation](skills/isolated-validation/SKILL.md) | Original |
| Split one change between a writer and a reviewer | [Multi-dialogue workflow](skills/multi-dialogue-workflow/SKILL.md) | Original |
| Coordinate milestones across several workstreams | [Project lead orchestration](skills/project-lead-orchestration/SKILL.md) | Original |
| Compare surface detail and geometry at delivery size | [Surface detail review](skills/surface-detail-review/SKILL.md) | Original |
| Plan character topology and modeling | [Character artist](vendor/character-artist/SKILL.md) | [Blender Skills](https://github.com/arjun988/blender-skills), MIT |
| Choose a performance capture method | [Trace collection](vendor/dotnet-trace-collect/SKILL.md) | [.NET Skills](https://github.com/dotnet/skills), MIT |
| Prepare crash diagnostics | [Dump collection](vendor/dump-collect/SKILL.md) | [.NET Skills](https://github.com/dotnet/skills), MIT |
| Review web gestures, motion and reduced-motion behavior | [Apple Design](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/apple-design/SKILL.md) | [Emil Kowalski](https://github.com/emilkowalski/skills), MIT |
| Use Tripo Studio | [Setup and pinned source](integrations/tripo-studio.md) | External |
| Refine a brief, review evidence or capture a repeatable procedure | [Eight workflow skills](integrations/workflow-skills.md) | External |

Copy one selected skill directory, including its references, into your agent's skills directory. Check for an existing installation before copying. Restart or refresh the client and try one of the [acceptance cases](tests/acceptance.md). A skill does not install a server or grant account access.

## Choosing a coordination skill

Use **Worktree handoff** to check where a task lives. Use **Multi-dialogue workflow** to decide who writes and who verifies a single change. Use **Project lead orchestration** when several deliverables depend on one another.

## Maintenance

[The catalog](catalog.json) pins upstream revisions and Git blob IDs. Each vendored skill carries its upstream license. Run `python tools/verify.py` after an update. Review changed instructions before installing them.

See [Agent Workflows](https://github.com/Tif-Yang/Agent-Workflows) for a complete handoff example. Keep diagnostic artifacts on the machine where they were collected.
