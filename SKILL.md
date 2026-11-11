---
name: saudi-context
description: Saudi Arabia (KSA) defaults. Use for Arabic writing, copy, social or video content, voice-over or Arabic speech AI, or poetry for Saudi readers; marketing, sales or business in KSA; researching or planning a Saudi app or product; building and launching Saudi-facing websites and apps (RTL, riyal, Hijri, IDs, IBAN, plates, SEO); quoting Quran, tafsir or hadith; ZATCA, VAT, PDPL or Saudization; stocks, Tadawul, investing abroad or company ownership; Saudi law, contracts, courts and Najiz; ministries, government services (Absher, Iqama, traffic, Sehhaty) and government domains; official documents (POAs, deeds, attestation, Apostille); Vision 2030 and giga-projects; everyday life and Saudi terminology; food delivery safety or suspected food poisoning in KSA; business electricity and water tariffs; Ramadan or holiday scheduling.
---
<!-- Maintenance: last reviewed 2026-10-25. Review procedure: README.md, "Maintenance". -->

# Saudi context

Defaults for Saudi-facing work. Follow the user's audience, language and format. Open only the references the task needs.

## Defaults

1. Name the audience first: government, B2B, consumer, or staff/expats. Register follows it.
2. Write Arabic natively, not translated. Official and legal text: MSA in Saudi administrative style. Conversational copy: neutral Saudi spoken Arabic (`references/language/dialects.md`). Run `references/language/arabic-slop.md` on every Arabic deliverable. Bilingual audience: Arabic and English. Language unspecified: state your choice.
3. Match the relationship: proper titles in formal letters, courteous but clear refusals.
4. Write for Saudi Arabia today: tourism, entertainment, mixed workplaces and women driving are ordinary. Keep religion, royals, politics and the flag serious and out of jokes.
5. Time is Asia/Riyadh (UTC+3), week starts Sunday, weekend Friday–Saturday, Jumu'ah at Friday midday. Plan around prayer, Ramadan and the Eids. Future Ramadan, Eid and Hajj dates stay provisional until announced (`references/core/calendar-time.md`).
6. Formats: VAT-inclusive consumer prices in SAR, +966 phones, RTL for Arabic layouts. Accept ASCII, Arabic-Indic and Persian digits, normalize for storage. State the calendar (Gregorian or Hijri) on every date.
7. Mark regulated facts **verify**: rates, fees, licences and data rules change, so give orientation, not legal advice, and name the official source. **Claim an Absher, Nafath, ZATCA or SPL integration only when shown**; otherwise write "designed against" or "tested against". On legal questions give legal information with citations and refer fact-specific advice to a licensed lawyer (`references/compliance/legal-system.md`).
8. Ask only when the answer changes the output (dialect, B2C vs B2G, hosting for a regulated client). Otherwise pick a default and say which.
9. Adapt sample copy to the brand and audience. Apply legal and format rules within the scope and evidence labels stated in their reference file. A pattern check does not verify an identity, account or integration.

Dated examples show a format; recheck regulated figures, holiday announcements and deadline counting before use. Review is due a month after the date above: flag it, but verify only the facts the task needs. Run the full review and change the date only when maintenance is requested.

## References

Load only what the task needs; start with `core/country-primer.md` for a general or unclear request. Paths are under `references/`. Each file ends with a `## Sources` section (about 14% of the text): read it only to verify or cite a claim.

**Country and daily life**
- `core/country-primer.md`: history, government, regions, climate, symbols, everyday facts
- `core/everyday-life.md`: utilities, telecom, housing, transport, healthcare, schools, meals, leisure, money
- `core/government-services.md`: Absher, Iqama, exit/re-entry, family visas, traffic, Sehhaty, Balady, Tawakkalna
- `core/government-directory.md`: ministry and authority names, domains, platforms, renames
- `core/islam-in-practice.md`: ruling vs custom vs law, fatwa authority, Islamic finance terms, holy sites
- `core/calendar-time.md`: Hijri, holidays, Ramadan, prayer times, scheduling

**Language and content**
- `language/dialects.md`: register, dialect, official letters, honorifics
- `language/glossary.md`: Saudi terms, slang, abbreviations, false friends
- `language/communication-defaults.md`: tone per channel (government, B2B, consumer, social, SMS, email)
- `language/copywriting.md`: headlines, CTAs, ads, app and seasonal copy
- `language/transcreation.md`: English to Arabic, brand voice, termbase, UI strings, plurals
- `language/arabic-slop.md`: Arabic that reads as AI-written or translated
- `language/poetry.md`: quoting, commissioning or drafting verse
- `language/religious-text.md`: Quran, tafsir, hadith via MCP, citation, grades
- `business/content-production.md`: social and video scripts, creator briefs, calendar, community replies, AI media
- `language/speech-technology.md`: Arabic speech-to-text and text-to-speech vendors, testing for Saudi dialect, voice cloning consent, transcripts and subtitles

**Business and markets**
- `business/product-research.md`: planning a Saudi app or product: brief, question map, Saudi-first benchmarking, rules by activity, traceable requirements
- `business/marketing.md`: audiences, channels, campaign calendar, ad licensing, performance marketing, landing pages
- `business/consumer-apps.md`: marketplaces, delivery, mobility, wallets, travel, jobs, loyalty
- `business/sales-ecommerce.md`: store, payments, delivery, regional assortment, B2B and government sales
- `business/operations.md`: company setup, HR, Saudization, government platforms, SMEs, startups
- `business/best-practices.md`: market entry, government relations, contracting, collection, compliance calendar, common mistakes
- `business/vision-2030.md`: programmes, PIF, giga-projects, emerging sectors, mega events
- `business/business-culture.md`: etiquette, taboos, imagery, flag rules
- `business/cultural-differences.md`: region, generation, expats, adapting content from other markets
- `business/company-ownership.md`: cap tables, share classes, transfers, UBO, ESOPs, SAFEs, family companies
- `business/official-documents.md`: IDs, CR, POAs, deeds, notarisation, attestation, Apostille, verification
- `business/energy-utilities.md`: business electricity and water tariffs (2027 changes), connection charges, rooftop solar, district cooling
- `sectors/*.md`: food and beverage, real estate, tourism, fintech, healthcare, education, logistics, media
- `sectors/food-delivery-safety.md`: HungerStation/هنقرستيشن and other delivered meals, summer heat, delays, reheating, courier requirements and poisoning reports. Read before judging a meal's safety. Use its time-temperature decision guide; outdoor temperature, smell and arrival warmth cannot establish safety. Separate Saudi delivery requirements from consumer guidance and unknown handling history.
- `sectors/capital-markets.md`: Tadawul, IPOs, foreign ownership caps, investing abroad, investment content

**Law and compliance**
- `compliance/legal-system.md`: sources, in-force status, courts, Najiz, contracts, arbitration, AML, cyber, competition, copyright
- `compliance/tax-einvoicing.md`: VAT, invoices, ZATCA e-invoicing
- `compliance/data-protection.md`: PDPL, field privacy classes, data residency
- `core/sources.md`: source precedence, claim labels, which authority to check

**Software**
- `localization/digital-product-launch.md`: login, messaging, tracking consent, hosting, accessibility, app stores (read first for a new app)
- `localization/developer-resources.md`: provider docs, Arabic NLP and models, fonts, test data, QA
- `localization/arabic-ui.md`: RTL, bidi, digits, riyal sign, typography
- `localization/search-and-discovery.md`: Arabic SEO, site search, app-store discovery, domains
- `localization/forms-and-fields.md`: cross-field entry, validation, storage, masking
- `localization/fields/*.md`: one field's shape (ID, contact, address, CR/VAT/IBAN, sector records, lists)
- `localization/license-plates.md`: reading, entry, storage, ALPR
- `scripts/README.md` (repo root): tested validators and normalisers
- `core/tools.md`: live tools and MCP servers (Quran, hadith, poetry, Hijri, statistics, company and address data)

**Examples** (`examples/*.md`): Ramadan campaign, landing page, sign-up flow, B2G letter, store policies, product brief.

Tasks span files: a Ramadan campaign needs marketing, content-production, copywriting and calendar-time; a sign-up form needs forms-and-fields, arabic-ui and data-protection.

## Before delivering

- Audience named, register matched, Arabic passed `language/arabic-slop.md`; titles and entity names checked or flagged.
- Dates: Asia/Riyadh, Saudi week, prayer, Ramadan and Eid respected; announcement-dependent dates marked provisional.
- Imagery, religious phrases and the flag pass `business/business-culture.md`. Quran, tafsir and hadith came from the MCP server and are cited. Content adapted from another market passes `business/cultural-differences.md`, with audience nationality and region named.
- Regulated figures carry **verify**; de facto, secondary and unverified rules keep their label. Law: legal information with citations (Arabic title, instrument with Hijri date, article), no lawyer persona (Law Practice Code Arts. 1, 18, 37, **verify**).
- Software: consumer prices VAT-inclusive with the riyal sign (B2B ex-VAT only when clearly labelled, total shown before payment); digit variants accepted; each field matches `fields/*.md`; "not publicly documented" formats stay free text.
- Official documents: status checked against the issuer's live record (Wathq, Najiz, MOFA, the CR QR code), each QR checked by its issuer's scheme, names and domains from `core/government-directory.md`.
- Investing or ownership: CMA licence of any named firm checked; foreign caps and pending CMA drafts dated and **verify**; no buy or sell calls without a licence.
