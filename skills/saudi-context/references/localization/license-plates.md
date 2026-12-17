# Saudi license plates

Reading, displaying, searching and storing Saudi vehicle plates across registration, parking,
rental, insurance and fleet products.

## Defaults

- **Store `plate_type`, `plate_letters` (printed Latin row, uppercase), `plate_number` (integer)
  and `plate_digits` (entered digits for display); derive everything else.** Dedup/search on
  `type:LATIN-number`, e.g. `private:JBA-3690`.
- **Use one field for letters and one for digits.** Accept Arabic or Latin letters and show
  the other script as the user types. Each conversion **reverses the letter sequence** and maps each letter.
- **Ask for `plate_type`** on registration forms; it is part of legal identity and changes rules.
- **Display via a formatter that preserves internal order** (concatenated parts reorder in bidi);
  draw the plate graphic `dir="ltr"`.
- **The client can check format only.** To confirm registration, the backend needs an Absher/Elm integration.

## Decision guide

- **Registration/vehicle form:** type select, letters (one script), digits (1–4), per-field errors.
  Default `private` only in private-car-only products.
- **Search/lookup:** parse one search field. Use the type plus canonical plate internally and an opaque record ID in URLs, as in [forms and fields](forms-and-fields.md#defaults). Dedup
  across plate types only if your domain guarantees uniqueness (no source confirms it).
- **Make, model, colour, Istimara serial, owner ID:** collect only with a lawful basis
  (`references/compliance/data-protection.md`).

## Core knowledge

### The 17 letters and reversed reading order

A standard modern car plate has 3 letters from a fixed 17-letter set (**secondary-only**: 6+ secondary sources
and real-plate photos; no official MoI/Moroor/Absher table found; mapping is non-phonetic):

| Arabic | ا | ب | ح | د | ر | س | ص | ط | ع | ق | ك | ل | م | ن | ه | و | ى |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Latin** | A | B | J | D | R | S | X | T | E | G | K | L | Z | N | H | U | V |

- **Not used:** Arabic `ت ث ج خ ذ ز ش ض ظ غ ف`; Latin `C F I M O P Q W Y`. Reject with a
  suggestion (`ج → ح (J)`, `M → Z (م)`); never map silently.
- **Variants fold to base:** `أ إ آ → ا`; `ة ھ → ه`; `ي ئ ی → ى`; `ک → ك`. Store base; display
  `ه` as `هـ` so it isn't misread as `٥`.
- **Reversed order:** digits sit left, letters right; Arabic row on top, Latin below, **each
  Arabic letter directly above its Latin twin**. So R→L Arabic `ا ب ح` prints L→R as **`JBA`** (not
  `ABJ`), and `ص و ل` prints **`LUX`** (not `XUL`). Confirmed by 9 photos and 1 rendering; ALPR
  and people read Latin L→R (basis of the 2009 ban on words like `BAD`), making Latin canonical.

### Digits, formats and plate types

- **Digits (1–4):** `٠-٩` on Arabic row, `0-9` on Latin row, same L→R order. Standard plates
  zero-pad to 4 (`0528`); since 2009 padding may be omitted (`0528` and `528` are the same plate;
  no plate `0` known). Show digits as entered.
- **Legacy & motorcycles:** motorcycles have 1–2 letters (Arabic-only on road; derive Latin for
  storage). 1996–2007 plates (Arabic-only, 3 letters, 3 digits) may appear in records (**secondary-only**, **verify** current registration with Moroor); pre-1996 numeric
  plates unsupported. GCC mappings differ (Oman `H` = Saudi `J`).
- **Plate types (MOI Traffic Law Art. 7 and implementing regulation):** private, private transport
  (light/heavy), private bus, public transport, public bus, taxi, diplomatic/consular/international,
  temporary, public works, export, motorcycle, historical. Absher’s online plate-transfer service requires matching registration types and accepts private or private-transport plates. Check current eligibility (**verify**). Strip colours (**secondary-only**): white
  private, blue private transport, yellow public transport/taxi, green diplomatic, grey
  export/temporary (**sources disagree** on grey).

### Form behaviour

- Two-button toggle (`role="group"`, `aria-pressed`) `عربي | English` sets script; first typed
  letter also selects it, updating `dir` and `lang`. Show derived script under field via
  `aria-describedby`; toggling converts and reverses already-typed letters.
- One text input for all letters (never 3 single-letter boxes, which break paste, screen readers
  and RTL order). Reject mixed scripts (`ا B ح`) and digits in letters; pasting a whole plate fills
  both fields. Digits input: `inputMode="numeric"`, accepts `٠-٩`, `۰-۹`, `0-9` (schema normalises).
- Formal MSA error copy (`references/language/dialects.md`). Test in browser under `dir="rtl"` and
  `dir="ltr"` at 390 px and desktop: mid-sentence formatted plates keep order, copy-paste finds the
  same record, and screen readers announce label, hint, derived script and error.

### Validation and parsing

Apply the shared normalization contract in `references/localization/forms-validation-and-ux.md`:
reject raw `U+202A–U+202E`, strip presentation bidi marks, use the 26-codepoint whitespace set
and permitted dashes, map digits, count code points, match `[0-9]`.

**Unused-letter suggestions:** Arabic `ت/ث→ب(B)`, `ج/خ→ح(J)`, `ذ→د(D)`, `ز→ر(R)`, `ش→س(S)`,
`ض→ص(X)`, `ظ→ط(T)`, `غ→ع(E)`, `ف→ق(G)`. Latin `M→م(Z)`, `Q→ق(G)`; `C,F,I,O,P,W,Y` give
`{ char, arabic: null, latin: null }`.

- **`plate_letters`** -> `{ ok, error_key, latin, arabic, suggestion }`: (1) raw `U+202A–U+202E` ->
  `plate.format`; (2) map digits, strip presentation bidi, shared whitespace, dashes and tatweel
  `ـ` (`U+0640`); (3) empty -> `plate.required`; (4) ASCII `[0-9]` -> `plate.digits_in_letters`;
  (5) outside `[A-Za-z]`/`U+0600–U+06FF` -> `plate.format`; (6) mixed scripts ->
  `plate.mixed_script`; (7) **Latin:** uppercase, check unused set before length (`1–3`) ->
  `plate.unused_letter` / `plate.letters_length`, reverse and map to Arabic; (8) **Arabic:** fold
  variants, scan left-to-right for unused (`plate.unused_letter`) or non-17-set (`plate.format`)
  before length (`1–3`) -> `plate.letters_length`, reverse and map to Latin. Enforce `length`
  by context: `1–2` for motorcycle registration, `3` for other supported types, `1–3` for
  generic search.
- **`plate_digits`** -> `{ ok, error_key, digits, number }`: (1) raw `U+202A–U+202E` ->
  `plate.digits_format`; (2) map digits, strip presentation bidi, whitespace, dashes (keep tatweel);
  (3) empty -> `plate.digits_required`; (4) fails `^[0-9]{1,4}$` -> `plate.digits_format`; (5) value
  `0` -> `plate.digits_zero`; (6) keep entered ASCII padding in `digits` (`"0528"`) and integer in
  `number` (`528`).
- **`parse_plate`** -> `{ ok, error_key, latin, arabic, digits, number, canonical, suggestion }`:
  (1) raw `U+202A–U+202E` -> `plate.format`; (2) normalize; (3) empty -> `plate.required`; (4) match
  `^(?:([0-9]+)([^0-9]+)|([^0-9]+)([0-9]+))$`, else `plate.format`; (5) run `plate_letters` then
  `plate_digits` (letter error wins); (6) `canonical` = `"<LATIN>-<number>"` (`"LUX-528"`).

| Case | Input | Result |
|---|---|---|
| Letters valid | `"ابح"`, `"jba"`, `"\u200fا-ب ح\u200e"` / `"ص و ل"`, `"LUX"` / `"أبة"` / `"إبي"` / `"مق"` / `"هـ"` | `("JBA","ابح")` / `("LUX","صول")` / `("HBA","ابه")` / `("VBA","ابى")` / `("GZ","مق")` / `("H","ه")` |
| Letters invalid | `"ابج"` / `"ززز"` / `"ABM"` / `"ABC"` / `"اB"` / `""` / `"AB1"`,`"اب٣"` / `"ABDJ"` / `"ابء"`,`"AÉ"`,`"\u202eABJ"` | `unused_letter` (`ج→ح/J`, `ز→ر/R`, `M→م/Z`, `C→null`) / `mixed_script` / `required` / `digits_in_letters` / `letters_length` / `format` |
| Digits valid / invalid | `"٣٦٩٠"`,`"۳۶۹۰"`,`"3690"` / `"0528"` / `"7"` // `""` / `"12345"`,`"12a"` / `"0000"`,`"0"` | `("3690",3690)` / `("0528",528)` / `("7",7)` // `digits_required` / `digits_format` / `digits_zero` |
| Whole plate | `"0528 LUX"`,`"ص و ل ٠٥٢٨"`,`"LUX-0528"`,`"lux528"`,`"٠٥٢٨ صول"` // `""` / `"LUX"`,`"0528"`,`"LUX 0528 A"`,`"\u202eABJ 12"` / `"ABM 12"` / `"ABJ 12345"` / `"ABJ 0000"` | `"LUX-528"` // `required` / `format` / `unused_letter` / `digits_format` / `digits_zero` |

## Sources

[Sources for this guide](../citations/localization/license-plates.md)
