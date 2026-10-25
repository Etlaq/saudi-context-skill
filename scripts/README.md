# Reference scripts

Reference implementations of the Saudi field rules in `references/`: Python 3 (`saudi_fields.py`) and Node ESM (`saudi-fields.mjs`). The validators need no dependencies and share behavior, error keys and test vectors. Python Hijri conversion needs the optional `hijridate` package; converter differences are listed below.

**Shape validation is not identity verification.** A Luhn-valid ID, a mod-97-valid IBAN or a well-formed VAT number has the right shape and nothing more. Only the issuer, called from a backend, confirms identity, account ownership or registration: Absher, Yakeen/Nafath, the bank, ZATCA or SPL (`references/localization/forms-and-fields.md`, Defaults 5).

```sh
python3 -I -B scripts/saudi_fields.py --test
node scripts/saudi-fields.mjs --test
```

## Functions

| Python / JS | What it does | Implements |
|---|---|---|
| `normalize_digits` / `normalizeDigits` | Converts Arabic-Indic (U+0660–0669) and Persian (U+06F0–06F9) digits to ASCII. Strips the bidi marks U+200E, U+200F, U+061C and U+2066–2069. Optionally removes whitespace (the shared set below) and dashes (`-`, U+2010–2015, U+2212). `null`/`None`/`undefined` count as an empty string. | `../references/localization/arabic-ui.md`, `../references/localization/fields/identity.md` |
| `national_id` / `nationalId` | Checks the shape `^[12][0-9]{9}$`; a value with U+202A–202E gets `id.format`. Returns `kind` (`citizen` or `resident`) from the first digit, plus `luhn_ok`. Visitor, pilgrim and entity numbers get `id.kind`; the optional citizen-only mode returns `id.citizen_only`. | `../references/localization/fields/identity.md` |
| `mobile` | Normalises a mobile number to E.164 `+9665XXXXXXXX`. Accepts `05…`, `5…`, `966…`, `+966…`, `00966…` and `+966 05…`, with any digit set and separators, and strips a leading pasted label. A value with U+202A–202E anywhere is `invalid` / `phone.format`, checked before the label is stripped. Returns a `state`: `partial`, `complete` or `invalid`. | `../references/localization/fields/contact-and-address.md`, `../references/localization/forms-and-fields.md` (Dynamic inputs) |
| `vat_number` / `vatNumber` | Checks the shape `^3[0-9]{13}3$`. Sets the informational flag `vat_group` when the 11th digit is `1`. | `../references/localization/fields/business-and-money.md` |
| `unified_number` / `unifiedNumber` | Checks the shape `^7[0-9]{9}$`. Options: accept a legacy 10-digit CR number, or relax the length to 9 digits. | `../references/localization/fields/business-and-money.md` |
| `iban` | Checks for 24 characters matching `^SA[0-9]{4}[A-Z0-9]{18}$` with recalculated ISO 13616 mod-97 check digits. Remainder-1 aliases with check digits `00`, `01` or `99` are rejected. Extracts the bank code and looks up the bank name from the optional map. | `../references/localization/fields/business-and-money.md` |
| `parse_amount` / `parseAmount` | Converts an amount to integer halalas, from the digit strings and never through a float; JS returns a `BigInt`. Accepts `1234.5`, `1,234.50` and `١٬٢٣٤٫٥`. Rejects `1,5` and more than 2 decimals. At most 15 integer digits, leading zeros included (`amount.too_long`): halalas then stay below 10^17, inside signed 64-bit / SQL `bigint`, and Python never reaches its `int()` digit limit. JS still needs `BigInt`, since 10^17 > 2^53. | `../references/localization/fields/business-and-money.md` |
| `arabic_search_normalize` / `arabicSearchNormalize` | Runs the 5-step search fold: NFKC and digits; remove tashkeel and tatweel; fold alef, ya, ta marbuta and hamza forms; lowercase and strip bidi marks; optional light stemming. Use it on the index and the query only, never on stored text. | `../references/localization/search-and-discovery.md` |
| `gregorianToHijri` (JS) | Converts a Gregorian date to Umm al-Qura parts with `Intl` (`en-SA-u-ca-islamic-umalqura-nu-latn`, 12:00 UTC, UTC zone). Checks the bounds 1300–1600 AH and asserts that the calendar actually resolved to `islamic-umalqura`. | `../references/core/calendar-time.md` |
| `gregorian_to_hijri` (Python) | Converts using `hijridate` if it is installed; its table can disagree with ICU (bounds 1343–1500 AH). Otherwise it returns `date.converter_missing`, and the self-test skips it. | `../references/core/calendar-time.md` |

### Shared input rules

- **Whitespace** is one explicit set in both twins, never the runtime's `\s`, `strip()` or `trim()`: U+0009–000D, U+0020, U+0085, U+00A0, U+1680, U+2000–200A, U+2028, U+2029, U+202F, U+205F, U+3000 and U+FEFF (`WHITESPACE_CODEPOINTS`). It is used for stripping, separators and the search tokeniser. U+001C–001F and U+200B are not whitespace and fail shape checks.
- **Bidi embeddings and overrides U+202A–202E** are never stripped. Every validator (`national_id`, `mobile`, `vat_number`, `unified_number`, `iban`, `parse_amount`) checks the raw value for them first and returns its format key (`id.format`, `phone.format`, `vat.format`, `unn.format`, `iban.format`, `amount.format`).
- **Lengths count code points** in both twins, so an astral character is one character.
- **Arguments to the Gregorian-to-Hijri helpers** must be finite integers (year 1–9999, month 1–12, day 1–31), and must form a real Gregorian date, checked even when the optional Python converter is absent; anything else, including `2026.5` and booleans, returns `date.invalid`. Python also accepts an integral float such as `2026.0`, which JS cannot tell apart from `2026`.

Validators return **message keys**, not text, for example `id.checksum`, `phone.incomplete`, `iban.checksum`, `amount.grouping` or `amount.too_long`. The UI looks up the wording for the current language (`../references/localization/forms-and-fields.md`, Wiring).

## Caveats carried from the references

- **Luhn on the national ID is de facto, not official.** SAMA confirms that a verification digit exists, but the formula is not published; plain Luhn comes from the community Saudi-ID-Validator. A Luhn failure therefore returns `ok: true`, `luhn_ok: false` and `error_key: "id.checksum"` as a **soft** warning. The UI shows a calm "check the digits" message and keeps an operator override. Whether Luhn holds for visitor and pilgrim numbers is unknown.
- **The 10-digit UNN length is inferred** from secondary sources and samples; one Ministry of Commerce guide shows a 9-digit sample, which is why `relax_length` / `relaxLength` exists. CR, UNN and VAT numbers have no published check digit, so they get a shape check only.
- **The bank-code map is secondary.** SAMA publishes no list. Codes 80 and 15 are corroborated by SAMA's examples. SAMA's Arabic register confirms the current names for SNB, SAB and Emirates NBD (25 October 2026; **verify**); digital-bank codes remain unknown. See `../references/localization/fields/business-and-money.md` for scope and [SAMA's Arabic register](https://www.sama.gov.sa/ar-sa/Supervision/LicenseEntities/Pages/LicensedBanks.aspx) for names. A valid IBAN with an unknown code is accepted with no bank name.
- **The IBAN layout** (2-digit bank code plus 18 account characters) comes from the ISO/SWIFT registry via a mirror, which is a secondary source.
- **Hijri converter bounds differ:** ICU covers 1300–1600 AH (older builds 1318–1480, and ICU silently falls back to the arithmetic calendar outside its table), while `hijridate` covers 1343–1500 AH. Pin one converter and table version for canonical dates, or convert through one backend service. A pipeline using both must at least reject anything outside 1343–1500; pass `{minYear: 1343, maxYear: 1500}` to JS. This bounds check does not establish date parity. A local audit on 24 October 2026 found 758 differences in 1,931 sampled dates between ICU 78.3 and `hijridate` 2.6.0. For 2029-08-17, ICU returned 1451-04-06 and `hijridate` returned 1451-04-07. The self-tests check each implementation's vectors, not full cross-converter equivalence.
- **Choices the references leave open**, decided here and marked in the code:
  - `parse_amount` rejects a sign, a leading `.5`, a trailing `.` and space grouping.
  - Light stemming needs at least 3 letters to remain (`STEM_MIN_REMAINDER`).
  - `mobile` drops a leading non-digit label but marks a letter inside the number invalid.

IBAN checksum recalculation follows [SWIFT's validation test scenarios, section 4.3](https://www.swift.com/es/swift-resource/12361/download). A checksum confirms consistency only; it does not confirm an account.
