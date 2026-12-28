# Workflow skills

Eight optional skills for planning, reviewing and improving work with an assistant. This English index links to the original Chinese instructions. No third-party skill is installed by opening this page.

## Pick one small intervention

| When you need to… | Skill | What to ask for |
| --- | --- | --- |
| Confirm the intended outcome | [potato-restate](https://github.com/Chee-0806/potato-skills/blob/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8/skills/potato-restate/SKILL.md) | Restate the goal and sequence before acting. |
| Try an approach with existing tools | [potato-plain-first](https://github.com/Chee-0806/potato-skills/blob/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8/skills/potato-plain-first/SKILL.md) | Run one small trial and report the result. |
| Remove unnecessary scope | [potato-simplify](https://github.com/Chee-0806/potato-skills/blob/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8/skills/potato-simplify/SKILL.md) | Identify the smallest version that still meets the goal. |
| Investigate accumulating exceptions | [potato-no-patch](https://github.com/Chee-0806/potato-skills/blob/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8/skills/potato-no-patch/SKILL.md) | Find the underlying rule that keeps failing. |
| Check a completed deliverable | [potato-verify](https://github.com/Chee-0806/potato-skills/blob/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8/skills/potato-verify/SKILL.md) | Compare observed behavior with each acceptance criterion. |
| Review an ongoing delegation | [potato-blindspots](https://github.com/Chee-0806/potato-skills/blob/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8/skills/potato-blindspots/SKILL.md) | Find missing decisions, permissions and escalation points. |
| Preserve a proven routine | [potato-save-skill](https://github.com/Chee-0806/potato-skills/blob/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8/skills/potato-save-skill/SKILL.md) | Turn a repeated procedure into a narrowly scoped skill. |
| Review the full delivery process | [poteto-method](https://github.com/mrtransition/poteto-method/blob/e0872ef2535523370b1d690f44f633eaf788197b/SKILL.md) | Connect a clear brief to independent checks and regression tests. |

## Example

A report generator exports the correct number of rows but omits a column. Start with **potato-verify** to document the missing field. If the same issue returns after several fixes, use **potato-no-patch** to trace the field mapping. Once the fix is repeatable, capture the test procedure with **potato-save-skill**.

## Sources and revision checks

- [Chee-0806 / potato-skills, v1.7.0](https://github.com/Chee-0806/potato-skills/tree/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8) provides the seven individual skills, under its [MIT license](https://github.com/Chee-0806/potato-skills/blob/87ef4584b934772a7eaeb3d6ecc2b9407fa611e8/LICENSE).
- [mrtransition / poteto-method](https://github.com/mrtransition/poteto-method/tree/e0872ef2535523370b1d690f44f633eaf788197b) provides the broader method, under its [MIT license](https://github.com/mrtransition/poteto-method/blob/e0872ef2535523370b1d690f44f633eaf788197b/LICENSE). Keep its references beside the entry point.

The spellings **potato** and **poteto** follow their respective upstream projects. The [catalog](../catalog.json) records the reviewed revisions and file IDs. A path of `.` means the repository root. When updating a pin, review changed instructions and references, then update the link and file IDs together.
