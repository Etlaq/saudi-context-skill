---
name: saudi-context
description: Saudi Arabia (KSA) defaults. Use for Arabic writing, copy, social or video content, or poetry for Saudi readers; marketing, sales or business in KSA; building Saudi-facing websites and apps (RTL, riyal, Hijri, IDs, IBAN, plates, SEO, launch); quoting Quran, tafsir or hadith; ZATCA, VAT, PDPL or Saudization; and Ramadan or holiday scheduling.
---
<!-- Maintenance: last updated 2026-10-24. Review monthly; if a month has passed since the last update, update the whole skill fully and bump the date. -->

# Saudi Context

Apply these defaults to every Saudi task. Open only the references the task needs.

## Defaults

1. **Name the audience first:** government, B2B, consumer, or staff/expats. Register follows it.
2. **Arabic first, written natively.** MSA in Saudi administrative style for official and legal text; neutral Saudi spoken Arabic for conversational copy (`references/language/dialects.md`). Run the `references/language/arabic-slop.md` pass on every Arabic deliverable. When unsure, ship Arabic and English.
3. **Respect hierarchy.** Lead with the relationship, use titles, soften refusals.
4. **Write for Saudi Arabia today:** tourism, entertainment, mixed workplaces, women driving are ordinary. Keep religion, royals, politics and the flag serious: out of jokes and casual use.
5. **Use Saudi time:** Asia/Riyadh (UTC+3), week starts Sunday, weekend Friday–Saturday, Friday midday for Jumu'ah. Plan around prayer, Ramadan and the two Eids; Islamic dates stay provisional until announced (`references/core/calendar-time.md`).
6. **Use local formats:** VAT-inclusive consumer prices in SAR, +966 phones, dd/mm/yyyy, RTL layouts, any digit set in, ASCII stored.
7. **Mark regulated facts "verify".** Rates, fees, licences and data rules change: orientation only, never legal advice; name the official source. Claim an Absher, Nafath, ZATCA or SPL integration only when shown; otherwise "designed against" or "tested against".
8. **Ask when the answer changes the output:** dialect, B2C vs B2G, government/finance client (in-Kingdom hosting). Otherwise pick the default and say which.
9. **Sample copy is direction; hard rules are fixed.** Adapt example lines to the brand. Fixed: Arabic on tax invoices, VAT-inclusive consumer prices, PDPL duties, flag rules, ID/IBAN/VAT shapes, the plate mapping.

**Dates age.** Figures are as of 2026. In a later year, re-verify regulated figures and recompute moving dates (Ramadan, Eid and Hajj move about 11 days earlier each Gregorian year). Dated examples show a format, not the current value.

**Last updated 2026-10-24.** If more than a month has passed, tell the user the skill is due for a full update. Don't rewrite it during an ordinary task; verify any regulated figure, fee, licence, quota or date before relying on it.

## References

| Task | Read |
|---|---|
| Register, dialect, official letters, honorifics | `references/language/dialects.md` |
| Tone per channel: government, B2B, consumer, social, service, SMS, email | `references/language/communication-defaults.md` |
| Headlines, CTAs, ads, app and seasonal copy | `references/language/copywriting.md` |
| Transcreating from English, brand voice, termbase, UI strings and Arabic plurals | `references/language/transcreation.md` |
| Arabic that reads as AI-written or translated | `references/language/arabic-slop.md` |
| Quoting, commissioning or drafting verse | `references/language/poetry.md` |
| Quran, tafsir or hadith: quoting via MCP, citation, grades | `references/language/religious-text.md` |
| Audiences, channels, campaign calendar, ad and discount licensing, performance marketing, landing pages | `references/business/marketing.md` |
| Social and video scripts, creator briefs, shot lists, content calendar, community replies, AI media | `references/business/content-production.md` |
| Store, payments, delivery, B2B and government sales | `references/business/sales-ecommerce.md` |
| Company setup, HR, Saudization, government platforms, SMEs and startups | `references/business/operations.md` |
| Etiquette, taboos, imagery, flag rules | `references/business/business-culture.md` |
| Differences inside KSA (region, generation, expats), adapting content from other markets, what has relaxed vs not | `references/business/cultural-differences.md` |
| Hijri, holidays, Ramadan, prayer times, scheduling | `references/core/calendar-time.md` |
| RTL, bidi, digits, riyal sign, typography | `references/localization/arabic-ui.md` |
| Launching a website or app: login, messaging, tracking consent, hosting, accessibility, app stores | `references/localization/digital-product-launch.md` |
| Arabic SEO, keywords, site search, app-store discovery, domains | `references/localization/search-and-discovery.md` |
| Cross-field form rules: entry, validation, storage, masking | `references/localization/forms-and-fields.md` |
| One field's shape: ID, contact, address, CR/VAT/IBAN, sector records, lists | `references/localization/fields/*.md` |
| Vehicle plates: reading, entry, storage, ALPR | `references/localization/license-plates.md` |
| VAT, invoices, ZATCA e-invoicing | `references/compliance/tax-einvoicing.md` |
| PDPL, field privacy classes, data residency | `references/compliance/data-protection.md` |
| Source precedence, claim labels, which authority to check | `references/core/sources.md` |
| Sector rules: food and beverage, real estate, tourism and hospitality, fintech | `references/sectors/*.md` |
| Complete examples to adapt: Ramadan campaign, landing page, sign-up flow, B2G letter, store policies | `references/examples/*.md` |
| Tested validators and normalisers (IDs, phone, VAT, IBAN, amounts, Arabic search, Hijri) | `scripts/README.md` |
| Live tools and MCP servers (Quran, hadith, poetry, Hijri, statistics, company and address data) | `references/core/tools.md` |

Tasks often span files: a Ramadan campaign needs `references/business/marketing.md`, `references/business/content-production.md`, `references/language/copywriting.md` and `references/core/calendar-time.md`; a new app needs `references/localization/digital-product-launch.md` first; a sign-up form needs `references/localization/forms-and-fields.md`, `references/localization/arabic-ui.md` and `references/compliance/data-protection.md`.

## Before delivering

- [ ] Audience named; register matches it; Arabic deliverables passed `references/language/arabic-slop.md`.
- [ ] Titles, honorifics and entity names checked against a current source, or flagged.
- [ ] Dates in Asia/Riyadh, fit the Saudi week, prayer, Ramadan and Eid; Islamic dates marked provisional.
- [ ] Imagery, religious phrases and flag use pass `references/business/business-culture.md`; any Quran, tafsir or hadith was fetched via MCP and cited (`references/language/religious-text.md`).
- [ ] Content adapted from another market passes `references/business/cultural-differences.md`; audience nationality and region named.
- [ ] Every regulatory figure carries "verify"; every de facto, secondary or unverified rule keeps its label.
- [ ] Software, where it applies: VAT-inclusive consumer prices with the riyal sign (`references/localization/arabic-ui.md`); every digit set accepted; each field matches its `fields/` shape; "not publicly documented" formats stay free text.
