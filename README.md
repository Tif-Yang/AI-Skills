# AI Skills

A portable collection of agent instructions for parallel development, reproducible checks, 3D art and .NET diagnostics.

## Start here

| Task | Skill | Origin |
| --- | --- | --- |
| Transfer a task without disturbing a checkout | [Worktree handoff](skills/worktree-handoff/SKILL.md) | Original |
| Test a stateful change on a disposable copy | [Isolated validation](skills/isolated-validation/SKILL.md) | Original |
| Plan character topology and modeling | [Character artist](vendor/character-artist/SKILL.md) | [Blender Skills](https://github.com/arjun988/blender-skills), MIT |
| Choose a performance capture method | [Trace collection](vendor/dotnet-trace-collect/SKILL.md) | [.NET Skills](https://github.com/dotnet/skills), MIT |
| Prepare crash diagnostics | [Dump collection](vendor/dump-collect/SKILL.md) | [.NET Skills](https://github.com/dotnet/skills), MIT |
| Use Tripo Studio | [Setup and pinned source](integrations/tripo-studio.md) | External |

Copy one selected skill directory, including its references, into your agent's skills directory. Check for an existing installation before copying. Restart or refresh the client and try one of the [acceptance cases](tests/acceptance.md). A skill does not install a server or grant account access.

## Maintenance

[The catalog](catalog.json) pins upstream revisions and Git blob IDs. Each vendored skill carries its upstream license. Run `python tools/verify.py` after an update. Review changed instructions before installing them.

See [Agent Workflows](https://github.com/Tif-Yang/Agent-Workflows) for a complete handoff example. Keep diagnostic artifacts on the machine where they were collected.
