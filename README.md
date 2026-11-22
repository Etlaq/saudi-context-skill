<p align="center">
  <img src=".github/banner.png" alt="Najdi mud-brick towers joined by circuit lines" width="100%">
</p>

<h1 align="center">Saudi context for AI agents</h1>

<p align="center">
  An <a href="https://agentskills.io">Agent Skill</a> that helps agents write Saudi Arabic, localise products and research Saudi rules and services.<br>
  Topic guides point to the authorities responsible for time-sensitive claims.
</p>

---

## Install

```sh
npx skills add Etlaq/saudi-context-skill
```

### Generate a ZIP for manual upload

From the repository root, run this command with Python 3.9 or later. It uses only the standard library.

```sh
python3 scripts/export_plugin.py skill
```

Upload `dist/saudi-context.zip` as-is. Git ignores `dist/`, so run the command again whenever you need a ZIP of the current skill.

### Install from a local checkout

For a manual install, copy the [skill directory](skills/saudi-context) into your client's skills folder. From a checkout, for example:

```sh
mkdir -p ~/.claude/skills
cp -R skills/saudi-context ~/.claude/skills/
```

If you previously cloned the repository directly into a client's skills folder, keep the checkout elsewhere and install the nested skill. Access to the private repository requires Git credentials.

## Export a plugin

Run the exporter from the checkout with Python 3.9 or later. Each ZIP contains the platform manifest, the same skill, its guides, citation files, field helpers and food-delivery claim register.

```sh
python3 scripts/export_plugin.py --list
python3 scripts/export_plugin.py openai
python3 scripts/export_plugin.py claude
python3 scripts/export_plugin.py grok
python3 scripts/export_plugin.py all --output-dir dist
```

| Target | How to use the ZIP |
|---|---|
| `openai` | OpenAI portable plugin with a Codex compatibility manifest. Unzip into a plugin directory for a local Codex marketplace, or use the ZIP in an applicable plugin upload workflow. [OpenAI packaging guide](https://developers.openai.com/plugins/build/plugins) |
| `claude` | Unzip into a directory, then run `claude --plugin-dir /path/to/directory`. [Claude Code manifest reference](https://code.claude.com/docs/en/plugins-reference) |
| `grok` | Unzip into a directory, then run `grok plugin install /path/to/directory`. Grok Build supports the Claude plugin format. [Grok Build plugin guide](https://docs.x.ai/build/features/skills-plugins-marketplaces) |
| `portable` | Root `plugin.json` and standard `skills/` layout for hosts that implement the Agent Plugins format. |

For example, `unzip dist/saudi-context-claude.zip -d dist/claude` creates the directory to pass to Claude Code. The exporter runs locally and needs no API credentials. Historical research links point back to this repository.

To add a platform, create `plugins/<platform>/export.json` alongside its manifest files. Set `skill_path` to the host’s skill directory including the skill name, and list the files to copy with paths relative to that adapter. The exporter discovers the target automatically. The [Claude adapter](plugins/claude/export.json) is a complete example.

## What's inside

| Area | Coverage |
|---|---|
| ✍️ **Arabic** | Saudi register and dialects, copywriting, transcreation, poetry, voice-over, Quran and hadith citation |
| 💼 **Business** | Marketing, sales, events and outdoor activations, company setup, HR and Saudization, ownership, official documents |
| ⚖️ **Law and tax** | Courts and Najiz, contracts, VAT and ZATCA e-invoicing, PDPL |
| 🏛️ **Government and daily life** | Ministries, Absher and Iqama services, Hijri calendar, holidays, Ramadan |
| 💻 **Software** | RTL, riyal sign, form fields (ID, phone, IBAN, VAT), licence plates, Arabic SEO, cloud and AI providers |
| 🏗️ **Sectors** | Food, food delivery safety, real estate, tourism, fintech, capital markets, health, education, logistics, media |

Worked examples include a Ramadan campaign, landing page, sign-up flow, ministry letter, store policies and product brief.

## How it works

Start with [SKILL.md](skills/saudi-context/SKILL.md) to find the guide for your task. Each topic guide links to its sources. Worked examples link back to the guides they use.

## Scripts

The Python and Node field validators take one value and print JSON. Python needs the optional `hijridate` package for Gregorian-to-Hijri conversion.

```sh
python3 -I -B skills/saudi-context/scripts/saudi_fields.py iban 'SA03 8000 0000 6080 1016 7519'
node skills/saudi-context/scripts/saudi-fields.mjs plate 'ص و ل ٠٥٢٨'
```

Format and checksum checks can catch typing errors. Only the issuer can confirm identity or account ownership. See [`scripts/README.md`](skills/saudi-context/scripts/README.md).

## Maintenance

- Read `CHANGELOG.md` before editing and add an entry when you're done.
- Each rule has one owner file; others point to it. Claims keep their label (verify, unverified, secondary-only, inferred…; see [sources](skills/saudi-context/references/core/sources.md)).
- Before merging, run `python3 tests/check_skill.py` for routes and citation links, `python3 -I -B skills/saudi-context/scripts/saudi_fields.py --test` and `node skills/saudi-context/scripts/saudi-fields.mjs --test` for field behaviour, and the relevant cases in `tests/agent-scenarios.md`.
- Review monthly: check every reference, log what couldn't be verified in `research/coverage-gaps.md`, then update the date at the top of `skills/saudi-context/SKILL.md`. Arabic wording awaiting a native speaker is in `research/native-review-sheet.md`.

This is orientation, not legal, tax or medical advice.

## License

[Unlicense](LICENSE), except `skills/saudi-context/references/assets/saudi-riyal-symbol.svg` (SAMA's artwork, SAMA's terms).
