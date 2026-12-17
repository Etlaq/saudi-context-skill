# Fields: identity

National ID, Iqama, visitor, border, passport, GCC numbers; names, gender, nationality.

## Defaults

- Store every MOI number as **10 Western digits in a string**. Accept spaces, dashes, Arabic-Indic
  and Persian digits and pasted bidi marks; mask IDs in lists and keep them out of URLs and logs
  (`references/localization/forms-and-fields.md`, `references/compliance/data-protection.md`).
- **Read the first digit** and show the result ("مواطن" / "مقيم") without asking the user to choose.
- **Luhn over 10 digits is de facto, not official.** Use it for a calm typo warning; keep an
  operator override.
- Visitors take a separate path (passport, optionally border number), skipping citizen/resident ID.
- **Identity-grade records take the legal name as the document or issuer holds it.** Four parts in
  both scripts only where required (Saudi ID data; four-part convention is **secondary-only**). A
  foreign passport keeps its structure (primary + secondary, or mononym, possibly no Arabic).
  Everything else takes one name in the user's script.
- **Don't photograph or copy ID documents by default:** collect the number and verify with the
  issuer. Copying gate (PDPL Art. 28): Passport below.
- Ask for gender and nationality only when the service needs them.

## Decision guide

- **Citizen-only flow:** accept `1…` only, label "رقم الهوية الوطنية".
- **Residents & citizens:** accept `1…` and `2…`, label "رقم الهوية / الإقامة" / "National ID /
  Iqama number".
- **Visitors, pilgrims, GCC citizens:** passport (and border number if needed). A GCC citizen in
  KSA also has an MOI number starting `3` or `5` (SAMA).
- **Display name, greeting, delivery recipient:** one `{ text, script }` field, shown as typed.
- If Luhn rejects an ID the issuer accepts, keep the override. Document any relaxation of client rules.

## Core knowledge

### The 10-digit MOI number

Official structure: SAMA Account Opening Rules, Appendix C.

| Digit 1 | Holder | Arabic label | English label |
|---|---|---|---|
| 1 | Saudi citizen | رقم الهوية الوطنية / السجل المدني | National ID number |
| 2 | Foreign resident, dependants included | رقم الإقامة | Iqama number |
| 3 or 5 | Visitors (Umrah, business, special visits), GCC citizens | رقم الزائر / رقم الحدود | Visitor / border number |
| 6 | Hajj pilgrims | رقم الحاج | Pilgrim number |
| 7 | Government bodies, companies, charities, missions | الرقم الموحد | Entity number |

- Digits 2–9 are a serial; digit 10 is a verification digit whose formula SAMA says the National
  Information Center gives on request: **not publicly documented**.
- Implementations use plain Luhn over 10 digits (unofficial, `Saudi-ID-Validator`): `1000000008`
  valid, `1000000000` invalid. Whether Luhn holds for visitor (`3`, `5`) and pilgrim (`6`) numbers
  is **unknown**.
- **Border number** (رقم الحدود): SAMA’s `3` or `5` applies to the visitor MOI computer number. It gives no separate border-number prefix rule. Secondary sources say "usually 3 or 4". **Unresolved**: validate `^[0-9]{10}$` and use
  digit 1 as a soft hint only; no checksum; persistence across visits is disputed.

#### Citizen and resident ID validation (`national_id`)

Apply the shared contract in `references/localization/forms-validation-and-ux.md` first: strip
presentation bidi marks, the 26-codepoint whitespace set and permitted dashes, and map Arabic-Indic/Persian digits to ASCII `0-9`. Returns
`{ ok, value, kind, luhn_ok, error_key }`; first failing check wins:

1. Raw input has `U+202A–U+202E`: `id.format`.
2. Empty (`""`, `null`, `undefined`): `id.required`.
3. Fails full-string `^[0-9]{10}$` (controls like `U+001C` fail here): `id.format`.
4. Digit 1 not `1` or `2` (`3`, `5`, `6`, `7`): `id.kind`.
5. Derive `kind` (`"citizen"` for `1…`, `"resident"` for `2…`); `citizen_only` rejects `resident`
   with `id.citizen_only`.
6. Plain Luhn mod 10: pass gives `ok: true, luhn_ok: true, error_key: null`; failure still gives
   `ok: true, luhn_ok: false, error_key: "id.checksum"` (soft warning + operator override).

Failures at steps 1–4 return `ok: false, kind: null, luhn_ok: null`; `citizen_only` also returns
`luhn_ok: null`.

| Input | Result |
|---|---|
| `"1000000008"`, `"١٠٠٠٠٠٠٠٠٨"`, `"1000000008\n"`, `"\ufeff1000000008"`, `"\u00851000000008"`, `"\u20071000000008\u202f"` | `ok: true, kind: "citizen", luhn_ok: true, value: "1000000008"` |
| `"2000000006"` | `ok: true, kind: "resident", luhn_ok: true` (with `citizen_only`: `id.citizen_only`) |
| `"1000000000"` | `ok: true, kind: "citizen", luhn_ok: false, error_key: "id.checksum"` |
| `"3000000004"` | `id.kind` |
| `"100000000"`, `"\u001c1000000008"`, `"\u202a1000000008"`, `"\u202e1000000008"`, `"1000000008\u202e"` | `id.format` |
| `""`, `null` | `id.required` |

### Passport and GCC IDs

- For a TD3 passport MRZ, the number occupies nine positions. Decode filler characters according to ICAO. Preserve the printed issuer value separately and verify other document formats against their specifications; **no Saudi-specific pattern is
  published**. Store issuing country and Gregorian expiry. Check MRZ weights (7-3-1; A=10…Z=35;
  `<`=0). **Copying gate:** capture an ID/passport image only where law or a competent public
  entity requires it (PDPL Art. 28, Reg. Art. 31), and destroy it when the purpose ends; biometric
  matching is sensitive data (`references/compliance/data-protection.md`).
- **GCC IDs (shape only; warn and still accept):** UAE Emirates ID (`784`+year+serial+check, 15
  digits, unofficial Luhn); Kuwait Civil ID (12 digits, unofficial mod 11); Bahrain CPR (9 digits,
  check not public); Qatar QID (11 digits, none known); Oman civil number (**not publicly
  documented**).

### Names, gender and nationality

- Legal Arabic and English names are **independent official values** (English matches civil
  register/passport, not a transliteration; ICAO lists 16 Latin spellings of محمد; no official
  Saudi transliteration standard found).
- **Four parts** in Saudi ID data, first → family in both scripts (other documents keep their own):
  1 `الاسم الأول` / First name; 2 `اسم الأب` / Father's name; 3 `اسم الجد` / Grandfather's name;
  4 `اسم العائلة` / Family name.
- `بن`/`بنت` is usually omitted; keep only if on the document. Keep `آل` and `ال` attached to the
  family name. `عبدالله` and `عبد الله` both occur (**not publicly documented**). Honorifics
  (الأمير، الشيخ، د.، م.) go in a separate optional title field.
- **Search and dedupe:** fold `أ إ آ ٱ`→`ا`, `ة`→`ه`, `ى ئ ی`→`ي`, `ؤ`→`و`, `ک`→`ك`; strip
  spaces, tatweel and diacritics (plates fold onto `ى`:
  `references/localization/license-plates.md`). Store the folded key separately; keep typed name.
- Optional Latin transliteration suggestion when English is empty: label as a suggestion to check
  against the passport, store source `user` vs `document`/`issuer`, never present as official.
- **Gender:** `"male" | "female"` (`ذكر` / Male, `أنثى` / Female) where the service specifically requires those categories. Read passport sex from its own field. ICAO TD3 allows `M`, `F` or `<` (unspecified). Use self-declared gender. Never infer it from a name («لا نستنتجه من اسمك»). Separate a role
  (`مدرب`/`مدربة`) from who is served (`رجال`/`نساء`/`مجموعات مختلطة`). Display people as
  first + family name («فيصل الحربي»), not initials.
- **Nationality:** ISO 3166-1 alpha-2 with labels from [nationalities](nationalities.md), not
  `Intl.DisplayNames`. Order: Saudi, GCC, then collated. Sensitive if it reveals ethnic origin
  (`references/compliance/data-protection.md`).

## Sources

[Sources for this guide](../../citations/localization/fields/identity.md)
