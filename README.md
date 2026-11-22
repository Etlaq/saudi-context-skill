# Saudi Context

![Najdi mud-brick towers joined by circuit lines](.github/banner.png)

Write Saudi Arabic, localise digital products for Saudi users, or research local services and regulations. Install the standalone skill for a single entry point, or install the plugin to let your host select among five specialists. Browse the [guide index](skills/saudi-context/SKILL.md) for worked examples and sources.

## Install the standalone skill

```sh
npx skills add Etlaq/saudi-context-skill
```

For a local install, copy [the skill directory](skills/saudi-context) into your client’s skills folder. Keep the repository checkout elsewhere. A private checkout requires Git credentials.

### Generate a ZIP for manual upload

Run the exporter from the repository root with Python 3.9 or later. It uses the standard library.

```sh
python3 scripts/export_plugin.py skill
```

Upload `dist/saudi-context.zip` as-is. Generate a fresh ZIP whenever you need the current skill.

## Export a plugin

| Plugin skill | Use it for |
|---|---|
| `saudi-arabic-writing` | Write or review translations, Saudi Arabic copy and ministry letters. |
| `saudi-culture` | Choose regional imagery, plan around the local calendar or explain a public service. |
| `saudi-digital-products` | Design RTL interfaces, validate Saudi fields and review product launches. |
| `saudi-commerce` | Plan a campaign, run an event, set up a company or sell online. |
| `saudi-regulation` | Research tax, privacy, sector licences and food safety reporting. |

For example, to use the plugin in Claude Code, run these commands from the repository root.

```sh
python3 scripts/export_plugin.py claude
unzip -o dist/saudi-context-claude.zip -d dist/claude
claude --plugin-dir "$PWD/dist/claude"
```

Use `--list` to see export targets or `all` to build every plugin. Each archive is named `dist/saudi-context-<target>.zip`. Keep the extracted directory together so the skills can read the shared library.

| Target | How to use the ZIP |
|---|---|
| `openai` | OpenAI portable plugin with a Codex compatibility manifest. Unzip into a plugin directory for a local Codex marketplace, or use the ZIP in an applicable plugin upload workflow. [OpenAI packaging guide](https://developers.openai.com/plugins/build/plugins) |
| `claude` | Unzip into a directory, then run `claude --plugin-dir /path/to/directory`. [Claude Code manifest reference](https://code.claude.com/docs/en/plugins-reference) |
| `grok` | Unzip into a directory, then run `grok plugin install /path/to/directory`. Grok Build supports the Claude plugin format. [Grok Build plugin guide](https://docs.x.ai/build/features/skills-plugins-marketplaces) |
| `portable` | Root `plugin.json` and standard `skills/` layout for hosts that implement the Agent Plugins format. |

## Field helpers

The Python and Node field validators take one value and print JSON. Python needs the optional `hijridate` package for Gregorian-to-Hijri conversion.

```sh
python3 -I -B skills/saudi-context/scripts/saudi_fields.py iban 'SA03 8000 0000 6080 1016 7519'
node skills/saudi-context/scripts/saudi-fields.mjs plate 'ص و ل ٠٥٢٨'
```

Format and checksum checks can catch typing errors. Only the issuer can confirm identity or account ownership. See [`scripts/README.md`](skills/saudi-context/scripts/README.md).

## Maintenance

See [AGENTS.md](AGENTS.md) for the repository layout, packaging instructions, checks and monthly source review. The guides provide orientation on legal, tax and medical topics.

## License

[Unlicense](LICENSE). The Saudi riyal symbol is SAMA artwork and subject to its terms. [Asset notice](skills/saudi-context/NOTICE.md)
