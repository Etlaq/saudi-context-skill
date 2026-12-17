# Forms and fields

Decide what to collect and what to derive before building the form. Look up each format in
`references/localization/fields/`. Use [validation and UX](forms-validation-and-ux.md) for
normalization, editing, error messages and submission.

## Defaults

1. **Ask for each value once, in one script**, whichever the user prefers, unless it has two
   independent official values (legal Arabic and English names where the document/issuer holds
   both: `references/localization/fields/identity.md`).
2. **Derive the other language** where an official mapping exists: city ID → `الرياض` / `Riyadh`;
   IBAN bank code → bank name; Hijri ↔ Gregorian; plate Arabic ↔ Latin.
3. **One canonical stored form per field:** Western digits, no separators, uppercase, E.164
   phones, ISO codes, amounts in integer halalas (unit prices at own scale:
   `references/localization/fields/business-and-money.md`), Gregorian `YYYY-MM-DD` keys. Store IDs
   and derive labels at render time.
4. **Keep free text as typed.** Show street names, job titles and display names in their original
   script in both interfaces, without translation or transliteration.
5. **Validation proves shape only:** identity, account ownership and registration are confirmed by
   the issuer (Absher, Yakeen/Nafath, SPL, bank, ZATCA) via backend; Luhn/mod-97 pass is still
   unconfirmed.
6. **Where no public format exists, accept a trimmed string and say so.** Add no invented format to
   the "**not publicly documented**" list below.
7. **Accept common input formats** (`05…`, `5…`, `966…`, `+966…`, `00966…`, `+966 05…`,
   Arabic-Indic digits, spaces, dashes, pasted labels) and normalize to one stored form.
8. **Collect only what the flow needs**, mask identifiers outside owner screens, and keep them out
   of URLs, logs, analytics, error reports and browser storage (record IDs only in paths/queries).

## Decision guide

Ask the user when: flow is identity-grade (KYC, contracts, HR, insurance, travel); audience
includes visitors, pilgrims or GCC citizens (passport/border number); a field has no public format
(GOSI, Qiwa, Ejar, MRN, policy numbers); backend issuer lookup exists (SPL, Yakeen, bank); digit
system, calendar or riyal renderer isn't set (`references/localization/arabic-ui.md`,
`references/core/calendar-time.md`); B2B invoices need full National Address + buyer VAT
(`references/compliance/tax-einvoicing.md`); or vehicles are handled
(`references/localization/license-plates.md`).

Language storage choice per field: **Single-language** (digits, Latin codes, or free text in typed
script); **Derived** (one ID/value, other language computed); **Truly bilingual** (only legal names
where document/issuer has both).

## Core knowledge

### Decision table

| Field | Kind | Stored as | Validate offline | Detail |
|---|---|---|---|---|
| National ID / Iqama | Single | 10 digits, `1…` / `2…` | `^[12][0-9]{9}$` + Luhn (**de facto**) | `references/localization/fields/identity.md` |
| Visitor / border number | Single | 10 digits | `^[0-9]{10}$`; digit 1 hint only | `references/localization/fields/identity.md` |
| Passport | Single | Preserve the issuer’s printed number | TD3 MRZ number field uses nine positions; apply ICAO check digits when parsing MRZ | `references/localization/fields/identity.md` |
| Legal name | Bilingual if on doc, else single | Saudi ID: `{ar:{4}, en:{4}}`; others: own parts (mononym valid) | letters per script, <=50/part | `references/localization/fields/identity.md` |
| Display name | Single | `{text, script}` | up to 100 | `references/localization/fields/identity.md` |
| Gender, nationality | Derived | `male`/`female`; ISO alpha-2 | enum | `references/localization/fields/identity.md` |
| Mobile | Single | E.164 `+9665XXXXXXXX` | `5` + 8 digits | `references/localization/fields/contact-and-address.md` |
| Landline, toll-free, unified | Single | E.164 or national | per range | `references/localization/fields/contact-and-address.md` |
| National Address | Mixed | components; city/district IDs | per component | `references/localization/fields/contact-and-address.md` |
| CR / UNN | Single | 10 digits (`7…` UNN, **inferred**) | shape only, no checksum | `references/localization/fields/business-and-money.md` |
| VAT number | Single | 15 digits | `^3[0-9]{13}3$` | `references/localization/fields/business-and-money.md` |
| IBAN | Single (bank derived) | `SA` + 2 check + 2 bank + 18 acct | ISO 13616 mod-97 | `references/localization/fields/business-and-money.md` |
| Amount, salary | Single | integer halalas | <=2 decimals | `references/localization/fields/business-and-money.md` |
| Unit price, quantity | Single | decimal at own scale | >2 decimals allowed (ZATCA) | `references/localization/fields/business-and-money.md` |
| Calendar date | Derived | Gregorian key (+ Hijri if doc is Hijri) | real date, one pinned converter | `references/core/calendar-time.md` |
| Vehicle plate | Derived | type + Latin letters + number | 17-letter set, reversed order | `references/localization/license-plates.md` |
| VIN, Istimara, licence, insurance | Single | VIN uppercase; others as printed | VIN shape; check digit warns only | `references/localization/fields/sector-records.md` |
| Health, education, RE, HR IDs | Single | trimmed string | mostly length only | `references/localization/fields/sector-records.md` |

### Check digits: what is verified

| Algorithm | Field | Status |
|---|---|---|
| Luhn mod 10 | National ID / Iqama | **De facto, not official.** SAMA confirms a verification digit exists; NIC does not publish formula. Failure shows calm warning + user override, flagged for issuer check (**product default**). |
| ICAO 9303 7-3-1 | Passport MRZ | Official |
| ISO 13616 mod 97 | IBAN | Official |
| 49 CFR 565 / EU 2021/535 mod 11 | VIN position 9 | Official for North America and EU new M/N/O types from 6 Jul 2022; not all markets/older vehicles. Warn and still accept |
| mod 11 / Luhn | Kuwait Civil ID / Emirates ID | Unofficial; warn and still accept |

### Not publicly documented: accept as free text

Saudi ID check-digit formula (officially); Luhn on visitor/pilgrim numbers; border-number prefix
(SAMA’s 3/5 rule describes a visitor MOI number); Saudi passport pattern; Bahrain CPR check digit; Oman civil number length; SPL
short-address letter table; free bilingual SPL city/district list; check digits for CR, UNN or VAT;
official IBAN bank-code list (digital banks unknown); GOSI/Qiwa formats; Istimara sequence length
(9 vs 10); whether driving licence equals ID; insurance policy, MRN, member-ID, SCFHS, Ejar, REGA
property, FAL and ad-licence formats; Seha sick-leave code length; MOE school grade bands; ETEC
score scales; official Saudi transliteration standard; official Arabic nationality adjectives.

### Input attributes

| Field | `dir` | `inputMode` | Other |
|---|---|---|---|
| ID, Iqama, CR, VAT, postal, building, additional | `ltr` | `numeric` | `type="text"` (`number` drops leading zeros/Arabic-Indic); no `maxLength`; `autoComplete="off"` for IDs |
| Mobile | `ltr` | `tel` | `type="tel"`, `autoComplete="tel"`; example placeholder `05X XXX XXXX`, never `"must start with 05"` |
| Email | `ltr` | `email` | `type="email"`, `autoComplete="email"` for common ASCII addresses. See [internationalized email](fields/contact-and-address.md#email) for exceptions. |
| IBAN, VIN, passport, short address | `ltr` | `text` | `autoCapitalize="characters"`, `spellCheck={false}` |
| Amount | `ltr` | `decimal` | `type="text"` |
| OTP | `ltr` | `numeric` | `autoComplete="one-time-code"` |
| Arabic name parts | `rtl` | `text` | `lang="ar"` |
| English name parts | `ltr` | `text` | `lang="en"`, `autoCapitalize="words"` |
| Street or district free text | `auto` | `text` | user's script sets direction |

Labels stay in UI language; only input `dir` changes (`references/localization/arabic-ui.md`).
For the shared normalization contract, dynamic inputs, state/copy inventory and wiring, see
[forms-validation-and-ux](forms-validation-and-ux.md).

## Sources

[Sources for this guide](../citations/localization/forms-and-fields.md)
