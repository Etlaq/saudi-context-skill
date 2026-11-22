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

Or clone it into a folder named `saudi-context` (the folder must match the skill name):

```sh
git clone https://github.com/Etlaq/saudi-context-skill ~/.claude/skills/saudi-context
```

The repo is private, so you need access and Git credentials.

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

Start with [SKILL.md](SKILL.md) to find the guide for your task. Each topic guide links to its sources. Worked examples link back to the guides they use.

## Scripts

The Python and Node field validators take one value and print JSON. Python needs the optional `hijridate` package for Gregorian-to-Hijri conversion.

```sh
python3 -I -B scripts/saudi_fields.py iban 'SA03 8000 0000 6080 1016 7519'
node scripts/saudi-fields.mjs plate 'ص و ل ٠٥٢٨'
```

Format and checksum checks can catch typing errors. Only the issuer can confirm identity or account ownership. See [`scripts/README.md`](scripts/README.md).

## Maintenance

- Read `CHANGELOG.md` before editing and add an entry when you're done.
- Each rule has one owner file; others point to it. Claims keep their label (verify, unverified, secondary-only, inferred…; see `references/core/sources.md`).
- Before merging, run `python3 tests/check_skill.py` for routes and citation links, `python3 -I -B scripts/saudi_fields.py --test` and `node scripts/saudi-fields.mjs --test` for field behaviour, and the relevant cases in `tests/agent-scenarios.md`.
- Review monthly: check every reference, log what couldn't be verified in `research/coverage-gaps.md`, then update the date at the top of `SKILL.md`. Arabic wording awaiting a native speaker is in `research/native-review-sheet.md`.

This is orientation, not legal, tax or medical advice.

## License

[Unlicense](LICENSE), except `references/assets/saudi-riyal-symbol.svg` (SAMA's artwork, SAMA's terms).
