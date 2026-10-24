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

The skill is guidance plus small reference scripts (`scripts/`, Python and JavaScript, with self-tests).

## What it covers

- **Language & tone** — register, dialect, communication defaults, copywriting, marketing, sales, operations, business culture
- **Arabic quality** — an `references/language/arabic-slop.md` pass on every Arabic deliverable; Saudi verse forms, quoting and scansion (`references/language/poetry.md`)
- **Religious text** — Quran, tafsir and hadith fetched through MCP servers, cited and graded, kept out of commerce
- **Content production** — social and video scripts, creator briefs, shot lists, content calendar, community replies, AI-generated media
- **Digital products** — website and app launch (login, messaging, tracking consent, hosting, accessibility, app stores), Arabic SEO and site search, domains
- **Time & calendar** — Asia/Riyadh, Saudi week, Hijri (Umm al-Qura), holidays, Ramadan, Eid, prayer times, date storage
- **Localization** — RTL, bidi, digits, the riyal sign, typography, UI copy mechanics
- **Forms & fields** — entry, storage, validation, masking; per-field shapes and option lists
- **Vehicle plates** — the 17-letter mapping, reading order, plate form and storage
- **Compliance** — VAT, ZATCA e-invoicing; PDPL, field privacy classes, data residency
- **Business automation** — company setup, HR, Saudization, government platforms, forms and fields, tax and e-invoicing, data protection
- **Transcreation** — English-to-Saudi-Arabic workflow, brand-voice template, termbase, Arabic plurals
- **Culture and behaviour** — differences inside KSA (region, generation, expats), adapting content from other markets, what has relaxed vs not, consumer and digital behaviour
- **Sectors** — food and beverage, real estate, tourism and hospitality, fintech
- **Worked examples** — Ramadan campaign, landing page, sign-up flow, B2G letter, store policies
- **Sources & tools** — precedence, claim labels, which authority to check; MCP servers and APIs to query instead of memory

## Files

| Path | Contents |
|---|---|
| `SKILL.md` | Global defaults and the routing table |
| `references/language/` | Dialects, communication defaults, copywriting, transcreation, Arabic slop, poetry, religious text |
| `references/sectors/` | Food and beverage, real estate, tourism and hospitality, fintech |
| `references/examples/` | Complete worked examples to adapt |
| `scripts/` | Reference validators and normalisers with self-tests |
| `CHANGELOG.md` | Change sets; read before editing |
| `references/business/` | Marketing, content production, sales and e-commerce, operations, business culture, cultural differences |
| `references/core/` | Calendar and time, sources, tools and MCP servers |
| `references/localization/` | Arabic UI, digital product launch, search and discovery, forms and fields, license plates, field shapes |
| `references/compliance/` | Tax and e-invoicing, data protection |
| `references/assets/saudi-riyal-symbol.svg` | A copy of SAMA's riyal-sign artwork |
| `research/` | Maintainers only: research record, recorded disagreements and notes. Reference files cite it as evidence; the routing table does not load it |

## Conventions

- Reference files use the same sections: Defaults, Decision guide, Core knowledge, Check before delivering, Sources (which opens with where to verify). Facts are as of 2026.
- Each rule has one owner file; other files point to it.
- Claims keep their label wherever they are repeated. `references/core/sources.md` defines the set: **verify**, **unverified**, **secondary-only**, **inferred**, **de facto**, **product default**, **not publicly documented**.
- Sample copy is illustrative; hard legal and format rules are stated as such.
- This skill is orientation, not legal, tax or immigration advice.

## Maintenance

Review this skill at least monthly. If a month has passed since the last update (the date in `SKILL.md`), update the whole skill fully: re-verify every file, refresh the "as of" notes, and bump the date.

## License

[Unlicense](LICENSE) (public domain), except `references/assets/saudi-riyal-symbol.svg`, which is SAMA's artwork under SAMA's terms.
