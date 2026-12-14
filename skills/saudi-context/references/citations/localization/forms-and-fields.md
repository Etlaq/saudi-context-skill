# Sources: Forms and fields

Direct-link access notes are from 27 Nov 2026. An indexed copy or alternate official source may still be readable.

Citations for `references/localization/forms-and-fields.md`. Open only to verify or cite a claim.

Confirm any newly published format with the issuer; until then the "**not publicly documented**" list stands.

- SAMA Account Opening Rules (ID structure; check-digit formula not public): https://rulebook.sama.gov.sa/en/appendix-c-0
- ICAO Doc 9303 (MRZ; Part 4 4.2.3.1 names, including a primary identifier only); ISO 13616 (IBAN); 49 CFR 565 and EU Regulation 2021/535 (VIN).
- ZATCA XML Implementation Standard (BR-KSA-40 VAT number shape).
- **De facto** Luhn: alhazmy13/Saudi-ID-Validator, commit 069fb64 (MIT).
- Full record: [sources-and-research](https://github.com/Etlaq/saudi-context-skill/blob/main/research/sources-and-research.md) (reader returned no page).
- Passport number fields and visitor identifiers: [ICAO Doc 9303, Part 4](https://www.icao.int/sites/default/files/publications/DocSeries/9303_p4_cons_en.pdf) and [SAMA Appendix C](https://rulebook.sama.gov.sa/en/appendix-c-0).

ASCII digit classes spell out the [shared input contract](../../localization/forms-validation-and-ux.md). This is an implementation choice (**inferred**).

For email input compatibility see the [field owner’s sources](fields/contact-and-address.md) on HTML, Zod and SMTPUTF8 (14 Dec 2026).
