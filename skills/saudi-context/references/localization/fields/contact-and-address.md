# Fields: contact and address

Phone, email, National Address. Rendering LTR values in Arabic:
`references/localization/arabic-ui.md`.

## Defaults

- **Store phones as E.164**: mobile `+9665XXXXXXXX`. Accept `05…`, `5…`, `9665…`, `+966…`, `00966…`,
  spaces, dashes, brackets, Arabic-Indic digits and bidi marks. Use `libphonenumber` (region `SA`)
  when more than Saudi mobiles are accepted. As-you-type behaviour:
  `references/localization/forms-validation-and-ux.md` (Dynamic inputs).
- **Validate a mobile as `5` + 8 digits** after stripping the country code and trunk `0`. Leave
  operator prefixes out of validation: numbers are portable and allocations change.
- **Display LTR**: `050 123 4567` locally, `+966 50 123 4567` internationally.
- **Accept only mobiles for anything that receives SMS or OTP**; landlines only where fit.
- **Collect the National Address as SPL components**, with the additional number as its own «الرقم
  الإضافي» field, separate from "address line 2" or "apartment". Store city (and district, when
  picked from SPL's list) as ids.
- **Collect the full structured address only when delivery or invoicing needs it**, as ZATCA B2B
  invoices do (`references/compliance/tax-einvoicing.md`).
- **Rural, unnumbered-street and compound fallbacks:** outside numbered urban grids, streets may
  lack names/numbers and gated compounds use internal villa/building numbers. Allow a landmark or
  compound-unit note in street free text and pair with a map pin (**inferred**).

## Decision guide

- The app can call SPL from a backend (API key on the server): let the user enter the short address
  and fill the rest in both languages. Otherwise collect the components.
- Full city and district coverage needed: the city list in `references/localization/fields/lists.md`
  is a curated starter; fetch SPL's city and district lookups in both languages at build time with
  your own key and freeze them.
- A map pin is collected alongside the address: store the pin coordinates separately from the
  structured National Address components and any typed free text
  (`references/localization/developer-resources.md`).

## Core knowledge

### Phone ranges (CST National Numbering Plan)

| Range | National shape | Pattern after normalizing | Notes |
|---|---|---|---|
| Mobile | `05X XXX XXXX` | `^5\d{8}$` | 052 is a contingency range; 06 is the future mobile range. Operator prefixes aren't published by CST. |
| Geographic | `01Z NXX XXXX` | `^1[1-467][2-8]\d{6}$` | 11 Riyadh, 12 Makkah/Jeddah/Taif, 13 Eastern, 14 Madinah/Tabuk/North, 16 Qassim/Hail, 17 South. 015 doesn't exist. |
| Toll-free | `800 XXX XXXX` | `^800\d{7}$` | No trunk `0`; display it without a +966 prefix. |
| Unified | `9200 XXXXX` | `^92(?:00\|11\|22)\d{5}$` | Shared-cost business numbers. |
| Emergency and short codes | 911, 112, 999, 998, 997, 937, 993 | not a form value | Reject as a contact number. |

- A well-formed number is still **unverified**. Only an OTP proves the user controls it, and only at
  that moment. Keep OTP codes out of logs.
- **Unverified**: whether 800 and 9200 numbers can be dialled from abroad.
- Help numbers for health/safety (**verify** before release): 911 in Makkah, Madinah, Riyadh,
  Eastern Region (SPA, 22 Nov 2026; not nationwide); my.gov.sa (10 Dec 2024) lists 999 police,
  997 ambulance, 998 civil defence, 993 traffic beside 911 (show specialist numbers where 911
  unconfirmed); 937 MOH; 920033360 NCMH (08:00–20:00, Sat 13:00–20:00, **secondary-only**).

#### Mobile normalization and state machine

Start from the shared bidi-override, presentation-mark, 26-codepoint whitespace, dash and digit
rules in `references/localization/forms-validation-and-ux.md`. The result is
`{ ok, state, e164, error_key }`. `state` is `"partial"`, `"complete"` or `"invalid"`, and `ok` is
`true` only when `state === "complete"`. An interactive UI holds `"partial"` errors
(`phone.required`, `phone.incomplete`) until blur
(`references/localization/forms-validation-and-ux.md`, Dynamic inputs). Single-shot validation
returns `ok: false` for `"partial"`.

The steps run in this order:

1. Check the raw input for bidi overrides `U+202A–U+202E` **before** stripping a leading pasted
   label. Otherwise `^[^0-9+]*` would strip a leading `\u202e` and hide the spoofing. A hit is
   `invalid`, `phone.format`.
2. Normalize digits and strip presentation bidi marks
   (`references/localization/forms-validation-and-ux.md`), trim outer shared
   whitespace, and strip a leading non-digit, non-`+` label (`^[^0-9+]*`, such as `"جوال: "` or
   `"Mobile -"`). Then strip phone separators: shared whitespace, permitted dashes, `(`, `)` and
   `.`.
3. Empty (`""`, `null` or `undefined`): `partial`, `phone.required`.
4. Not a full-string match of `^\+?[0-9]*$` (for example `"05o1234567"` or an extra `+`):
   `invalid`, `phone.format`.
5. Route the prefix into `intl` or `national`:
   - Starts with `+`: `intl = s[1:]`.
   - Else starts with `00`: `intl = s[2:]`.
   - Else starts with `920` (no `+` or `00`): `invalid`, `phone.not_mobile`. It reads as a Saudi
     unified `9200xxxxx` number, not Pakistan `+92`. `+92…` and `0092…` route through `+` or `00`
     and end in `phone.country`.
   - Else starts with `9`: `intl = s`.
   - Else: `national = s`, with no country prefix.
6. When `intl` is set and shorter than 3 characters, return `partial`, `phone.incomplete` if
   `"966"` starts with `intl` (`+`, `+9`, `00`, `009`, `9`, `96`), otherwise `invalid`,
   `phone.country` (`95`, `92`). If `intl` is 3 or more characters and does not start with `"966"`
   (`+44…`, `+9675`, `+92…`, `0092…`), return `invalid`, `phone.country`. Otherwise
   `national = intl[3:]`.
7. Strip one leading trunk `"0"` from `national`. This handles `05…` and `+966 05…`.
8. Empty `national` (`"+966"`, `"00966"`, `"0"`): `partial`, `phone.incomplete`.
9. `national[0] !== "5"`: `invalid`, `phone.not_mobile`. Landlines (`011…`, `+966 11…`,
   `0096611…`), `800…`, `966920033360` and `+966 9200 33360` all end here.
10. `len(national) < 9` is `partial`, `phone.incomplete`. `len(national) > 9` is `invalid`,
    `phone.too_long`. `len(national) === 9` is `complete`, with `e164: "+966" + national` and
    `error_key: null`.

| Outcome | Inputs |
|---|---|
| Complete, `e164: "+966501234567"` | `"0501234567"`, `"501234567"`, `"966501234567"`, `"+966501234567"`, `"00966501234567"`, `"+966 0501234567"`, `"+966 50 123 4567"`, `"050-123-4567"`, `"(050) 123 4567"`, `"٠٥٠١٢٣٤٥٦٧"`, `"۰۵۰۱۲۳۴۵۶۷"`, `"\u200e+966 50 123 4567\u200f"`, `"جوال: 0501234567"`, `"0501234567\u0085"`, `"\ufeff0501234567"`, `"\u00a0050\u2007123\u202f4567"` |
| Partial, `phone.required` | `""`, `null` |
| Partial, `phone.incomplete` | `"+"`, `"0"`, `"00"`, `"9"`, `"96"`, `"05"`, `"+966"`, `"00966"`, `"+9665"`, `"050123"` |
| Invalid, `phone.country` | `"95"`, `"92"`, `"+44 7700 900123"`, `"+9675"`, `"+92 300 1234567"`, `"0092 300 1234567"` |
| Invalid, `phone.not_mobile` | `"0112345678"`, `"+966 11 234 5678"`, `"00966112345678"`, `"8001244444"`, `"800 124 4444"`, `"920033360"`, `"9200 33360"`, `"966920033360"`, `"+966 9200 33360"` |
| Invalid, `phone.too_long` | `"05012345678"` |
| Invalid, `phone.format` | `"05o1234567"`, `"\u202e0501234567"`, `"\u202d0501234567"`, `"\u202eجوال: 0501234567"`, `"0501234567\u202c"` |

### Email

Trim; lower-case the domain; keep the local part as typed; validate with `z.email()`. The Arabic TLD
`.السعودية` exists next to `.sa`; accept IDN domains only if your sender can deliver to them.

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

- Short address: 4 letters (region, branch, division, a distinguishing letter) and the 4-digit
  building number. The letter-to-region table is **not published**: store it normalized, without
  decoding it or cross-checking it against the city.
- Postal code first digit → region (1 Riyadh … 8 Jazan) comes from Wikipedia citing older SPL pages,
  **not SPL's current page**: a soft hint at most.
- SPL's API returns one language per call; English values look machine-transliterated. A bilingual
  list needs two calls joined by id.
- **Google Places vs SPL district drift:** map-pin reverse-geocoding (e.g. Google Places) often
  returns informal or English-transliterated neighbourhood names that differ from SPL's official
  district list; keep the SPL district ID canonical and never overwrite it silently from a map
  lookup (**inferred**).
- Keep the street name as typed, untranslated (SPL keeps one name per record).
- Example Arabic display, with each number isolated LTR:
  `2929 طريق الملك فهد، العليا، الرياض 12211 - 7788`.

## Sources

[Sources for this guide](../../citations/localization/fields/contact-and-address.md)
