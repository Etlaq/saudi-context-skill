# Fields: sector records

Vehicle (plates: `references/localization/license-plates.md`), health, education and real-estate
records. Most have no public format. Employment-record fields sit elsewhere: National ID and Iqama
in
`references/localization/fields/identity.md`, the Unified National Number and salary thresholds in
`references/localization/fields/business-and-money.md`, pay allowances in
`references/business/hr-and-workforce.md`.

## Defaults

- Use an internal record ID as the primary key. Collect an MOI or sector identifier only when the
  workflow needs it, and keep its issuer and type. Visitor and other document paths are in
  `references/localization/fields/identity.md`.
- **Store sector ids as trimmed strings**, digits normalized, leading zeros kept, no checksum unless
  one is published. Where no format is public, say so.
- **Health data is sensitive data** under the PDPL (`references/compliance/data-protection.md`):
  collect it only for the health service itself and keep it out of browser storage, analytics and
  third-party scripts.
- Dates on Hijri documents (deeds, licences): store the Gregorian key plus the Hijri parts (see
  `references/core/calendar-time.md`).
- A frontend only collects a sick-leave code, deed number or licence; a human or a backend verifies
  it against the issuing platform.

## Decision guide

- Driving licence: ask for the holder's ID/Iqama, plus a free-text licence number only if the
  product
  needs it. Whether the licence number equals the ID is not documented.
- Job title: free text in the user's script by default. For an official bilingual record, use a
  GASTAT SSCO 6-digit code. Pin the classification edition and match each language label to that code.
- Property or unit type: no official list was retrieved. Define your own and label it as yours.
- Grades: store the GPA with its scale (`{ gpa, scale: 4 | 5 }`).

## Core knowledge

| Field | Shape and rule | Status |
|---|---|---|
| VIN (رقم الهيكل) | 17 chars, `^[A-HJ-NPR-Z0-9]{17}$` (no I, O, Q). Keep the characters as typed, with no auto-replacing O→0 or I→1. | Position-9 check digit is mandatory under US 49 CFR 565 for vehicles within its scope. EU 2021/535 applies the check to new covered vehicle types from 6 July 2022 and to registration, placement on the market and entry into service of covered vehicles from 7 July 2026. Check the vehicle’s market and age. **Warn and still accept** (product choice). |
| Istimara sequence number (الرقم التسلسلي) | preserve the printed digit string | 9 and 10 digits are reported (**secondary-only**). The issuer’s full length range was **unverified**; use issuer lookup for other lengths |
| Customs card number (imported vehicles) | trimmed string | Format **not publicly documented** |
| Motor insurance policy number | trimmed text | Insurer-specific; the issuer’s current interface defines any length limit |
| NPHIES patient identifier | `{ system, type, value }`, type from the seven NPHIES patient ID codes in `references/localization/fields/lists.md` (ValueSet 1.0.0; ZATCA invoice schemes are not valid here) | ValueSet codes official; pin the IG version |
| Medical record number, insurance member id | issuer string; NPHIES `Coverage.subscriberId` max 50 applies specifically to that field | **No national format.** Whether the member id equals the National ID is **not stated**. |
| Insurance policy or group number | trimmed text, up to 30 (NPHIES `Coverage.class.value`) | Insurer-assigned |
| Seha sick-leave service code | preserve the service code as issued | MOH’s lookup takes the service code and ID/Iqama. An exhaustive prefix or length specification was **unverified**; route verification to Seha. |
| SCFHS practitioner number, "unified health file" number | trimmed string with its issuer, when the workflow needs it | Format **not publicly documented**: collect it only where operationally needed; no invented validation |
| Noor student id | the student's ID/Iqama | No separate public format |
| University grades | letter code ↔ Arabic code by mapping (أ+ ↔ A+), 4- or 5-point scale | Unified Undergraduate Regulation (1444), Annex 1; table in `references/localization/fields/lists.md` |
| School grades, Qiyas / Tahsili scores | store the reported value, test name and scale | A standardised score need not be a percentage. Verify the institution or ETEC scale before setting bounds |
| Title deed number (رقم الصك) | 12 ASCII digits are a reported electronic-deed pattern. Accept other printed identifiers | **secondary-only**; verify the deed on Najiz |
| Ejar contract, REGA property number, FAL licence, real-estate ad licence | trimmed string | **Not publicly documented** |
| GOSI, Qiwa establishment numbers | digit or printed string | **Not publicly documented**: accept any length |
| Working hours | normally up to 8/day, 48/week; up to 6/day, 36/week for Muslims in Ramadan | Labor Law Art. 98 (HRSD) |

- Fitness and coaching licences: store the issuer with the licence number (e.g. وزارة الرياضة for
  fitness coaches, الهيئة السعودية للتخصصات الصحية for health practitioners, or other); the mapping
  of profession to issuer is **inferred**.
- Food data: SFDA publishes Saudi Food Composition Tables (about 130 dishes); bulk reuse had no
  published licence as of 2026, so check terms. Saudi dish names need dialect aliases and household
  portions.

## Sources

[Sources for this guide](../../citations/localization/fields/sector-records.md)
