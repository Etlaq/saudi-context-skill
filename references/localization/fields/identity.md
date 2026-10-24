# Fields: identity

National ID, Iqama, visitor, border, passport, GCC numbers; names, gender, nationality.

## Defaults

- Store every MOI number as **10 Western digits in a string**. Accept spaces, dashes, Arabic-Indic and Persian digits and pasted bidi marks.
- **Derive the holder kind from the first digit** and show it ("مواطن" / "مقيم"); the user picks nothing.
- **Luhn over the 10 digits is de facto, not official.** Use it to catch typos with a calm message and keep an operator override.
- Visitors take a separate path (passport, optionally border number) that skips the citizen or resident check.
- **Identity-grade records take the legal name exactly as the document or issuer holds it.** Four parts in both scripts only where the issuer or its API requires them (Saudi ID data; the four-part convention is secondary-only). A foreign passport keeps its own structure: primary and secondary identifiers, or a primary identifier only (mononym), and possibly no Arabic name. Everything else takes one name in the script the user prefers.
- **Don't photograph or copy ID documents by default:** collect the number and verify it with the issuer. A copy needs a law or a competent authority's request (PDPL Art. 28; `../../compliance/data-protection.md`).
- Ask for gender and nationality only when the service needs them.

## Decision guide

- **Citizen-only flow:** accept only IDs starting with `1`, label "رقم الهوية الوطنية".
- **Anyone living in the Kingdom:** accept `1` (citizen) and `2` (resident), label "رقم الهوية / الإقامة" / "National ID / Iqama number".
- **Visitors, pilgrims, GCC citizens:** passport (and border number if needed). A GCC citizen in the Kingdom also has an MOI number starting 3 or 5 (SAMA).
- **Account display name, greeting, delivery recipient:** one `{ text, script }` field, shown as typed in both UIs.
- **Luhn rejects a number the issuer says is valid:** keep the override, and loosen the client rule only openly.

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

- Digits 2–9 are a serial; digit 10 is a verification digit whose formula SAMA says the National Information Center gives on request: **it is not published.**
- Implementations use plain Luhn over the 10 digits (unofficial, from the community `Saudi-ID-Validator`). Vectors: `1000000008` valid, `1000000000` invalid. Whether Luhn holds for visitor (3, 5) and pilgrim (6) numbers is **unknown**.
- **Border number** (رقم الحدود): 10 digits, on the visit visa or entry stamp. First digit: SAMA says 3 or 5; secondary sources say "usually 3 or 4". **Unresolved**: validate `^\d{10}$` and treat the first digit as a soft hint. No checksum. Whether it persists across visits: sources disagree.

### Passport

- Upper case, no spaces, `^[A-Z0-9]{1,9}$` (the ICAO MRZ document-number field). **No Saudi-specific pattern is published.** Store the issuing country and the Gregorian expiry with it.
- When parsing an MRZ, check every check digit (weights 7-3-1; A=10…Z=35; `<`=0).
- **Copying gate first:** collect a passport or ID image only where a law or a competent public entity requires it (PDPL Art. 28, Implementing Regulation Art. 31), and destroy it when the purpose ends unless a law requires keeping it. Where permitted, the image is personal data, and sensitive (biometric) once processed to identify someone, such as face matching: `../../compliance/data-protection.md`. Handle it with the stricter controls either way.

### GCC IDs (shape only; warn and still accept)

| Country | Shape | Check digit |
|---|---|---|
| UAE Emirates ID | 15 digits, `784` + year + serial + check | Luhn (unofficial) |
| Kuwait Civil ID | 12 digits | mod 11 (unofficial) |
| Bahrain CPR | 9 digits | not public |
| Qatar QID | 11 digits | none known |
| Oman civil number | not documented | not documented |

### Names

- The legal Arabic and English names are **independent official values**: the English one is what the civil register holds and the passport prints, not a transliteration. ICAO lists 16 Latin spellings of محمد; no official Saudi transliteration standard was found.
- **Four parts** in Saudi ID data, first → family in both languages (other documents: keep their own parts):

| Part | Arabic | English |
|---|---|---|
| first | الاسم الأول | First name |
| father | اسم الأب | Father's name |
| grandfather | اسم الجد | Grandfather's name |
| family | اسم العائلة | Family name |

- `بن` / `بنت` (son / daughter of) is usually omitted between parts; keep it only if the document has it. `آل` ("family of") and `ال` belong to the family name: keep them attached to it, whole.
- `عبدالله` and `عبد الله` both occur; the convention is **not publicly documented**.
- Honorifics and titles (الأمير، الشيخ، د.، م.) are not name parts; use a separate optional title field.
- **Search and dedupe:** fold `أ إ آ ٱ` → `ا`, `ة` → `ه`, `ى ئ ی` → `ي`, `ؤ` → `و`, `ک` → `ك`, strip spaces, tatweel and diacritics. (Plates use their own fold onto ى: `../license-plates.md`.) Store the folded key separately; the name stays as typed.
- When the English field is empty, an app may offer a transliterated Latin name labelled as a suggestion to match against the passport, submitted only once the user confirms it. On identity-grade forms the user types it. Store a user-supplied transliteration with its source (`user`), separate from an official name (`document` or `issuer`); never present it as the official name.

### Gender and nationality

- Gender: `"male" | "female"`, labels ذكر / Male, أنثى / Female (ICAO `M`/`F`; no gov.sa form specification was found). Prefer gender-neutral copy over asking for gender to fix grammar.
- Nationality: ISO 3166-1 alpha-2, with labels (GASTAT names, curated gendered adjectives) from `lists.md`, not `Intl.DisplayNames`. Order: Saudi first, then GCC, then the rest by collation. It is sensitive when it reveals ethnic origin (`../../compliance/data-protection.md`).
- Gender is self-declared, not inferred from the name; say so where it helps («لا نستنتجه من اسمك»). A professional's displayed role (مدرب / مدربة) is a separate field from whom they serve (رجال / نساء / مجموعات مختلطة).
- Display people by first name plus family name («فيصل الحربي»), not an initial.

## Check before delivering

- [ ] Luhn is called de facto, and a Luhn failure leaves an override.
- [ ] Visitors and GCC citizens have a path past the 1/2-prefix check.
- [ ] Passports are checked only against `^[A-Z0-9]{1,9}$`.
- [ ] Legal names follow the document's structure (four bilingual parts only where the issuer requires them; mononyms accepted), with `بن` only where the document has it and `آل` kept.
- [ ] Transliterations are stored as user-supplied, not official.
- [ ] No ID or passport copy is collected without a law or authority request.
- [ ] IDs are strings, masked in lists.

## Sources

Re-check the SAMA appendix and any new NIC guidance before tightening validation. A valid shape is self-asserted; only Yakeen/Nafath or Absher, server-side, verifies identity.

- SAMA Account Opening Rules, Appendix C: https://rulebook.sama.gov.sa/en/node/2420
- Community Luhn validator (unofficial): https://github.com/alhazmy13/Saudi-ID-Validator
- ICAO Doc 9303 Parts 3 and 4 (names, MRZ; Part 4 4.2.3.1(f), no secondary identifier): https://www.icao.int/sites/default/files/publications/DocSeries/9303_p4_cons_en.pdf ; PDPL Art. 28 and Implementing Regulation Art. 31: `../../compliance/data-protection.md`; GASTAT National Code of Countries and Nationalities (2017).
- Secondary-only: the border number's 3/4 first digit; the four-part name convention as a general rule. Full record: `research/sources-and-research.md`.
