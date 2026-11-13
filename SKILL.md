---
name: saudi-context
description: Saudi Arabia (KSA) context and defaults. Use for any Saudi-facing task, including Arabic writing, copy, dialect or voice-over; marketing, sales or doing business in KSA; building Saudi websites and apps (RTL, riyal, Hijri, IDs, IBAN, plates), cloud hosting, data residency and AI providers; ZATCA, VAT, PDPL, Saudization, law, courts and official documents; ministries and government services; stocks and investing; quoting Quran or hadith; food delivery safety; Ramadan and holidays.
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

Dated examples show a format; recheck regulated figures, holiday announcements and deadline counting before use. Review is due a month after the review date in the maintenance comment: verify the facts the task needs, and mention the due review only to someone maintaining the skill, not to end users. Run the full review and change the date only when maintenance is requested.

## References

Load only what the task needs; start with `references/core/country-primer.md` for a general or unclear request. Paths are relative to this skill's folder. Each reference file's citations (examples have none) sit in `references/citations/` under the same path: open them only to verify or cite a claim.

**Common tasks** (open the worked example first, then the files it names):

| Task | Files |
|---|---|
| Ramadan or seasonal campaign | `references/examples/ramadan-campaign.md`, `references/business/marketing.md`, `references/business/content-production.md`, `references/language/copywriting.md`, `references/language/dialects.md`, `references/core/calendar-time.md`, `references/business/business-culture.md`, `references/language/arabic-slop.md`, `references/localization/arabic-ui.md`; for a restaurant or café add `references/sectors/food-and-beverage.md` |
| Sign-up or KYC form (ID, phone, IBAN) | `references/examples/signup-flow.md`, `references/localization/forms-and-fields.md`, `references/localization/fields/identity.md`, `references/localization/fields/contact-and-address.md`, `references/localization/fields/business-and-money.md`, `references/localization/digital-product-launch.md`, `references/compliance/data-protection.md`, `references/language/communication-defaults.md`, `scripts/README.md` |
| Letter or proposal to a ministry (B2G) | `references/examples/b2g-letter.md`, `references/language/dialects.md`, `references/language/communication-defaults.md`, `references/business/sales-ecommerce.md`, `references/core/calendar-time.md`, `references/core/government-directory.md`, plus the ministry's sector file (e.g. `references/sectors/healthcare.md`) |
| "Is my delivered meal safe?" / food poisoning | `references/sectors/food-delivery-safety.md` (Quick answer first) |
| Event, festival, market, conference, workshop or activation (permits, heat, seating, toilets) | `references/business/events.md` (permits, weather and heat, medical cover, calendar clashes), `references/core/calendar-time.md`, `references/business/operations.md` (midday work ban for crews), `references/business/marketing.md` |
| Foreign founder setting up a company | `references/business/operations.md` (Company setup), `references/business/company-ownership.md`, `references/business/best-practices.md`, `references/compliance/tax-einvoicing.md`, `references/business/official-documents.md` (attested or Apostilled founder documents) |

**Country and daily life**
- `references/core/country-primer.md`: history, government, regions, climate, symbols, everyday facts
- `references/core/everyday-life.md`: utilities, telecom, housing, transport, healthcare, schools, meals, leisure, money
- `references/core/government-services.md`: Absher, Iqama, exit/re-entry, family visas, traffic, Sehhaty, Balady, Tawakkalna
- `references/core/government-directory.md`: ministry and authority names, domains, platforms, renames
- `references/core/islam-in-practice.md`: ruling vs custom vs law, fatwa authority, Islamic finance terms, holy sites
- `references/core/calendar-time.md`: Hijri, holidays, Ramadan, prayer times, scheduling

**Language and content**
- `references/language/dialects.md`: register, dialect, official letters, honorifics
- `references/language/glossary.md`: Saudi terms, slang, abbreviations, false friends
- `references/language/communication-defaults.md`: tone per channel (government, B2B, consumer, social, SMS, email)
- `references/language/copywriting.md`: headlines, CTAs, ads, app and seasonal copy
- `references/language/transcreation.md`: English to Arabic, brand voice, termbase, UI strings, plurals
- `references/language/arabic-slop.md`: Arabic that reads as AI-written or translated
- `references/language/poetry.md`: quoting, commissioning or drafting verse
- `references/language/religious-text.md`: Quran, tafsir, hadith via MCP, citation, grades
- `references/business/content-production.md`: social and video scripts, creator briefs, calendar, community replies, AI media
- `references/language/speech-technology.md`: Arabic speech-to-text and text-to-speech vendors, testing for Saudi dialect, voice cloning consent, transcripts and subtitles

**Business and markets**
- `references/business/product-research.md`: planning a Saudi app or product: brief, question map, Saudi-first benchmarking, rules by activity, traceable requirements
- `references/business/events.md`: event permits (GEA, SCEGA, Balady, Civil Defence, MOH), heat, dust, rain and cold-night planning, NCM warnings, medical cover, seating and mixed attendance, toilets, alcohol, event-planning tools
- `references/business/marketing.md`: audiences, channels, campaign calendar, ad licensing, performance marketing, landing pages
- `references/business/consumer-apps.md`: marketplaces, delivery, mobility, wallets, travel, jobs, loyalty
- `references/business/sales-ecommerce.md`: store, payments, delivery, regional assortment, B2B and government sales
- `references/business/operations.md`: company setup (foreign-founder steps), HR, Saudization, government platforms, SMEs, startups
- `references/business/best-practices.md`: market entry, government relations, contracting, collection, compliance calendar, common mistakes
- `references/business/vision-2030.md`: programmes, PIF, giga-projects, emerging sectors, mega events
- `references/business/business-culture.md`: etiquette, taboos, imagery, flag rules
- `references/business/cultural-differences.md`: region, generation, expats, adapting content from other markets
- `references/business/company-ownership.md`: cap tables, share classes, transfers, UBO, ESOPs, SAFEs, family companies
- `references/business/official-documents.md`: IDs, CR, POAs, deeds, notarisation, attestation, Apostille, verification
- `references/business/energy-utilities.md`: business electricity and water tariffs (2027 changes), connection charges, rooftop solar, district cooling

**Sectors**
- `references/sectors/food-and-beverage.md`: licences, food-handler records and menu disclosures for restaurants, cafés, cloud kitchens
- `references/sectors/food-delivery-safety.md`: HungerStation/هنقرستيشن and other delivered meals, heat, delays, reheating, courier rules, poisoning reports. Read before judging a meal's safety, not for menu, promo or push copy that only names a delivery app; use its Quick answer and decision guide. Outdoor temperature, smell and arrival warmth cannot establish safety. Keep Saudi delivery requirements separate from consumer guidance and unknown handling history.
- `references/sectors/real-estate.md`: REGA rules for listings, brokerage, leasing (Ejar), off-plan sales, non-Saudi ownership
- `references/sectors/tourism-hospitality.md`: licensing, visas and operations for stays, tours, Umrah and Hajj, seasons
- `references/sectors/fintech.md`: SAMA licensing, payments, BNPL, open banking, finance marketing
- `references/sectors/capital-markets.md`: Tadawul, IPOs, foreign ownership caps, investing abroad, investment content
- `references/sectors/healthcare.md`: regulators and licences for clinics, hospitals, telehealth, health apps
- `references/sectors/education.md`: licensing for private schools, e-learning, edtech, testing
- `references/sectors/logistics.md`: TGA delivery licences, drivers, couriers, fleets (food couriers' batching, bags and delivery-time rules: `references/sectors/food-delivery-safety.md`, Operator duties)
- `references/sectors/media.md`: media licences, podcasts, filming permits, films and games

**Law and compliance**
- `references/compliance/legal-system.md`: sources, in-force status, courts, Najiz, contracts, arbitration, AML, cyber, competition, copyright
- `references/compliance/tax-einvoicing.md`: VAT, invoices, ZATCA e-invoicing
- `references/compliance/data-protection.md`: PDPL, field privacy classes, data residency
- `references/core/sources.md`: source precedence, claim labels, which authority to check

**Software**
- `references/localization/digital-product-launch.md`: login, messaging, tracking consent, hosting, accessibility, app stores (read first for a new app)
- `references/localization/cloud-and-ai-providers.md`: choosing hosting and AI providers, in-Kingdom regions, cloud regulation, SDAIA AI guidance
- `references/localization/developer-resources.md`: provider docs and APIs (payments, shipping, e-commerce platforms, accounting), Arabic NLP and models, fonts, test data, QA
- `references/localization/arabic-ui.md`: RTL, bidi, digits, riyal sign, typography
- `references/localization/search-and-discovery.md`: Arabic SEO, site search, app-store discovery, domains
- `references/localization/forms-and-fields.md`: cross-field entry, validation, storage, masking
- `references/localization/fields/identity.md`, `contact-and-address.md`, `business-and-money.md`, `sector-records.md`, `lists.md` (all in `references/localization/fields/`): one field's shape (ID, contact, address, CR/VAT/IBAN, sector records, option lists)
- `references/localization/license-plates.md`: reading, entry, storage, ALPR
- `scripts/README.md`: tested validators and normalisers. Check one value from the shell, e.g. `python3 -I -B scripts/saudi_fields.py iban SA0380000000608010167519` (JSON out; `--help` lists fields, including `plate`)
- `references/core/tools.md`: live tools and MCP servers (Quran, hadith, poetry, Hijri, statistics, company and address data)

**Examples**: `references/examples/ramadan-campaign.md`, `signup-flow.md`, `b2g-letter.md`, `landing-page.md`, `store-policies.md` (returns, privacy, terms), `product-brief.md` (all in `references/examples/`).

## Before delivering

- Audience named, register matched, Arabic passed `references/language/arabic-slop.md`; titles and entity names checked or flagged.
- Dates: Asia/Riyadh, Saudi week, prayer, Ramadan and Eid respected; announcement-dependent dates marked provisional.
- Imagery, religious phrases and the flag pass `references/business/business-culture.md`. Quran, tafsir and hadith came from the MCP server and are cited. Content adapted from another market passes `references/business/cultural-differences.md`, with audience nationality and region named.
- Regulated figures carry **verify**; de facto, secondary and unverified rules keep their label. Law: legal information with citations (Arabic title, instrument with Hijri date, article), no lawyer persona (Law Practice Code Arts. 1, 18, 37, **verify**).
- Software: consumer prices VAT-inclusive with the riyal sign (B2B ex-VAT only when clearly labelled, total shown before payment); digit variants accepted; each field matches its `references/localization/fields/` file; "not publicly documented" formats stay free text.
- Official documents: status checked against the issuer's live record (Wathq, Najiz, MOFA, the CR QR code), each QR checked by its issuer's scheme, names and domains from `references/core/government-directory.md`.
- Investing or ownership: CMA licence of any named firm checked; foreign caps and pending CMA drafts dated and **verify**; no buy or sell calls without a licence.
