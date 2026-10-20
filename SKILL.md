<!-- Maintenance: review monthly; if a month has passed since the last update, consider updating regulated figures, fees, licences, quotas and dates. -->
---
name: saudi-context
description: Saudi Arabia (KSA) defaults. Use for Arabic writing, copy or poetry for Saudi readers, business in KSA, Saudi-facing software (RTL, riyal, Hijri, IDs, IBAN, plates), ZATCA, VAT, PDPL or Saudization, and Ramadan or holiday scheduling.
---

# Saudi Context

Apply these defaults to every Saudi task. Open only the references the task needs.

## Defaults

1. **Name the audience first:** government, B2B, consumer, or staff/expats. Register follows it.
2. **Arabic first, written natively.** MSA in Saudi administrative style for official and legal text; neutral Saudi spoken Arabic for conversational copy (`dialects.md`). Run the `arabic-slop.md` pass on every Arabic deliverable. When unsure, ship Arabic and English.
3. **Respect hierarchy.** Lead with the relationship, use titles, soften refusals.
4. **Write for Saudi Arabia today:** tourism, entertainment, mixed workplaces, women driving are ordinary. Keep religion, royals, politics and the flag serious: out of jokes and casual use.
5. **Use Saudi time:** Asia/Riyadh (UTC+3), week starts Sunday, weekend Friday–Saturday, Friday midday for Jumu'ah. Plan around prayer, Ramadan and the two Eids; Islamic dates stay provisional until announced (`calendar-time.md`).
6. **Use local formats:** VAT-inclusive consumer prices in SAR, +966 phones, dd/mm/yyyy, RTL layouts, any digit set in, ASCII stored.
7. **Mark regulated facts "verify".** Rates, fees, licences and data rules change: orientation only, never legal advice; name the official source. Claim an Absher, Nafath, ZATCA or SPL integration only when shown; otherwise "designed against" or "tested against".
8. **Ask when the answer changes the output:** dialect, B2C vs B2G, government/finance client (in-Kingdom hosting). Otherwise pick the default and say which.
9. **Sample copy is direction; hard rules are fixed.** Adapt example lines to the brand. Fixed: Arabic on tax invoices, VAT-inclusive consumer prices, PDPL duties, flag rules, ID/IBAN/VAT shapes, the plate mapping.

**Dates age.** Figures are as of 2026. In a later year, re-verify regulated figures and recompute moving dates (Ramadan, Eid and Hajj move about 11 days earlier each Gregorian year). Dated examples show a format, not the current value.

**Maintenance.** Review this skill at least monthly. If a month has passed since the last update, consider updating regulated figures, fees, licences, quotas and dates, and refresh any "as of" notes before relying on them.

## References

| Task | Read |
|---|---|
| Register, dialect, official letters, honorifics | `references/dialects.md` |
| Tone per channel: government, B2B, consumer, social, service, SMS, email | `references/communication-defaults.md` |
| Headlines, CTAs, ads, app and seasonal copy | `references/copywriting.md` |
| Arabic that reads as AI-written or translated | `references/arabic-slop.md` |
| Quoting, commissioning or drafting verse | `references/poetry.md` |
| Audiences, channels, campaign calendar, ad and discount licensing | `references/marketing.md` |
| Store, payments, delivery, B2B and government sales | `references/sales-ecommerce.md` |
| Company setup, HR, Saudization, government platforms | `references/operations.md` |
| Etiquette, taboos, imagery, flag rules | `references/business-culture.md` |
| Hijri, holidays, Ramadan, prayer times, scheduling | `references/calendar-time.md` |
| RTL, bidi, digits, riyal sign, typography | `references/arabic-ui.md` |
| Cross-field form rules: entry, validation, storage, masking | `references/forms-and-fields.md` |
| One field's shape: ID, contact, address, CR/VAT/IBAN, sector records, lists | `references/fields/*.md` |
| Vehicle plates: reading, entry, storage, ALPR | `references/license-plates.md` |
| VAT, invoices, ZATCA e-invoicing | `references/tax-einvoicing.md` |
| PDPL, field privacy classes, data residency | `references/data-protection.md` |
| Source precedence, claim labels, which authority to check | `references/sources.md` |

Tasks often span files: a Ramadan campaign needs `marketing.md`, `copywriting.md` and `calendar-time.md`; a sign-up form needs `forms-and-fields.md`, `arabic-ui.md` and `data-protection.md`.

## Before delivering

- [ ] Audience named; register matches it; the `arabic-slop.md` pass ran.
- [ ] Titles, honorifics and entity names checked against a current source, or flagged.
- [ ] Dates in Asia/Riyadh, fit the Saudi week, prayer, Ramadan and Eid; Islamic dates marked provisional.
- [ ] Imagery, religious phrases and flag use pass `business-culture.md`.
- [ ] Every regulatory figure carries "verify"; every de facto, secondary or unverified rule keeps its label.
- [ ] Software: VAT-inclusive prices with the riyal sign (`arabic-ui.md`); every digit set accepted; each field matches its `fields/` shape; "not publicly documented" formats stay free text.
