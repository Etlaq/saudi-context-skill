# Arabic typography

For text direction, digits and the riyal sign, see [Arabic UI](arabic-ui.md).

## Defaults

- When recommending fonts or CSS, link the licence for each family. Include a coverage check for **both Arabic and Latin** in the delivered build, even if you choose one bilingual family.
- Prefer faces designed together when they fit the brief. Compare the weight and baseline of both scripts in one real line.
- Where licensed, self-host WOFF2. Load the weights you use and keep the supplied subsets intact. Preserve Arabic shaping, marks, punctuation, join controls and presentation forms.
- Check the riyal sign in the actual file. See [Arabic UI](arabic-ui.md) for fallback, spacing, emphasis and tatweel.

## Decision guide

Check the brief for a required brand or government face. For invoices, contracts and forms,
check embedding and shaping. For fully vowelled text (Qur’an, poetry or children’s books),
inspect the marks at the smallest size. Ask about missing requirements only when they affect the choice.

| Need | Choice and terms | Licence | Label |
|---|---|---|---|
| General UI, neutral | IBM Plex Sans Arabic (static 100–700) | [OFL 1.1](https://raw.githubusercontent.com/IBM/plex/master/LICENSE.txt) | **verified** |
| UI, variable weight and width | [Noto Sans Arabic](https://raw.githubusercontent.com/google/fonts/main/ofl/notosansarabic/OFL.txt) (`wght` 100–900, `wdth` 62.5–100) | OFL | **verified** |
| Long reading | [Noto Naskh Arabic](https://raw.githubusercontent.com/google/fonts/main/ofl/notonaskharabic/OFL.txt) (variable `wght`) | OFL | **verified** |
| Display, geometric | [Noto Kufi Arabic](https://raw.githubusercontent.com/google/fonts/main/ofl/notokufiarabic/OFL.txt), [Cairo](https://raw.githubusercontent.com/google/fonts/main/ofl/cairo/OFL.txt) (variable `wght` 200–1000), [Tajawal](https://raw.githubusercontent.com/google/fonts/main/ofl/tajawal/OFL.txt), [Almarai](https://raw.githubusercontent.com/google/fonts/main/ofl/almarai/OFL.txt) | OFL | **verified** |
| Reading comfort, bilingual | [Readex Pro](https://raw.githubusercontent.com/google/fonts/main/ofl/readexpro/OFL.txt) (variable, `HEXP` axis) | OFL | **verified** |
| Thmanyah | Serif Display, Serif Text, Sans | Publisher terms below | **verified** 17 Dec 2026 |
| Native look on Apple devices | `system-ui` or `-apple-system` (SF Arabic) | Apple licence | **secondary-only**; never bundle |
| Dubai font | Free download, bundled in Microsoft 365 | Proprietary EULA | **secondary-only**; read EULA |
| Bahij families | Commercial or personal-use, differs per package | Per package | **secondary-only**; buy licence |

## Core knowledge

### Licences

OFL 1.1 permits PDF and app embedding, self-hosting and modification. Include the copyright notice and
licence with redistributed fonts. Never sell the fonts alone. For modified builds check Reserved
Font Names such as “Plex” and obtain written permission before retaining one.

Cairo, the three Noto families and Readex Pro offer variable files. IBM Plex Sans Arabic,
Tajawal and Almarai ship a separate file per weight in the Google Fonts versions checked.

Thmanyah’s [licence](https://font.thmanyah.com/licenses) (**verified** 17 Dec 2026) permits
personal and commercial design. Web, mobile and software embedding is conditional on a compiled,
packaged or obfuscated product and preventing independent extraction or reuse. The terms bar
file hosting, redistribution and modification. Do not assume ordinary public WOFF2 hosting,
conversion or subsetting is covered. Seek written clarification for an uncertain delivery method
or choose an OFL family. A live site using a face gives no licence to reuse its files.

No dedicated Saudi government typeface was found. The Digital Government Authority's design system
reportedly uses IBM Plex Sans Arabic (**secondary-only**: check `design.dga.gov.sa`).

### Loading and subsetting

- Use the ranges delivered with the exact files you ship. A CSS range makes a face eligible
  for a character. The binary still needs that glyph. On 17 Dec 2026 the Google Fonts
  `latin-ext` ranges for Cairo, IBM Plex Sans Arabic and Noto Sans Arabic included U+20C1.
  None of the nine Regular subsets tested contained it. Keep the [riyal fallback](arabic-ui.md#saudi-riyal-sign).
- The sampled Arabic CSS ranges covered U+0600–06FF and U+200C–200E among others. Western
  digits and basic Latin use the Latin subset in these builds. Check each release.
- Preload only a critical file. If text moves on swap, try `size-adjust`, `ascent-override`,
  `descent-override` and `line-gap-override` on a local fallback face. Compare before and
  after at the first width where a title wraps (**inferred**, verify with the chosen face).

This example assumes one licensed bilingual Regular file. For split files use one rule per
subset under the same family and weight, with that file’s own URL and `unicode-range`.

```css
@font-face {
  font-family: "Plex Arabic";
  src: url("/fonts/ibm-plex-sans-arabic-400.woff2") format("woff2");
  font-weight: 400;
  font-display: swap;
}
@layer base {
  [lang]:lang(ar) { font-family: "Plex Arabic", "IBM Plex Sans", system-ui, sans-serif; }
}
:lang(ar) {
  font-synthesis: none;
  letter-spacing: 0;
}
```

Set `lang="en"` on English passages. Supply the Latin face if needed. Declare the base layer before utilities.

**Verify coverage with the page open.** At each weight, put each sample in a separate span.
Inspect the loaded files in Network and each span under Elements → Computed → Rendered Fonts.

| Sample | What to check |
|---|---|
| `شُحْنَتُكَ،` and `٣` | The intended Arabic face draws the word, marks, comma and Arabic-Indic digit. Look for clipped marks and broken joins. |
| `AZ` and `12` | Check the Latin letters and Western digits separately. Both need an intended face. |
| A real name with accents | Inspect each unfamiliar letter. The tested IBM Plex Sans Arabic Regular files drew `Ł` but fell back for `Ā` (**verified** for this build only). |

Block each subset in turn and reload. Check mixed text for wrapping and clipped buttons, then restore the file.
If you cannot run the build, label coverage **unverified** and give these checks.

### Size, line height and weight

- W3C ALReq (§7.4) states Arabic ascenders and descenders reach further than Latin, so mixed
  scripts need alignment care. It gives no numbers. Start from [UI prose guidance](arabic-ui.md#typography).
  For vowelled text, try 10–20% more line height and check for collisions (**inferred**).
- Arabic often reads smaller than Latin at the same `font-size`. Compare the apparent size of the two scripts
  on a shared baseline before adjusting either face. Avoid weights below 300 for small text: dots and marks thin out (**inferred**).
- Use real weights or a supported variable range to avoid synthetic styles. Cairo's `slnt`
  axis is a slant, not an Arabic italic.

### Identify the face in use

- Separate drawn wordmark, promotional artwork, live title, paragraph and controls. Inspect a
  visible Arabic text run after the intro settles. Compare the computed family, size, weight,
  line height and spacing with the rendered fonts for that node.
- **Verified observations, 17 Dec 2026.** Mnzil’s lead used HT Equilibra A Black. Thmanyah’s
  feed and sampled article used IBM Plex Sans Arabic. The publisher’s [specimen](https://font.thmanyah.com/)
  is a separate design. See [composition by role](interface-design.md) and [font failure tests](rtl-frameworks-and-testing.md).
- For a new identity, start with a readable family. If a second face earns a role, limit it
  to display or masthead, test the actual short line with marks, then the longest translation
  at narrow width. Compare the visual weight of Arabic and Latin at the same baseline.

### Justification, kashida, digits and mixed text

- ALReq (§7.2.5) describes kashida as extending joins; overuse, very long or clustered kashidas
  give uneven colour, and some fonts need curved kashidas. `text-justify` browser support is
  **unverified**; default to `text-align: start`. Keep decorative tatweel (U+0640) out of UI strings.
  Preserve original submissions. Strip it from [search copies](search-and-discovery.md).
- ALReq lists U+0660–0669 for Arabic and U+06F0–06F9 for Persian only. Reject fonts that draw
  Persian forms for Arabic digits (4, 5, 6 differ). Choose digits per [Arabic UI](arabic-ui.md)
  and storage per [business and money](fields/business-and-money.md); verify `tabular-nums` per
  family. Isolate mixed Latin/numbers per [Arabic UI](arabic-ui.md).

### Truncation, overflow and PDF

- `overflow: hidden` with tight line height clips dots/marks: add block padding.
  `-webkit-line-clamp` can clip descenders (**inferred**: test long words).
- **inferred**: ellipsis must land at line-end (left in RTL); avoid cutting mid-word into a
  misleading form. Never truncate amounts, dates or IDs.
- Embed fonts in PDFs. **general knowledge, unverified here**: PDF engines need Arabic shaping
  (e.g. HarfBuzz); old engines print detached/reversed letters. OFL allows embedding; read
  Dubai/Bahij EULAs first. For a riyal sign, embed a face with U+20C1 or use the approved SVG.
- Check copy, paste, search and tashkeel anchors in PDF output (**unverified**: presentation-form
  glyphs may paste unjoined). E-invoice PDF/A-3: [tax and e-invoicing](../compliance/tax-einvoicing.md).

### Common failures and verification

- Check `font-synthesis: none` and zero Arabic tracking after utilities apply. Test join controls U+200C/U+200D, the riyal fallback and the shapes of digits and ي/ك.
- Check embedded PDF fonts. Copy a sentence back out and inspect the joins.

## Sources

[Sources for this guide](../citations/localization/arabic-typography.md)
