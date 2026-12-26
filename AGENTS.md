# AI-Skills maintenance

## Scope

Keep original skills under `skills/` and upstream snapshots under `vendor/`. Preserve notices, pin revisions in `catalog.json` and keep external-only dependencies in `integrations/`. Review one trigger and one negative example for each changed skill. Run `python tools/verify.py` and exercise the relevant cases in `tests/acceptance.md`.

## Review and delivery

- Check the branch, working tree and staged changes before editing. Leave unrelated files alone.
- Use English for public documentation, examples and commit subjects. Keep third-party notices intact.
- Use a short branch for each change. Prefix the commit subject with the affected area.
- Summarize the change, checks, limitations and rollback path in the review. Publish only the scope approved by the owner.
- Keep credentials, private code, proprietary data, local paths, raw traces and model transcripts out of public commits. Use synthetic examples.
- Tag a release only when the interface or instructions are ready for others to reuse.

## Related collections

[Agent-Workflows](https://github.com/Tif-Yang/Agent-Workflows) · [AI-Lab](https://github.com/Tif-Yang/AI-Lab) · [AI-Evals](https://github.com/Tif-Yang/AI-Evals) · [Knowledge-Base](https://github.com/Tif-Yang/Knowledge-Base)
