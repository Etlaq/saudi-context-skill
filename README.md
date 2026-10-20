# Saudi Context

An Agent Skill with defaults for work **in or for Saudi Arabia**: Arabic register and dialect, tone, copy and marketing, sales, operations, culture, calendar and time, software localization (RTL, the riyal sign, form fields, vehicle plates), business automation (company setup, HR, Saudization, government platforms, tax and e-invoicing, PDPL), and compliance (ZATCA, VAT, PDPL). It covers content and business automation alike. Each file gives defaults, decisions and pass/fail checks.

## Install

```sh
npx skills add Etlaq/saudi-context-skill
```

Or clone so `SKILL.md` sits at `~/.claude/skills/saudi-context/SKILL.md`:

```sh
git clone https://github.com/Etlaq/saudi-context-skill ~/.claude/skills/saudi-context
```

The skill is guidance only — no code or tests.

## What it covers

- **Language & tone** — register, dialect, communication defaults, copywriting, marketing, sales, operations, business culture
- **Arabic quality** — an `references/language/arabic-slop.md` pass on every Arabic deliverable; Saudi verse forms, quoting and scansion (`references/language/poetry.md`)
- **Time & calendar** — Asia/Riyadh, Saudi week, Hijri (Umm al-Qura), holidays, Ramadan, Eid, prayer times, date storage
- **Localization** — RTL, bidi, digits, the riyal sign, typography, UI copy mechanics
- **Forms & fields** — entry, storage, validation, masking; per-field shapes and option lists
- **Vehicle plates** — the 17-letter mapping, reading order, plate form and storage
- **Compliance** — VAT, ZATCA e-invoicing; PDPL, field privacy classes, data residency
- **Business automation** — company setup, HR, Saudization, government platforms, forms and fields, tax and e-invoicing, data protection
- **Sources** — precedence, claim labels, which authority to check

## Files

| Path | Contents |
|---|---|
| `SKILL.md` | Global defaults and the routing table |
| `references/language/dialects.md`, `references/language/communication-defaults.md`, `references/language/copywriting.md`, `references/business/marketing.md`, `references/business/sales-ecommerce.md`, `references/business/operations.md`, `references/business/business-culture.md` | Language, tone, content and business practice |
| `references/language/arabic-slop.md`, `references/language/poetry.md` | Tells of AI-generated and translated Arabic, and the pass that removes them; Saudi verse forms, quoting, scansion and copyright |
| `references/core/calendar-time.md` | Time zone, the Saudi week, Hijri, holidays, Ramadan and Eid, prayer times, date storage |
| `references/localization/arabic-ui.md` | RTL, bidi, digits, the riyal sign, typography, UI copy mechanics |
| `references/localization/forms-and-fields.md`, `references/localization/fields/*.md` | Form entry, storage, validation and masking; per-field shapes and option lists |
| `references/localization/license-plates.md` | The 17-letter plate mapping, reading order, plate form and storage |
| `references/compliance/tax-einvoicing.md`, `references/compliance/data-protection.md` | ZATCA and VAT; PDPL, field privacy classes and residency |
| `references/core/sources.md` | Source precedence, claim labels and which authority to check |
| `references/assets/saudi-riyal-symbol.svg` | A copy of SAMA's riyal-sign artwork |
| `research/` | Maintainers only: research record, recorded disagreements and notes. Reference files cite it as evidence; the routing table does not load it |

## Conventions

- Reference files use the same sections: Defaults, Decision guide, Core knowledge, Check before delivering, Sources (which opens with where to verify). Facts are as of 2026.
- Each rule has one owner file; other files point to it.
- Claims keep their label wherever they are repeated. `references/core/sources.md` defines the set: **verify**, **unverified**, **secondary-only**, **inferred**, **de facto**, **product default**, **not publicly documented**.
- Sample copy is illustrative; hard legal and format rules are stated as such.
- This skill is orientation, not legal, tax or immigration advice.

## Maintenance

Review this skill at least monthly. If a month has passed since the last update, consider updating regulated figures, fees, licences, quotas and dates, and refresh any "as of" notes before relying on them.

## License

[Unlicense](LICENSE) (public domain), except `references/assets/saudi-riyal-symbol.svg`, which is SAMA's artwork under SAMA's terms.
