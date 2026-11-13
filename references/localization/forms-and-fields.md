# Forms and fields

Collecting, validating, storing and displaying Saudi form data. Field formats: `fields/`.

## Defaults

1. **Ask for each value once, in one script**, whichever the user prefers, unless it has two independent official values: mainly a person's legal Arabic and English names where the document or issuer holds both (`references/localization/fields/identity.md`).
2. **Derive the other language** wherever an official list or mapping exists: a city id gives both `الرياض` and `Riyadh`; an IBAN's bank code gives the bank name; a Hijri date gives its Gregorian equivalent; a plate's Arabic letters give its Latin row.
3. **One canonical stored form per field:** Western digits, no separators, upper case, E.164 phones, ISO codes, amounts in integer halalas (unit prices at their own scale: `references/localization/fields/business-and-money.md`), Gregorian `YYYY-MM-DD` date keys. Store ids and derive labels at render time.
4. **Free text stays as typed.** Street names, job titles and display names are stored with their script and shown as typed in both UIs, untranslated and untransliterated.
5. **Validation proves shape only.** Identity, account ownership and registration are confirmed by the issuer (Absher, Yakeen/Nafath, SPL, the bank, ZATCA) through a backend; a check-digit-valid ID or mod-97-valid IBAN is still unconfirmed.
6. **Where no public format exists, accept a trimmed string and say so.** The "**not publicly documented**" list below is part of the contract; add no invented format to it.
7. **Accept common input formats.** A phone may arrive as `05…`, `5…`, `966…`, `+966…`, `00966…` or a mix (`+966 05…`), with Arabic-Indic digits, spaces, dashes or a pasted label. Normalize all of them to one stored form.
8. **Collect only what the flow needs**, mask identifiers outside the owner's own screens, and keep them out of URLs, logs, analytics and browser storage. Paths and query strings carry record ids, never ID, IBAN, phone or health values.

## Decision guide

Ask the user when:

- the flow is identity-grade (KYC, contracts, HR, insurance, travel): ask for the right ID kind, and the name in the structure and scripts the document or the issuer's API holds;
- the audience includes visitors, pilgrims or GCC citizens: they need a passport or border-number path, not a citizen/resident ID check;
- a field has no public format (GOSI, Qiwa, Ejar, MRN, policy numbers): confirm what the users' documents actually show;
- the app could call an issuer (SPL, Yakeen, a bank) from a backend: then a short address or an ID can fill the rest server-side;
- the digit system, calendar (Gregorian, Hijri or both) or riyal renderer isn't set (`references/localization/arabic-ui.md`, `references/core/calendar-time.md`);
- the product accepts B2B invoices: it needs the full structured National Address and the buyer's VAT number (`references/compliance/tax-einvoicing.md`);
- the product handles vehicles (`references/localization/license-plates.md`).

Choose how each field stores its language values:
- **Single-language:** one value, the same in both UIs (digits, Latin codes, or free text in its typed script).
- **Derived:** one stored id or value; the other language is computed.
- **Truly bilingual:** two independent official values, both entered. Only legal names, and only where the document or issuer has both.

## Core knowledge

Apply each pattern here and in `fields/` after its field-specific normalization. Remove permitted separators and presentation marks; reject bidi embeddings and overrides U+202A–U+202E in identifiers. `\d` means ASCII 0-9: use `[0-9]` where the engine's `\d` is Unicode-aware (Python, .NET). In Python, `$` also matches before a trailing newline: use `re.fullmatch` or `\Z`.

### Decision table

| Field | Kind | Stored as | Validate offline | Detail |
|---|---|---|---|---|
| National ID / Iqama | Single | 10 digits, `1…` / `2…` | `^[12]\d{9}$` + Luhn (**de facto**) | `references/localization/fields/identity.md` |
| Visitor / border number | Single | 10 digits | `^\d{10}$`; first digit is a hint only | `references/localization/fields/identity.md` |
| Passport | Single | `A-Z0-9`, up to 9 | ICAO MRZ check digits if parsing an MRZ | `references/localization/fields/identity.md` |
| Legal name | **Truly bilingual** where the document has both scripts; otherwise single | Saudi ID data: `{ar:{4 parts}, en:{4 parts}}`; other documents: their own parts (a mononym is valid) | letters per script, up to 50 per part | `references/localization/fields/identity.md` |
| Display name | Single | `{text, script}` | up to 100 | `references/localization/fields/identity.md` |
| Gender, nationality | Derived | `male`/`female`; ISO alpha-2 | enum | `references/localization/fields/identity.md` |
| Mobile | Single | E.164 `+9665XXXXXXXX` | `5` + 8 digits | `references/localization/fields/contact-and-address.md` |
| Landline, toll-free, unified | Single | E.164 or national | per range | `references/localization/fields/contact-and-address.md` |
| National Address | Mixed | components; city and district ids | per component | `references/localization/fields/contact-and-address.md` |
| CR / Unified National Number | Single | 10 digits (`7…` for UNN; UNN length **inferred**) | shape only, no checksum | `references/localization/fields/business-and-money.md` |
| VAT number | Single | 15 digits | `^3\d{13}3$` | `references/localization/fields/business-and-money.md` |
| IBAN | Single, bank name derived | `SA` + 2 check digits + 20 (2 bank + 18 account) | ISO 13616 mod-97 | `references/localization/fields/business-and-money.md` |
| Amount, salary | Single | integer halalas | at most 2 decimals | `references/localization/fields/business-and-money.md` |
| Unit price, quantity | Single | decimal at its own scale | more than 2 decimals allowed (ZATCA) | `references/localization/fields/business-and-money.md` |
| Calendar date | Derived | Gregorian key (+ Hijri parts if the document is Hijri) | real date, with one pinned converter/table or conversion service shared by frontend and backend | `references/core/calendar-time.md` |
| Vehicle plate | Derived | type + Latin letters + number | 17-letter set, reversed order | `references/localization/license-plates.md` |
| VIN, Istimara, licence, insurance | Single | VIN upper case; other identifiers as the issuer prints them | VIN shape; check digit warns only | `references/localization/fields/sector-records.md` |
| Health, education, real estate, employment ids | Single | trimmed string | mostly length only | `references/localization/fields/sector-records.md` |

### Check digits: what is verified

| Algorithm | Field | Status |
|---|---|---|
| Luhn mod 10 | National ID / Iqama | **De facto, not official.** SAMA confirms a verification digit exists; the National Information Center does not publish the formula. A failure shows a calm "check the digits" message; the user can confirm the number as typed and continue, and the record is flagged for issuer verification (**product default**). |
| ICAO 9303 7-3-1 | Passport MRZ | Official |
| ISO 13616 mod 97 | IBAN | Official |
| 49 CFR 565 / EU 2021/535 mod 11 | VIN position 9 | Official for North America and for EU new M, N, O types from 6 July 2022; not for every market or older vehicle. Warn and still accept |
| mod 11 / Luhn | Kuwait Civil ID / Emirates ID | Unofficial; warn and still accept |

### Not publicly documented: accept as free text

The Saudi ID check-digit formula (officially); whether Luhn holds for visitor and pilgrim numbers; the border number's first digit (3/5 vs 3/4); a Saudi passport number pattern; Bahrain CPR check digit; Oman civil number length; the SPL short-address letter table; a free bilingual SPL city and district list; any check digit for CR, UNN or VAT; an official IBAN bank-code list (digital banks have none known); GOSI and Qiwa number formats; Istimara sequence length (9 vs 10); whether the driving licence number equals the ID; insurance policy, MRN, member-ID, SCFHS, Ejar, REGA property, FAL and ad-licence formats; Seha sick-leave code length; MOE school grade bands; ETEC score scales; an official Saudi transliteration standard; official Arabic nationality adjectives.

### Input attributes

| Field | `dir` | `inputMode` | Other |
|---|---|---|---|
| ID, Iqama, CR, VAT, postal, building, additional number | `ltr` | `numeric` | `type="text"` (`number` drops leading zeros and rejects Arabic-Indic digits); no `maxLength`, so pasted spaces fit; `autoComplete="off"` for IDs |
| Mobile | `ltr` | `tel` | `type="tel"`, `autoComplete="tel"`; placeholder an example such as `05X XXX XXXX`, not a required format |
| Email | `ltr` | `email` | `type="email"`, `autoComplete="email"` |
| IBAN, VIN, passport, short address | `ltr` | `text` | `autoCapitalize="characters"`, `spellCheck={false}` |
| Amount | `ltr` | `decimal` | `type="text"` |
| OTP | `ltr` | `numeric` | `autoComplete="one-time-code"` |
| Arabic name parts | `rtl` | `text` | `lang="ar"` |
| English name parts | `ltr` | `text` | `lang="en"`, `autoCapitalize="words"` |
| Street or district free text | `auto` | `text` | the user's script decides direction |

Labels stay in the UI language; only the input's direction changes. Aligning an `ltr` input in an RTL page: `references/localization/arabic-ui.md`.

### Dynamic inputs

Adapt fields as the user types (plates: `references/localization/license-plates.md`).

- **Three states:** *partial* (a valid start such as `+`, `0`, `00`, `9`, `96` or `05`), *complete*, and *invalid* (can no longer become valid, e.g. `95…` for a mobile, a foreign country code, too many digits). Hold any error for a partial value until blur.
- **Keep the user's style while typing** (`+966 5X XXX XXXX` stays international, `05X XXX XXXX` stays local), group digits as they type, and switch to the product's display form on blur.
- **Caret-safe formatting:** map the caret by counting significant characters, and make Backspace over an inserted space delete the digit behind it. If that isn't reliable, format on blur only.
- **Keep every character:** leave `maxLength` unset (it cuts pastes like `+966 50 123 4567` before your handler runs); extra characters make the field invalid.
- **Detect and show next to the input instead of asking:** citizen vs resident from the first ID digit ("مواطن / Citizen" or "مقيم / Resident"), landline vs mobile, the bank name from the IBAN, Hijri vs Gregorian from a 4-digit year (the other calendar's equivalent shown as a preview), region from city, postal code + additional number split from one paste.
- **Format on blur only** where live grouping fights the caret or the user: amounts, email, names.
- The live value of a complete input equals the plain normalizer's output, so the server-side schema stays the source of truth.
- **Prefixes stay editable:** a prefilled `SA` (IBAN) or `+966` must be deletable and retypable; a locked prefix blocks pasting the full value.
- **Ask late:** request an ID or Iqama only at the step that needs it (for example the first payout) and verify through the issuer's channel; verify a phone when it starts to matter. Where the phone is the login (the consumer default, `references/localization/digital-product-launch.md`), the login OTP is that verification; don't add a second one.
- **Dedupe on the canonical form:** store phones as E.164 from day one. Data that already mixes `+966`, `966` and `05` forms can be matched on the last nine digits during clean-up.
- **Place names:** store the official Arabic and English names from the source list as separate fields; a single mixed string («… · Irqah») breaks direction.
- **User-created content** (a group, a programme, a listing): require a name in either language and make the other optional.

### State and copy inventory per screen

Specify every screen's states and copy, not only its happy path. Per screen, list:

- **States:** empty, loading, success, validation error, service error, permission denied, offline or interrupted, and retry. Success needs backend or provider confirmation (`references/localization/arabic-ui.md`, Honest states; `references/business/sales-ecommerce.md`, Payment states).
- **Copy:** page title, one-line explanation, the CTA, field labels and hints, validation messages, the empty-state line, the confirmation, the support route and any policy copy that needs review. Write both UI languages where the product is bilingual.
- Register: `references/language/dialects.md`; ready error and state lines: `references/language/copywriting.md`.

### Wiring

- **Validators return message keys** (`"id.checksum"`); the UI looks up the text for the current language, so one validator serves both languages and switching doesn't re-validate. Write the messages in the brand voice; a validation library's generic Arabic locale names programming types.
- **Validate on blur and on submit.** `z.input` is what inputs hold; `z.output` is what you store.
- **Lists** (`references/localization/fields/lists.md`): store the `id`; derive the label for the current UI language. In a combobox, set `value = id` and index both labels plus known spelling variants (Jazan/Jizan, Asir/Aseer, Makkah/Mecca, Madinah/Medina, Al-Jawf/Al-Jouf, Qassim/Qaseem). Sort by `Intl.Collator(lang)`. Starter lists to maintain in your own code: regions (ISO 3166-2:SA), cities (curated, not exhaustive), banks (unofficial codes), nationalities (GASTAT names, curated adjectives), genders, ZATCA buyer ID schemes (`references/compliance/tax-einvoicing.md`), NPHIES patient ID types, university grades.
- **Identifiers are strings**: no grouping, no arithmetic. Only IBANs (groups of four) and phones have a display grouping.
- **Masking:** show the last four characters, preserving spacing; per-class rules and worked examples in `references/compliance/data-protection.md`.

## Check before delivering

- [ ] Legal names follow the document's structure; a second script is required only where the document or issuer API has it; a user-confirmed transliteration is stored as such, not as the official name.
- [ ] Amounts are 2-decimal; unit prices and quantities keep ZATCA's precision.
- [ ] Hijri conversion uses one pinned converter/table or service on frontend and backend, with matching bounds.
- [ ] List fields store ids, not labels; digits, bidi marks and spaces are normalized before validating.
- [ ] Luhn on an ID is presented as **de facto**, and a failure leaves an override path.
- [ ] CR, VAT, GOSI, Qiwa, Ejar and policy numbers carry only published formats and check digits.
- [ ] A valid shape is reported as shape only, not as verified identity, account ownership or registration.
- [ ] Identifiers use `type="text"`, not `type="number"`; IDs and VAT numbers stay ungrouped.
- [ ] Phone input accepts 05…, 5…, 966…, +966… and 00966…, with no forced format ("must start with 05"); while typing, valid prefixes show no error, no `maxLength` cuts pastes, and live reformatting keeps the caret in place.
- [ ] Identifiers stay out of URLs, analytics events, error reports and `localStorage`.
- [ ] Each screen specifies its states (empty through retry) and copy inventory (title through support route), in both UI languages where bilingual.

## Sources

Citations: `references/citations/localization/forms-and-fields.md`. Open only to verify or cite a claim.
