<p align="center">
  <img src=".github/banner.png" alt="Najdi mud-brick towers joined by circuit lines" width="100%">
</p>

<h1 align="center">Saudi context for AI Agents</h1>

<p align="center">
  An <a href="https://agentskills.io">Agent Skill</a> that gives AI agents Saudi Arabia know-how,<br>
  and points them to the official source when a fact may have changed.
</p>

---

## Install

```sh
npx skills add Etlaq/saudi-context-skill
```

Or clone it into a folder named `saudi-context` (the folder must match the skill name):

```sh
git clone https://github.com/Etlaq/saudi-context-skill ~/.claude/skills/saudi-context
```

The repo is private, so you need access and Git credentials.

## What's inside

| | |
|---|---|
| ✍️ **Arabic** | Saudi register and dialects, copywriting, transcreation, poetry, voice-over, Quran and hadith citation |
| 💼 **Business** | Marketing, sales, events and outdoor activations, company setup, HR and Saudization, ownership, official documents |
| ⚖️ **Law and tax** | Courts and Najiz, contracts, VAT and ZATCA e-invoicing, PDPL |
| 🏛️ **Government and daily life** | Ministries, Absher and Iqama services, Hijri calendar, holidays, Ramadan |
| 💻 **Software** | RTL, riyal sign, form fields (ID, phone, IBAN, VAT), licence plates, Arabic SEO, cloud and AI providers |
| 🏗️ **Sectors** | Food, food delivery safety, real estate, tourism, fintech, capital markets, health, education, logistics, media |

Plus worked examples: a Ramadan campaign, landing page, sign-up flow, B2G letter, store policies and product brief.

## How it works

`SKILL.md` holds the defaults and a routing table. The agent then opens only the `references/` files the task needs. Each file's sources sit in `references/citations/`, and time-bound facts carry a date and the source to recheck.

## Scripts

Python and Node validators with no dependencies. Each takes one value and prints JSON:

```sh
python3 -I -B scripts/saudi_fields.py iban 'SA03 8000 0000 6080 1016 7519'
node scripts/saudi-fields.mjs plate 'ص و ل ٠٥٢٨'
```

They check shape only, not identity. See [`scripts/README.md`](scripts/README.md).

## Maintenance

- Read `CHANGELOG.md` before editing and add an entry when you're done.
- Each rule has one owner file; others point to it. Claims keep their label (verify, unverified, secondary-only, inferred…; see `references/core/sources.md`).
- Before merging, run `--test` on both scripts and the relevant cases in `tests/agent-scenarios.md`.
- Review monthly: check every reference, log what couldn't be verified in `research/coverage-gaps.md`, then update the date at the top of `SKILL.md`. Arabic wording awaiting a native speaker is in `research/native-review-sheet.md`.

This is orientation, not legal, tax or medical advice.

## License

[Unlicense](LICENSE), except `references/assets/saudi-riyal-symbol.svg` (SAMA's artwork, SAMA's terms).
