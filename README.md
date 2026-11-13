# Saudi context

An Agent Skill with defaults for work in or for Saudi Arabia: Arabic register and dialect, tone, copy and marketing, sales, operations, culture, calendar and time, software localization (RTL, the riyal sign, form fields, vehicle plates), business automation (company setup, HR, Saudization, government platforms) and compliance (ZATCA, VAT, e-invoicing, PDPL). Each file gives defaults, decisions and pass/fail checks.

## Install

The repository is private as of 24 October 2026. You need repository access and authenticated Git credentials. Unauthenticated requests may return 404.

```sh
npx skills add Etlaq/saudi-context-skill
```

Or clone so `SKILL.md` sits at `~/.claude/skills/saudi-context/SKILL.md`:

```sh
git clone https://github.com/Etlaq/saudi-context-skill ~/.claude/skills/saudi-context
```

The skill is guidance plus small reference scripts (`scripts/`, Python and JavaScript, with self-tests).

## What it covers

- Language and tone: register, dialect, communication defaults, copywriting, transcreation (English-to-Saudi-Arabic workflow, brand-voice template, termbase, Arabic plurals).
- Arabic quality: a `references/language/arabic-slop.md` pass on every Arabic deliverable; Saudi verse forms, quoting and scansion (`references/language/poetry.md`).
- Religious text: Quran, tafsir and hadith retrieved from named editions, cited and graded, with connector and primary-publisher options.
- Business: marketing, content production (social and video scripts, creator briefs, shot lists, content calendar, community replies, AI-generated media), sales, business culture, a best-practices playbook (market entry, government relations, contracting and collection, compliance calendar, common mistakes).
- Utilities: electricity and water tariffs for business premises, connection charges, rooftop solar, district cooling.
- Culture and behaviour: differences inside KSA (region, generation, expats), adapting content from other markets, what has relaxed vs not, consumer and digital behaviour.
- Business automation: company setup, HR, Saudization, government platforms; company ownership (share classes, transfers, UBO, ESOPs).
- Time and calendar: Asia/Riyadh, Saudi week, Hijri (Umm al-Qura), holidays, Ramadan, Eid, prayer times, date storage.
- Localization: RTL, bidi, digits, the riyal sign, typography, UI copy mechanics; forms and fields (entry, storage, validation, masking, per-field shapes and option lists); vehicle plates (the 17-letter mapping, reading order, plate form and storage).
- Developer resources: provider documentation, Arabic tooling, fonts, synthetic fixtures and localisation QA; Arabic speech technology (ASR and TTS vendors, evaluation recipe, voice-cloning consent); dated Arabic-model landscape with evidence and hosting limits.
- Cloud and AI providers: CST cloud classes, in-Kingdom regions and their status, AI services with local processing, SDAIA AI rules; developer APIs for shipping, Salla and Zid, and accounting SaaS.
- Digital products: website and app launch (login, messaging, tracking consent, hosting, accessibility, app stores), Arabic SEO and site search, domains.
- Compliance: VAT, ZATCA e-invoicing; PDPL, field privacy classes, data residency.
- Legal system and documents: sources of law, in-force checks, courts and Najiz, contract drafting, arbitration, the compliance map; government directory; official documents, attestation and Apostille.
- Country and daily life: history and government structure, regions and cities, climate, everyday life (utilities, telecom, housing, transport, healthcare, schools, leisure, football), government services for individuals, Islam in daily life and products, Saudi terminology and slang.
- Markets: consumer apps by category, Vision 2030 programmes and giga-projects, regional assortment.
- Sectors: food and beverage, real estate, tourism and hospitality, fintech, capital markets (Saudi Exchange, foreign access, investing abroad, investment content), healthcare, education, transport and logistics, media.
- Food delivery safety: Saudi transport requirements, extreme heat, delayed meals, cold food, leftovers, poisoning reports and Arabic consumer questions. Evidence and legal-status register: `research/notes/food-delivery-safety/claims.md`.
- Worked examples: Ramadan campaign, landing page, sign-up flow, B2G letter, store policies, product brief.
- Sources and tools: precedence, claim labels, which authority to check; MCP servers and APIs to query instead of memory.

## Files

| Path | Contents |
|---|---|
| `SKILL.md` | Global defaults and the routing table |
| `references/language/` | Dialects, glossary, communication defaults, copywriting, transcreation, Arabic slop, poetry, religious text, speech technology |
| `references/business/` | Marketing, content production, sales and e-commerce, operations, company ownership, official documents, best practices, business culture, cultural differences, consumer apps, Vision 2030, energy and utilities, product research |
| `references/core/` | Country primer, everyday life, government services, government directory, Islam in practice, calendar and time, sources, tools and MCP servers |
| `references/localization/` | Arabic UI, digital product launch, search and discovery, forms and fields, license plates, field shapes, developer resources |
| `references/compliance/` | Tax and e-invoicing, data protection, legal system |
| `references/sectors/` | Food delivery safety, food and beverage, real estate, tourism and hospitality, fintech, capital markets, healthcare, education, transport and logistics, media |
| `references/examples/` | Complete worked examples to adapt |
| `references/assets/saudi-riyal-symbol.svg` | A copy of SAMA's riyal-sign artwork |
| `scripts/` | Reference validators and normalisers with self-tests |
| `tests/agent-scenarios.md` | Manual validation scenarios: prompts, expected routing, pass and fail criteria |
| `research/coverage-gaps.md` | Maintainers: unconfirmed claims, verification backlog and uncovered topics |
| `CHANGELOG.md` | Change sets; read before editing |
| `research/` | Maintainers only: research record, recorded disagreements and notes. `research/README.md` is the map of the folder. Reference files cite it as evidence; the routing table does not load it |

## Conventions

- Core reference files use the same sections: Defaults, Decision guide, Core knowledge, Check before delivering, Sources (a pointer to the file's citations in `references/citations/<same path>`); examples and a few short references use a lighter structure. Facts are as of 2026.
- Each rule has one owner file; other files point to it.
- Claims keep their label wherever they are repeated. `references/core/sources.md` defines the full set: verify, unverified, secondary-only, inferred, de facto, product default, not publicly documented, general knowledge, and the copy tags [verify] and [verify meter].
- Sample copy is illustrative; hard legal and format rules are stated as such.
- This skill is orientation, not legal, tax or immigration advice.

## Maintenance

Review the skill monthly. During ordinary tasks, flag a due review and verify the facts needed for the task. For a requested maintenance review, check every active reference, record source-access limits and outstanding gaps, then update the review date in `SKILL.md`. Historical reports retain their original dates and conclusions; use the active references for current guidance.

## License

[Unlicense](LICENSE) (public domain), except `references/assets/saudi-riyal-symbol.svg`, which is SAMA's artwork under SAMA's terms.
