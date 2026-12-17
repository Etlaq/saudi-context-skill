# Forms: validation, dynamic inputs and UX

Use the same parser for typed and pasted values. Start with the shared rules below, then
check the [individual field format](forms-and-fields.md).

## Defaults

- Run the shared normalization contract below before every pattern check in
  `references/localization/fields/` and `references/localization/license-plates.md`.
- Keep `maxLength` unset on pasted fields (phones, IDs, IBANs) and keep prefixes (`+966`, `SA`)
  editable.
- Validate on blur and submit; hold partial-input errors until blur.

## Core knowledge

### Shared input and validation contract

`\d` means ASCII `0-9` (use `[0-9]` where `\d` is Unicode-aware like Python/.NET). In Python use
`re.fullmatch` or `\A...\Z` (`$` matches before trailing newline).

- **Null/empty:** `null`, `undefined`, `None` coerce to `""` and return `*.required` (or `""`).
- **Raw bidi-override rejection first:** check unnormalized input for `U+202A–U+202E` **before**
  stripping marks, whitespace, dashes or leading labels (otherwise `^[^0-9+]*` strips a leading
  `U+202E` and hides spoofing). Any match fails immediately with `*.format` (`id.format`,
  `phone.format` with `state: "invalid"`, `vat.format`, `unn.format`, `iban.format`,
  `amount.format`, `plate.format`, `plate.digits_format`).
- **Presentation bidi marks stripped:** `U+200E` (LRM), `U+200F` (RLM), `U+061C` (ALM),
  `U+2066–U+2069` (LRI, RLI, FSI, PDI).
- **Explicit 26-codepoint whitespace set:** do not rely on `\s`, `.strip()` or `.trim()` (Python
  and JS disagree on `U+0085`, `U+FEFF`, `U+001C–U+001F`). Strip/tokenize only: `U+0009–U+000D`,
  `U+0020`, `U+0085`, `U+00A0`, `U+1680`, `U+2000–U+200A`, `U+2028`, `U+2029`, `U+202F`,
  `U+205F`, `U+3000`, `U+FEFF`. `U+001C–U+001F` and `U+200B` are **not** whitespace and fail shape.
- **Permitted dashes:** strip `-` (`U+002D`), `U+2010–U+2015` and `U+2212` where dashes are
  accepted (IDs, phones, VAT, UNN, IBAN, plates).
- **Digit normalization:** map Arabic-Indic (`U+0660–U+0669`) and Persian (`U+06F0–U+06F9`) to
  ASCII `0–9` before pattern checks.
- **Unicode code-point lengths:** count code points (`len(s)` in Python, `Array.from(s).length` in
  JS), not UTF-16 units, so astral digits like `U+1D7CF` count as 1 char and fail `[0-9]`.
- **Structured return schema:** `{ ok, error_key, ...domain_fields }` (`value`, `kind`, `luhn_ok`,
  `state`, `e164`, `vat_group`, `bank_code`/`bank_ar`/`bank_en`, `halalas`,
  `latin`/`arabic`/`digits`/`number`/`canonical`/`suggestion`) using dot-separated keys
  (`*.required`, `*.format`, `*.length`, `*.country`, `*.checksum`).

### Dynamic inputs

- **Three states:** *partial* (`+`, `0`, `00`, `9`, `96`, `05`), *complete*, and *invalid* (`95…`
  mobile, foreign code, too many digits). Hold partial errors until blur.
- **Keep user's style while typing** (`+966 5X XXX XXXX` vs `05X XXX XXXX`), group digits live,
  switch to product display form on blur. Format on blur only for amounts, email and names (or if
  caret mapping fails; Backspace over an inserted space deletes the digit behind it).
- **Keep every character:** no `maxLength` (it clips pastes like `+966 50 123 4567`). When input is complete,
  live validation and the plain normalizer must agree. Keep `SA` / `+966` prefixes editable.
- **Detect instead of asking:** citizen/resident from ID digit 1 (`مواطن / Citizen` vs
  `مقيم / Resident`), landline/mobile, bank from IBAN, Hijri/Gregorian from 4-digit year (preview
  equivalent), region from city, postal + additional from one paste.
- **Ask late:** ID/Iqama only at the step needing it (e.g. first payout), verified via issuer;
  phone OTP at login is already phone verification
  (`references/localization/digital-product-launch.md`).
- **Dedupe & mixed names:** parse legacy phones with known country context and compare full E.164 values. Saudi `+966501234567` and UAE `+971501234567` share a suffix. Resolve unknown country codes before matching and require independent identity evidence before merging. Never merge accounts from phone matches alone, since numbers can be shared or reassigned. Store
  official Arabic/English place names separately («… · Irqah» breaks bidi). User-created items
  require one language, other optional.

### State and copy inventory per screen

Trace the task through the states it can actually reach. A read-only timetable can be
loading, empty, stale or offline. It has no submission error. A booking can lose a slot
during review or a connection after submission. Those need different replies.

- For each relevant state, say what the person sees, what they can still do and what they
  would have to enter again. Keep safe input through validation, permission denial and
  service interruption. Offer retry only when it is safe. Check [pending outcomes](arabic-ui.md#pending-results-and-language-changes)
  and [payment confirmation](../business/sales-ecommerce.md).
- Write the labels, hints, policy, errors, confirmation and help the task calls for in each
  supported language. A clear label can stand alone. See [register](../language/dialects.md)
  and [screen copy](../language/copywriting.md#write-for-the-space-and-the-action).

### Wiring

- **Validators return message keys** such as `"id.checksum"`. The UI looks up a localized
  explanation so users never see programming types. Use `z.input` for the entered value and
  `z.output` for the stored value.
- **Lists** (`references/localization/fields/lists.md`): store `id`, derive label; comboboxes index
  both labels + spelling variants (`Jazan/Jizan`, `Asir/Aseer`, `Makkah/Mecca`, `Madinah/Medina`,
  `Al-Jawf/Al-Jouf`, `Qassim/Qaseem`); sort with `Intl.Collator(lang)`.
- **Identifiers are strings** (no grouping/arithmetic; only IBAN in 4s and phones group for
  display). Masking: last 4 chars, preserving spacing (`references/compliance/data-protection.md`).

## Sources

[Sources for this guide](../citations/localization/forms-validation-and-ux.md)
