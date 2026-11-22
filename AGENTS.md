# Working on Saudi Context

Work in this project's normal local environment. Run the commands below from the repository root.

## Where to edit

- Edit shared guidance in `skills/saudi-context/references/`. Keep each rule in one guide and link other guides to it. Update its companion under `skills/saudi-context/references/citations/` and preserve the evidence label. [Source conventions](skills/saudi-context/references/core/sources.md)
- Route new guides from the standalone [skill index](skills/saudi-context/SKILL.md) and the relevant specialist in `plugins/skills/`. The exporter turns each specialist Markdown file into its own skill and rewrites links to the packaged library.
- Edit platform manifests in `plugins/<platform>/`. A new adapter needs an `export.json` with the host’s parent skills directory in `skills_path` and a list of manifest files relative to the adapter. [Claude adapter](plugins/claude/export.json)
- Keep the release icon in `plugins/assets/icon.png`. Generate archives on demand with `python3 scripts/export_plugin.py skill` or `python3 scripts/export_plugin.py all`. Git ignores the default output directory, `dist/`.

## Checks

```sh
python3 -B tests/check_skill.py
python3 -B tests/test_export_plugin.py
python3 -I -B skills/saudi-context/scripts/saudi_fields.py --test
node skills/saudi-context/scripts/saudi-fields.mjs --test
```

The export test builds packages in a temporary directory. For guidance changes, also exercise the relevant [agent scenarios](tests/agent-scenarios.md). Read the [changelog](CHANGELOG.md) before editing and record the change there.

## Monthly source review

Check each reference against its sources. Record unresolved claims in the [coverage gaps](research/coverage-gaps.md) and Arabic wording awaiting native review in the [review sheet](research/native-review-sheet.md). Update the review date in the standalone skill after completing the review.
