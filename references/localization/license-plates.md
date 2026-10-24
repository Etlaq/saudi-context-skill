# Saudi license plates

Read, display, search and store Saudi vehicle plates for registration, parking, rental, insurance and fleet workflows.

## Defaults

- **Store `plate_type`, `plate_letters` (the printed Latin row, upper case) and `plate_number` (an integer); derive everything else.** Dedup and search on type + Latin letters + unpadded number, e.g. `private:JBA-3690`.
- **One letters field, typed in Arabic or Latin, plus one digits field.** Derive and show the other script live.
- **Every conversion reverses the letter sequence** as well as mapping each letter (see below).
- **Always ask for the plate type** on a registration form: it is part of the plate's legal identity and changes the rules.
- **Display through a formatter that preserves internal order**; concatenated parts reorder under bidi. Draw the plate graphic `dir="ltr"`: a real plate looks the same in either page direction.
- **The client checks format only.** Whether a plate is registered needs an Absher, Elm or other provider integration on a backend.

## Decision guide

- **Registration or vehicle form:** type (a select), letters (one script), digits (1–4), each error on its own field. Default the type to `private` only in private-car-only products.
- **Search or quick lookup:** one field, parsed and normalized, querying the canonical Latin form or the type-prefixed key.
- **URLs:** use the canonical Latin form (`JBA-3690`).
- **Dedup across plate types:** only if your domain says numbers are unique across types; no source says so.
- **Make, model, colour:** only if needed. Istimara serial or owner ID: only with a lawful need (`../compliance/data-protection.md`).

## Core knowledge

### The 17 letters

A current plate has 3 letters from a fixed set of 17, each with exactly one Latin twin. Implement the mapping exactly as the table gives it:

| Arabic | ا | ب | ح | د | ر | س | ص | ط | ع | ق | ك | ل | م | ن | ه | و | ى |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Latin** | A | B | J | D | R | S | X | T | E | G | K | L | Z | N | H | U | V |

- **Secondary-only:** no official MoI, Moroor or Absher letter table was found. The table rests on six or more independent secondary sources plus photographs of real plates.
- Not phonetic: ح→J, ص→X, م→Z, ع→E, ق→G. No official rationale was found.
- **Not used on plates:** Arabic ت ث ج خ ذ ز ش ض ظ غ ف (each differs from a kept letter only by dots); Latin C F I M O P Q W Y.
- Variants fold onto the base letter: أ إ آ → ا; ة ھ → ه; ي ئ ی → ى. Store the base letter; display ه as هـ so it isn't misread as ٥.
- Reject an unused letter with a suggestion (ج → ح (J), M → Z (م)); never map it silently.

### Reversed reading order

Digits sit left, letters right; Arabic row on top, Latin below, **each Arabic letter directly above its Latin twin**. So the Arabic row read right to left and the Latin row read left to right are reverse sequences:

| Arabic, reading order (R→L) | Printed Latin row (L→R) | Wrong (per-letter map, no reversal) |
|---|---|---|
| ا ب ح | **JBA** | ABJ |
| ص و ل | **LUX** | XUL |

A per-letter map without the reversal yields a different, valid-looking plate. Nine photographed plates and one rendering confirm the order. People and ALPR cameras read the Latin row left to right as a word (the basis of the 2009 ban on combinations like "BAD"), so the printed row is canonical.

### Digits and formats

- 1 to 4 digits: Arabic-Indic ٠-٩ on the Arabic row, 0-9 on the Latin row, same left-to-right order. Standard plates are zero-padded to 4 (`0528`); since 2009 the padding may be omitted. `0528` and `528` are the same number; no plate numbered 0 is known.
- Show digits as entered by default: a short personalised plate and a padded one look alike.
- Motorcycles: 1–2 letters, Arabic-only on the road; derive a Latin form anyway for storage.
- 1996–2007 plates (Arabic-only, 3 letters, 3 digits) are still valid; pre-1996 numeric plates are not supported.
- GCC mappings differ (Oman's H is Saudi J): source each country's table separately.

### Plate types

From the Traffic Law Executive Regulations, art. 7/1 (primary): private; private transport (light, heavy); private bus; public transport; public bus; taxi; diplomatic, consular and international bodies; temporary; public works; export; motorcycle; historical. Art. 8/1/2 requires the plate to match the registration type, and art. 8/8 lets a plate move between vehicles only within the same type. Strip colours (secondary): white private, blue private transport, yellow public transport and taxi, green diplomatic, grey export or temporary (**sources disagree** on grey). Other colours are unsourced.

### Form behaviour

- A two-button toggle (`role="group"`, `aria-pressed`) `عربي | English` sets the script; the first letter typed also selects it, and the field's `dir` and `lang` follow.
- The derived script shows under the field, linked by `aria-describedby`. Toggling converts the letters already typed, with the reversal.
- Mixed scripts (`ا B ح`) are rejected. Digits typed in the letters field get a "digits go in the digits field" message. Pasting a whole plate into either field fills both.
- The digits field takes `inputmode="numeric"` (`inputMode="numeric"` in JSX) and accepts ٠-٩, ۰-۹ and 0-9; the schema normalizes, not the input.
- One letters field, not three boxes: boxes break paste, are announced unlabelled, and in an RTL page a user copying `JBA` types J into the rightmost box, giving a different plate.
- Write plate messages in formal MSA; review per `../language/dialects.md`.

## Check before delivering

Test in a browser under `<html lang="ar" dir="rtl">` and `<html lang="en" dir="ltr">`, at 390 px and desktop.

- [ ] Conversion reverses the sequence (ا ب ح → `JBA`, not "ABJ"): `ابح` derives `JBA`; `jba` derives ا ب ح with ا rightmost; toggling converts both ways.
- [ ] Latin letters come from the table, not a phonetic transliteration: م is Z and ق is G, never M or Q.
- [ ] Unused letters get a suggestion (ج→ح, ز→ر); variants store as the base letter. `أبة` → `HBA` and `إبي` → `VBA` are accepted; `ابج` suggests ح (J); `ABM` suggests Z (م); `اB` is a mixed-script error.
- [ ] Digits `٣٦٩٠`, `۳۶۹۰` and `3690` are accepted; `12345` and `0000` are rejected.
- [ ] The form has one letters field in one script and never asks for both scripts. Pasting `0528 LUX` or `ص و ل ٠٥٢٨` fills both fields with the same plate.
- [ ] The preview keeps digits left and letters right in both directions, each Arabic letter above its Latin twin, and stays unmirrored.
- [ ] Plate strings come from the formatter: a formatted plate mid-sentence in RTL and LTR text keeps its internal order, and copying it into the search box finds the same record.
- [ ] Screen reader: label, hint, derived script and error are announced; the preview is one image with a text label.

## Sources

Check whether MoI, Moroor or SASO/GSO now publish a letter table or strip colours; if so, use it and settle the grey-strip disagreement. Accessed 2026-10-19.

- Traffic Law Executive Regulations (English text), source of the plate types: https://qanoniah.com/en/File/GR3BwpVm2vnpNQmL1AgM0bXra-The-Executive-Regulations-of-the-Traffic-Law
- Wikipedia, Vehicle registration plates of Saudi Arabia: https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Saudi_Arabia
- Wikimedia Commons photographs: https://commons.wikimedia.org/wiki/Category:License_plates_of_Saudi_Arabia
- NAUSS ALPR paper (27 OCR classes = 10 digits + 17 letters): https://journals.nauss.edu.sa/index.php/JISCR/article/view/3687
- Secondary sources only for the letter table; not searched: SASO/GSO plate standards, the Bureau of Experts copy of the regulations. Full table of 26 sources, evidence and disagreements: `research/sources-and-research.md`.
