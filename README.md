# Saudi Context

![Najdi mud-brick towers joined by circuit lines](.github/banner.png)

A reference skill for AI agents and developers working on Saudi Arabic, digital products, everyday operations, and local regulation. Every guide is kept under 150 lines and 12,000 characters, with sources separated into companion citation files so agents can read 1–2 guides without scanning the whole repo.

Start at [the skill index](skills/saudi-context/SKILL.md).

## Install

```sh
npx skills add Etlaq/saudi-context-skill
```

For a manual install, copy [skills/saudi-context](skills/saudi-context) into your agent's skills folder. Keep the repository checkout elsewhere.

## What's inside

The seven areas below include worked examples. Companion sources live in `skills/saudi-context/references/citations/`.

| Area | Covers | Start here |
|---|---|---|
| **Software, RTL & fields** | RTL layout, bidi, digits (`0–9` vs `٠–٩`), Saudi riyal sign (`U+20C1`), Arabic fonts, UI design/mirroring, framework setup, ID/phone/IBAN/VAT/plate validation | [Arabic UI](skills/saudi-context/references/localization/arabic-ui.md), [Arabic typography](skills/saudi-context/references/localization/arabic-typography.md), [forms and fields](skills/saudi-context/references/localization/forms-and-fields.md) |
| **Language & writing** | Register and dialects, Saudi glossary, copywriting, transcreation, anti-slop checks, writing styles & pastiche, Nabati poetry, Quran/hadith sourcing, STT/TTS | [dialects](skills/saudi-context/references/language/dialects.md), [Arabic style guide](skills/saudi-context/references/language/arabic-slop.md), [writing styles](skills/saudi-context/references/language/writing-styles.md) |
| **Always-on agents & daily life** | Automation boundaries (Nafath/OTP/payments/family privacy), emergencies, family law, Absher/Qiwa/Ejar/Sehhaty, Hijri & prayer scheduling | [agent operations](skills/saudi-context/references/core/agent-operations.md), [emergencies and safety](skills/saudi-context/references/core/emergencies-and-safety.md), [calendar time](skills/saudi-context/references/core/calendar-time.md) |
| **Law & compliance** | Legal system, ZATCA VAT & e-invoicing, PDPL data protection, consumer/passenger rights, scams & phishing, visitor customs/medicine rules | [legal system](skills/saudi-context/references/compliance/legal-system.md), [data protection](skills/saudi-context/references/compliance/data-protection.md), [consumer rights](skills/saudi-context/references/compliance/consumer-rights.md) |
| **Business & operations** | Market entry, HR/Saudization/domestic workers, B2B/B2G tenders, e-commerce, events & heat safety, company ownership, imagery & taboos | [operations](skills/saudi-context/references/business/operations.md), [employment & domestic workers](skills/saudi-context/references/business/employment-rights-and-domestic-workers.md), [sales ecommerce](skills/saudi-context/references/business/sales-ecommerce.md) |
| **Sectors** | Food & beverage, food-delivery safety & operator duties, real estate & Ejar renting, fintech, capital markets, healthcare & CHI insurance, education, logistics, media | [food delivery safety](skills/saudi-context/references/sectors/food-delivery-safety.md), [tenant and housing rights](skills/saudi-context/references/sectors/tenant-and-housing-rights.md), [fintech](skills/saudi-context/references/sectors/fintech.md) |
| **Worked examples** | Ramadan campaign, B2G ministry letter, sign-up flow, landing page, store policies, product brief | [Ramadan campaign](skills/saudi-context/references/examples/ramadan-campaign.md), [sign-up flow](skills/saudi-context/references/examples/signup-flow.md), [ministry letter](skills/saudi-context/references/examples/b2g-letter.md), [transactional messages](skills/saudi-context/references/examples/transactional-messaging-and-states.md) |

## How it works for agents

- **Low-token routing:** `SKILL.md` gives core defaults and a task table so agents open 1–2 guides instead of grepping `references/`.
- **Honest evidence labels:** regulated and time-sensitive claims carry explicit labels (`**verify**`, `**secondary-only**`, `**inferred**`, `**de facto**`, `**general knowledge**`) defined in [sources](skills/saudi-context/references/core/sources.md).
- **Pure Markdown specs:** validation rules (National ID/Iqama, `+966` mobile, VAT, UNN, IBAN mod-97, halala amounts, license plates, Arabic search normalization, Hijri conversion) live as plain prose and test vectors in their owner guides, with no scripts shipped. Format checks confirm shape only; only the issuer confirms identity or account ownership.

## Repository layout

- [`skills/saudi-context/`](skills/saudi-context): the installable skill (`SKILL.md`, `references/`, `references/citations/`, `evidence/`, `NOTICE.md`).
- [`docs/agent-scenarios.md`](docs/agent-scenarios.md): manual behavioral test scenarios.
- [`research/`](research): maintainer notes, claim registers, coverage gaps, and dated audit reports (not needed at runtime).
- [`AGENTS.md`](AGENTS.md): editing rules, size caps, and manual review checklist.
- [`CHANGELOG.md`](CHANGELOG.md): dated change log.

## Disclaimer & License

Legal, tax, immigration, and medical guides summarise published rules for orientation; consult a licensed professional for decisions on specific facts.

Released under the [Unlicense](LICENSE). The bundled Saudi riyal symbol (`references/assets/saudi-riyal-symbol.svg`) is SAMA artwork and remains subject to SAMA's terms ([Asset notice](skills/saudi-context/NOTICE.md)).
