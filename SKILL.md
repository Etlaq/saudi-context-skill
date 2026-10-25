---
name: saudi-context
description: Saudi Arabia (KSA) defaults. Use for Arabic writing, copy, social or video content, or poetry for Saudi readers; marketing, sales or business in KSA; building Saudi-facing websites and apps (RTL, riyal, Hijri, IDs, IBAN, plates, SEO, launch); quoting Quran, tafsir or hadith; ZATCA, VAT, PDPL or Saudization; stocks, Tadawul, investing abroad or company ownership and shares; Saudi law, contracts, courts and Najiz; ministries, government services (Absher, Iqama, traffic, Sehhaty) and government domains; official documents (POAs, deeds, attestation, Apostille); Vision 2030 and giga-projects; everyday life and Saudi terminology; and Ramadan or holiday scheduling.
---
<!-- Maintenance: last reviewed 2026-10-25. Review procedure: README.md, "Maintenance". -->

# Saudi context

Use these defaults for Saudi-facing work. Follow the user's audience, language and format choices. Open only the references the task needs.

## Defaults

1. Name the audience first: government, B2B, consumer, or staff/expats. Register follows it.
2. Write Arabic first, natively. Use MSA in Saudi administrative style for official and legal text and neutral Saudi spoken Arabic for conversational copy (`references/language/dialects.md`). Run the `references/language/arabic-slop.md` pass on every Arabic deliverable. For bilingual audiences, provide Arabic and English. If the language is unspecified, state the language you chose.
3. Match the relationship. Use appropriate titles in formal correspondence. Keep refusals courteous and clear.
4. Write for Saudi Arabia today. Tourism, entertainment, mixed workplaces and women driving are ordinary. Keep religion, royals, politics and the flag serious and out of jokes and casual use.
5. Use Saudi time: Asia/Riyadh (UTC+3), week starts Sunday, weekend Friday–Saturday, Friday midday for Jumu'ah. Plan around prayer, Ramadan and the two Eids; Future Ramadan, Eid and Hajj observance dates stay provisional until announced (`references/core/calendar-time.md`).
6. Use local formats: VAT-inclusive consumer prices in SAR, +966 phones, and RTL for Arabic layouts. Accept ASCII, Arabic-Indic and Persian digits in numeric fields, then normalize them for storage. State the calendar for dates (`references/core/calendar-time.md`).
7. Mark regulated facts **verify**. Rates, fees, licences and data rules change, so treat them as orientation, never legal advice, and name the official source. **Claim an Absher, Nafath, ZATCA or SPL integration only when shown**; otherwise write "designed against" or "tested against". For legal questions, give legal information with citations and refer advice on specific facts to a licensed lawyer (`references/compliance/legal-system.md`).
8. Ask when the answer changes the output: dialect, B2C vs B2G, a regulated client whose hosting requirements need checking. Otherwise pick the default and say which.
9. Adapt sample copy to the brand and audience. Apply legal and format rules within the scope and evidence labels stated in their reference file. A pattern check does not verify an identity, account or integration.

Dated examples illustrate a format. Check current regulated figures and holiday announcements before use. Check deadlines against the applicable calendar and counting rules.

Last reviewed 2026-10-25. After a month, flag that a maintenance review is due. During ordinary tasks, verify the facts needed for that task. Update the full skill only when maintenance is requested, and change the review date only after recording what was checked.

## References

Load only the rows the task needs. Start with **Country and daily life** when the request is general or you are unsure what Saudi practice is.

**Country and daily life**

| Task | Read |
|---|---|
| History, government structure, regions and cities, climate, national symbols, everyday facts | `references/core/country-primer.md` |
| Utilities, telecom, housing, transport, healthcare, schools, meals, leisure, football, everyday money | `references/core/everyday-life.md` |
| Government services for individuals: Absher, Iqama, exit/re-entry, family visas, traffic and Saher, Sehhaty, social support, Balady, Tawakkalna | `references/core/government-services.md` |
| Ministry or authority names, domains, platforms, renames | `references/core/government-directory.md` |
| Islam in daily life and products: ruling vs custom vs law, fatwa authority, Islamic finance terms, holy sites | `references/core/islam-in-practice.md` |
| Hijri, holidays, Ramadan, prayer times, scheduling | `references/core/calendar-time.md` |

**Language and content**

| Task | Read |
|---|---|
| Register, dialect, official letters, honorifics | `references/language/dialects.md` |
| Saudi terms, slang, abbreviations, false friends | `references/language/glossary.md` |
| Tone per channel: government, B2B, consumer, social, service, SMS, email | `references/language/communication-defaults.md` |
| Headlines, CTAs, ads, app and seasonal copy | `references/language/copywriting.md` |
| Transcreating from English, brand voice, termbase, UI strings and Arabic plurals | `references/language/transcreation.md` |
| Arabic that reads as AI-written or translated | `references/language/arabic-slop.md` |
| Quoting, commissioning or drafting verse | `references/language/poetry.md` |
| Quran, tafsir or hadith: quoting via MCP, citation, grades | `references/language/religious-text.md` |
| Social and video scripts, creator briefs, shot lists, content calendar, community replies, AI media | `references/business/content-production.md` |

**Business and markets**

| Task | Read |
|---|---|
| Audiences, channels, campaign calendar, ad and discount licensing, performance marketing, landing pages | `references/business/marketing.md` |
| Consumer apps by category: marketplaces, delivery, mobility, wallets and banks, travel, jobs, loyalty | `references/business/consumer-apps.md` |
| Store, payments, delivery, regional assortment, B2B and government sales | `references/business/sales-ecommerce.md` |
| Company setup, HR, Saudization, government platforms, SMEs and startups | `references/business/operations.md` |
| Business best practices: market entry, government relations, contracting and collection, compliance calendar, common mistakes | `references/business/best-practices.md` |
| Vision 2030 programmes, PIF and giga-projects, emerging sectors, mega events | `references/business/vision-2030.md` |
| Etiquette, taboos, imagery, flag rules | `references/business/business-culture.md` |
| Differences inside KSA (region, generation, expats), adapting content from other markets, what has relaxed vs not | `references/business/cultural-differences.md` |
| Cap tables, share classes, share transfers, UBO registers, ESOPs, SAFEs, family-company equity | `references/business/company-ownership.md` |
| Official documents: IDs, CR, POAs, deeds, notarisation, attestation, Apostille, translation, verification | `references/business/official-documents.md` |
| Sector rules: food and beverage, real estate, tourism and hospitality, fintech, healthcare, education, transport and logistics, media | `references/sectors/*.md` |
| Saudi stocks, Tadawul, IPOs, foreign ownership caps, investing abroad, investment content | `references/sectors/capital-markets.md` |

**Law and compliance**

| Task | Read |
|---|---|
| Saudi law: sources, in-force status, courts, Najiz, contracts (CTL), arbitration, bribery, AML, product safety, cyber, competition, copyright | `references/compliance/legal-system.md` |
| VAT, invoices, ZATCA e-invoicing | `references/compliance/tax-einvoicing.md` |
| PDPL, field privacy classes, data residency | `references/compliance/data-protection.md` |
| Source precedence, claim labels, which authority to check | `references/core/sources.md` |

**Software**

| Task | Read |
|---|---|
| Launching a website or app: login, messaging, tracking consent, hosting, accessibility, app stores | `references/localization/digital-product-launch.md` |
| Developer resources: payment and SMS provider docs, Arabic NLP, fonts, test data, localisation QA | `references/localization/developer-resources.md` |
| RTL, bidi, digits, riyal sign, typography | `references/localization/arabic-ui.md` |
| Arabic SEO, keywords, site search, app-store discovery, domains | `references/localization/search-and-discovery.md` |
| Cross-field form rules: entry, validation, storage, masking | `references/localization/forms-and-fields.md` |
| One field's shape: ID, contact, address, CR/VAT/IBAN, sector records, lists | `references/localization/fields/*.md` |
| Vehicle plates: reading, entry, storage, ALPR | `references/localization/license-plates.md` |
| Tested validators and normalisers (IDs, phone, VAT, IBAN, amounts, Arabic search, Hijri) | `scripts/README.md` |
| Live tools and MCP servers (Quran, hadith, poetry, Hijri, statistics, company and address data) | `references/core/tools.md` |

**Examples:** complete deliverables to adapt (Ramadan campaign, landing page, sign-up flow, B2G letter, store policies): `references/examples/*.md`.

Tasks often span files: a Ramadan campaign needs `references/business/marketing.md`, `references/business/content-production.md`, `references/language/copywriting.md` and `references/core/calendar-time.md`; a new app needs `references/localization/digital-product-launch.md` first; a sign-up form needs `references/localization/forms-and-fields.md`, `references/localization/arabic-ui.md` and `references/compliance/data-protection.md`.

## Before delivering

- [ ] Audience named and register matched; Arabic deliverables passed `references/language/arabic-slop.md`.
- [ ] Titles, honorifics and entity names checked against a current source, or flagged.
- [ ] If the work has dates: Asia/Riyadh, the Saudi week, prayer, Ramadan and Eid respected; future announcement-dependent observance dates marked provisional.
- [ ] If it has imagery, religious phrases or the flag: they pass `references/business/business-culture.md`. Any Quran, tafsir or hadith was fetched through its MCP server and cited (`references/language/religious-text.md`).
- [ ] If content was adapted from another market: it passes `references/business/cultural-differences.md`, with audience nationality and region named.
- [ ] If it states regulated figures: each carries **verify**, and every de facto, secondary or unverified rule keeps its label.
- [ ] If it is software: VAT-inclusive consumer prices with the riyal sign (`references/localization/arabic-ui.md`); ASCII, Arabic-Indic and Persian digits accepted; each field matches its `references/localization/fields/*.md` shape; "not publicly documented" formats stay free text.
- [ ] If it touches law: legal information with citations (Arabic title, instrument with Hijri date, article), no lawyer persona, and specific-fact questions referred to a licensed lawyer (Law Practice Code Arts. 1, 18, 37, **verify**).
- [ ] If it relies on an official document: status checked against the issuer's live record (Wathq, Najiz, MOFA, the CR QR code), each QR checked by its issuer's scheme; entity names and domains from `references/core/government-directory.md`.
- [ ] If it involves investing or ownership: CMA licence status of any named firm checked; foreign caps and pending CMA drafts carry **verify** with their date; no buy or sell calls without a licence.
