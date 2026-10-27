# Fields: sector records

Vehicle (plates: `../license-plates.md`), health, education and real-estate records. Most have no public format. Employment-record fields sit elsewhere: National ID and Iqama in `identity.md`, the Unified National Number in `business-and-money.md`, pay allowances in `../../business/operations.md`.

## Defaults

- Use an internal record ID as the primary key. Collect an MOI or sector identifier only when the workflow needs it, and keep its issuer and type. Visitor and other document paths are in `identity.md`.
- **Store sector ids as trimmed strings**, digits normalized, leading zeros kept, no checksum unless one is published. Where no format is public, say so.
- **Health data is sensitive data** under the PDPL (`../../compliance/data-protection.md`): collect it only for the health service itself and keep it out of browser storage, analytics and third-party scripts.
- Dates on Hijri documents (deeds, licences): store the Gregorian key plus the Hijri parts (see `../../core/calendar-time.md`).
- A frontend only collects a sick-leave code, deed number or licence; a human or a backend verifies it against the issuing platform.

## Decision guide

- Driving licence: ask for the holder's ID/Iqama, plus a free-text licence number only if the product needs it. Whether the licence number equals the ID is not documented.
- Job title: free text in the user's script by default. For an official bilingual record, use a GASTAT SSCO 6-digit code and derive both labels. No downloadable bilingual occupation list was found: get GASTAT's list and freeze it.
- Property or unit type: no official list was retrieved. Define your own and label it as yours.
- Grades: store the GPA with its scale (`{ gpa, scale: 4 | 5 }`).

## Core knowledge

| Field | Shape and rule | Status |
|---|---|---|
| VIN (رقم الهيكل) | 17 chars, `^[A-HJ-NPR-Z0-9]{17}$` (no I, O, Q). Keep the characters as typed, with no auto-replacing O→0 or I→1. | Position-9 check digit is mandatory in North America (49 CFR 565) and for new EU M, N, O vehicle types from 6 July 2022 (EU 2021/535); other markets and older or imported vehicles may lack it, and many GCC-market VINs do. **Warn and still accept** (product choice). |
| Istimara sequence number (الرقم التسلسلي) | digit string, accept 8–10 digits | Length 9 vs 10 **not officially documented** |
| Customs card number (imported vehicles) | trimmed string | Format **not found** |
| Motor insurance policy number | trimmed text, up to 50 | Insurer-specific; no standard format |
| NPHIES patient identifier | `{ system, type, value }`, type from the seven NPHIES patient ID codes in `lists.md` (ValueSet 1.0.0; ZATCA invoice schemes are not valid here) | ValueSet codes official; pin the IG version |
| Medical record number, insurance member id | trimmed text, up to 50 (NPHIES `subscriberId` max 50) | **No national format.** Whether the member id equals the National ID is **not stated**. |
| Insurance policy or group number | trimmed text, up to 30 (NPHIES `Coverage.class.value`) | Insurer-assigned |
| Seha sick-leave service code | `^GSL[A-Z0-9]+$` | MOH says it starts with `GSL`; length **not published**. No source for a "PSL" prefix. |
| SCFHS practitioner number, "unified health file" number | trimmed string with its issuer, when the workflow needs it | Format **not publicly documented**: collect it only where operationally needed; no invented validation |
| Noor student id | the student's ID/Iqama | No separate public format |
| University grades | letter code ↔ Arabic code by mapping (أ+ ↔ A+), 4- or 5-point scale | Unified Undergraduate Regulation (1444), Annex 1; table in `lists.md` |
| School grades, Qiyas / Tahsili scores | percent; 0–100 | MOE bands and ETEC scales **not retrieved**: keep them configurable, not hard-coded |
| Title deed number (رقم الصك) | `^\d{12}$` marks an electronic deed; otherwise accept free text | MOJ statement as reported; verification on Najiz |
| Ejar contract, REGA property number, FAL licence, real-estate ad licence | trimmed string | **Formats not published** |
| GOSI, Qiwa establishment numbers | digit or printed string | **Formats not found**: accept any length |
| Working hours | normally up to 8/day, 48/week; up to 6/day, 36/week for Muslims in Ramadan | Labor Law Art. 98 (HRSD) |

- Fitness and coaching licences: store the issuer with the licence number (e.g. وزارة الرياضة for fitness coaches, الهيئة السعودية للتخصصات الصحية for health practitioners, or other); the mapping of profession to issuer is **inferred**.
- Food data: SFDA publishes Saudi Food Composition Tables (about 130 dishes); bulk reuse had no published licence as of 2026, so check terms. Saudi dish names need dialect aliases and household portions.

## Check before delivering

- [ ] A VIN failing the position-9 check digit is warned and accepted; strictness is scoped by market, vehicle category and date.
- [ ] Ejar, GOSI, Qiwa, MRN, policy and SCFHS numbers are trimmed strings with no invented format, collected only where the workflow needs them, with their issuer.
- [ ] NPHIES patient identifier types use only the seven ValueSet codes with their systems.
- [ ] Health fields are sensitive and stay out of browser storage.
- [ ] Job titles stay as typed; MOE grade bands and salary thresholds come from configuration.
- [ ] Every GPA is stored with its scale.

## Sources

Re-check the issuing platform (Absher, Najm, NPHIES, Seha, Najiz, REGA, GOSI, Qiwa) before adding stricter validation.

- 49 CFR 565 and EU Implementing Regulation 2021/535, Annex II (VIN): https://eur-lex.europa.eu/eli/reg_impl/2021/535/2025-01-01/eng ; NPHIES ValueSet `patient-identifier-type` 1.0.0: https://portal.nphies.sa/ig/ValueSet-patient-identifier-type.html ; MOH statement on Seha codes (2021).
- Unified Undergraduate Study and Examinations Regulation (1444), Art. 37–39 and Annex 1 (KKU copy, cross-checked with KSU).
- Ministry of Human Resources and Social Development (HRSD), Labor Law Article 98: https://hrsd.gov.sa/en/knowledge-centre/articles/312
- GASTAT Saudi Standard Classification of Occupations (manual, January 2025).
- **Secondary-only**: Istimara sequence length; the 12-digit electronic deed rule (as reported). Full record: `research/sources-and-research.md`.
