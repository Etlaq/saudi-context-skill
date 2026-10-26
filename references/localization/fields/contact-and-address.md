# Fields: contact and address

Phone, email, National Address. Rendering LTR values in Arabic: `../arabic-ui.md`.

## Defaults

- **Store phones as E.164**: mobile `+9665XXXXXXXX`. Accept `05…`, `5…`, `9665…`, `+966…`, `00966…`, spaces, dashes, brackets, Arabic-Indic digits and bidi marks. Use `libphonenumber` (region `SA`) when more than Saudi mobiles are accepted. As-you-type behaviour: `../forms-and-fields.md` (Dynamic inputs).
- **Validate a mobile as `5` + 8 digits** after stripping the country code and trunk `0`. Leave operator prefixes out of validation: numbers are portable and allocations change.
- **Display LTR**: `050 123 4567` locally, `+966 50 123 4567` internationally.
- **Accept only mobiles for anything that receives SMS or OTP**; accept landlines only where they fit (a business contact).
- **Collect the National Address as SPL components**, with the additional number as its own labelled field. Store city (and district, when picked from SPL's list) as ids.
- **Collect the full structured address only when delivery or invoicing needs it**, as ZATCA B2B invoices do (`../../compliance/tax-einvoicing.md`).

## Decision guide

- The app can call SPL from a backend (API key on the server): let the user enter the short address and fill the rest in both languages. Otherwise collect the components.
- Full city and district coverage needed: the city list in `lists.md` is a curated starter; fetch SPL's city and district lookups in both languages at build time with your own key and freeze them.
- A map pin is collected in addition to the address.

## Core knowledge

### Phone ranges (CST National Numbering Plan)

| Range | National shape | Pattern after normalizing | Notes |
|---|---|---|---|
| Mobile | `05X XXX XXXX` | `^5\d{8}$` | 052 is a contingency range; 06 is the future mobile range. Operator prefixes aren't published by CST. |
| Geographic | `01Z NXX XXXX` | `^1[1-467][2-8]\d{6}$` | 11 Riyadh, 12 Makkah/Jeddah/Taif, 13 Eastern, 14 Madinah/Tabuk/North, 16 Qassim/Hail, 17 South. 015 doesn't exist. |
| Toll-free | `800 XXX XXXX` | `^800\d{7}$` | No trunk `0`; display it without a +966 prefix. |
| Unified | `9200 XXXXX` | `^92(?:00\|11\|22)\d{5}$` | Shared-cost business numbers. |
| Emergency and short codes | 911, 112, 999, 998, 997, 937, 993 | not a form value | Reject as a contact number. |

- A well-formed number is still unverified. Only an OTP proves the user controls it, and only at that moment. Keep OTP codes out of logs.
- Unverified: whether 800 and 9200 numbers can be dialled from abroad.
- Help numbers to show in health or safety features (**verify** before each release):
  - 911 unified emergency: SPA (Jun 2026) names operating 911 centres in Makkah, Madinah, Riyadh and the Eastern Region and says expansion continues. Don't claim nationwide 911.
  - The national platform's emergency directory (my.gov.sa, updated 10 Dec 2024; blocked from abroad) still lists 999 police, 997 ambulance, 998 civil defence and 993 traffic accidents beside 911. Show the specialist number wherever 911 coverage isn't confirmed.
  - 937 MOH; 920033360 NCMH mental-health line, 08:00–20:00 and Saturday 13:00–20:00, not 24 hours (as cited by a Saudi app's safety specification from SRCA, 998.gov.sa, MOH and NCMH).

### Email

Trim; lower-case the domain; keep the local part as typed; validate with `z.email()`. The Arabic TLD `.السعودية` exists next to `.sa`; accept IDN domains only if your sender can deliver to them.

### National Address (SPL)

| # | Arabic label | English label | Stored | Pattern |
|---|---|---|---|---|
| 1 | العنوان المختصر | Short address | upper case, no space | `^[A-Z]{4}\d{4}$`, e.g. `RRRD2929` |
| 2 | رقم المبنى | Building number | 4 digits | `^\d{4}$` |
| 3 | اسم الشارع | Street | text as typed, with its script | up to 100 chars |
| 4 | الرقم الإضافي | Additional number | 4 digits | `^\d{4}$` |
| 5 | الحي | District | SPL id, or text as typed | |
| 6 | المدينة | City | city id | from a list |
| 7 | الرمز البريدي | Postal code | 5 digits | `^\d{5}$` |

- Short address: 4 letters (region, branch, division, a distinguishing letter) and the 4-digit building number. The letter-to-region table is **not published**: store it normalized, without decoding it or cross-checking it against the city.
- Postal code first digit → region (1 Riyadh … 8 Jazan) comes from Wikipedia citing older SPL pages, **not SPL's current page**: a soft hint at most.
- SPL's API returns one language per call; English values look machine-transliterated. A bilingual list needs two calls joined by id.
- Keep the street name as typed, untranslated (SPL keeps one name per record).
- Example Arabic display, with each number isolated LTR: `2929 طريق الملك فهد، العليا، الرياض 12211 - 7788`.

## Check before delivering

- [ ] Phones use `type="tel"` (`type="number"` drops the `0` and the `+`).
- [ ] The additional number has its own «الرقم الإضافي» label, separate from "address line 2" or "apartment".
- [ ] Short-address letters stay undecoded; the postal-code region digit blocks nothing.
- [ ] The SPL API key stays on the server.
- [ ] A number counts as verified only after an OTP to an SMS-capable mobile.

## Sources

CST may merge the geographic ranges into a single `01`: re-check the numbering plan before tightening landline rules, and SPL's current component labels before relabelling fields.

- CST National Numbering Plan RR08, 5th version (February 2024), via https://www.cst.gov.sa/en ; ITU E.129 Saudi plan: https://www.itu.int/dms_pub/itu-t/oth/02/02/T02020000B70006PDFE.pdf
- Emergency numbers: SPA, 911 centres (Jun 2026): https://www.spa.gov.sa/fa/N2615201 ; national directory: https://my.gov.sa/en/emergency-contact
- SPL National Address: https://splonline.com.sa/en/national-address-1/ ; API overview: https://splonline.com.sa/en/national-address-api/
- National Address API developer documentation (indexed 25 Oct 2026; search, verification, geocoding and region/city/district lookups): https://api.address.gov.sa/apidocumentation . Documentation is not evidence of an onboarded integration.
- Secondary-only: short-address letter meanings; the postal-code region digits. Full record: `research/sources-and-research.md`.
