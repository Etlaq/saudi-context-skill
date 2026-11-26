# Arabic typography

Choosing, licensing, loading and setting Arabic fonts for web, app and print. Direction, bidi,
digits and the riyal renderer stay in [Arabic UI](arabic-ui.md).

## Defaults

- **Pick a family by licence first.** OFL families are safe to self-host, embed in PDFs and bundle
  in apps. Proprietary families need their licence read before any web or app use.
- **Use one Arabic family with a matching Latin face** so mixed lines share baseline and weight.
  Prefer a pair designed together (IBM Plex Sans Arabic with IBM Plex Sans, Noto Sans Arabic with
  Noto Sans).
- **Self-host WOFF2 with `unicode-range`.** Load only the weights you render.
- **Keep the whole Arabic range.** Don't hand-trim the Arabic subset: tashkeel, Arabic punctuation,
  ZWNJ/ZWJ and presentation forms must stay.
- **Never trust a webfont for the riyal sign.** Rendering options: [Arabic UI](arabic-ui.md).
- **Test line-height with real marks and descenders**, not Latin filler. Numbers in
  [Arabic UI](arabic-ui.md) are product defaults, not a standard. Letter-spacing, italics,
  uppercase and tatweel rules are in [Arabic UI](arabic-ui.md).

## Decision guide

**Ask the user (or check the brand guide) when:** the brand names a typeface or a government channel
requires one; the product prints invoices, contracts or forms (embedding/shaping check); or the
product shows fully vowelled text (Qur'an, poetry, children's books).

| Need | Choice | Licence | Label |
|---|---|---|---|
| General UI, neutral | IBM Plex Sans Arabic (static 100–700) | OFL 1.1 | **verified** |
| UI, variable weight and width | Noto Sans Arabic (`wght` 100–900, `wdth` 62.5–100) | OFL | **verified** |
| Long reading | Noto Naskh Arabic (variable `wght`) | OFL | **verified** |
| Display, geometric | Noto Kufi Arabic, Cairo (variable `wght` 200–1000), Tajawal, Almarai | OFL | **verified** |
| Reading comfort, bilingual | Readex Pro (variable, `HEXP` axis) | OFL | **verified** |
| Saudi publisher family (Thmanyah) | Free for personal and commercial print, brand and UI use | Policy page not read | Use **verified**; redistribution **unverified** |
| Native look on Apple devices | `system-ui` or `-apple-system` (SF Arabic) | Apple licence | **secondary-only**; never bundle |
| Dubai font | Free download, bundled in Microsoft 365 | Proprietary EULA | **secondary-only**; read EULA |
| Bahij families | Commercial or personal-use, differs per package | Per package | **secondary-only**; buy licence |

## Core knowledge

### Licences

Cairo, IBM Plex Sans Arabic, Noto Sans/Naskh/Kufi Arabic, Tajawal, Almarai and Readex Pro are OFL
in Google Fonts metadata. OFL permits PDF/app embedding and modification; it forbids selling files
alone and, for IBM Plex, reusing the Reserved Font Name "Plex" on modified builds. Variable files
exist for Cairo, the three Noto families and Readex Pro; IBM Plex Sans Arabic, Tajawal and Almarai
ship one file per weight.

Thmanyah's page states the font is free for personal and commercial print, branding, sites and
apps, and links to a separate usage policy not yet read. A search summary says it forbids
modifying, renaming or redistributing files, so converting `.otf` to self-hosted WOFF2 may not be
allowed (**unverified**: read the policy first). The page notes OpenType `salt` alternates.

No dedicated Saudi government typeface was found. The Digital Government Authority's design system
reportedly uses IBM Plex Sans Arabic (**secondary-only**: check `design.dga.gov.sa`).

### Loading and subsetting

- Google's CSS for Cairo splits `arabic`, `latin-ext` and `latin`. The `arabic` range covers
  U+0600–06FF, U+0750–077F, U+0870–08FF, U+200C–200E, U+FB50–FDFF, U+FE70–FEFC and more: copy it
  when self-subsetting.
- `latin` stops at U+20AC, and `latin-ext` covers U+20AD–20C4 (which includes U+20C1). Whether the
  file holds the riyal glyph is **unverified**: probe it.
- Pair Arabic with a Latin file: Google's split keeps Latin letters and digits in `latin`
  (**verified** for Cairo; other families **inferred**).
- Use one `src` with `format("woff2")` (a second `src` line replaces the first). Preload only the
  above-the-fold file. For swap CLS, test `size-adjust`, `ascent-override`, `descent-override` and
  `line-gap-override` on a local fallback `@font-face` (standard CSS, untested on Arabic here).

```css
@font-face {
  font-family: "Plex Arabic";
  src: url("/fonts/ibm-plex-sans-arabic-400.woff2") format("woff2");
  font-weight: 400;
  font-display: swap;
  unicode-range: U+0600-06FF, U+0750-077F, U+0870-08FF, U+200C-200E,
    U+FB50-FDFF, U+FE70-FEFC;
}
```

### Size, line height and weight

- W3C ALReq (§7.4) states Arabic ascenders and descenders reach further than Latin, so mixed
  scripts need alignment care; it gives no numbers. Treat 1.6–1.8 for body as a **product default**
  from practitioner sources; raise 10–20% for vowelled text and check for mark collisions.
- Arabic often reads smaller than Latin at the same `font-size`. Match visual x-height with
  `size-adjust`. Avoid weights below 300 for small text: dots and marks thin out (**inferred**).
- Load a real file per weight so browsers do not fake bold/slant and distort joins. Cairo's `slnt`
  axis is a slant, not an Arabic italic.

### Justification, kashida, digits and mixed text

- ALReq (§7.2.5) describes kashida as extending joins; overuse, very long or clustered kashidas
  give uneven colour, and some fonts need curved kashidas. `text-justify` browser support is
  **unverified**; default to `text-align: start`. Never store tatweel (U+0640) in data
  ([search and discovery](search-and-discovery.md)).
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
  Dubai/Bahij EULAs first. Embedded fonts must include U+20C1 or draw it as vector.
- Check copy, paste, search and tashkeel anchors in PDF output (**unverified**: presentation-form
  glyphs may paste unjoined). E-invoice PDF/A-3: [tax and e-invoicing](../compliance/tax-einvoicing.md).

### Common failures and verification

Common failures: U+20C1 tofu; Latin fallback painting digits/punctuation; utility `letter-spacing`;
faux bold; tight line-height clipping; trimmed Arabic subset dropping U+200C/U+200D or punctuation;
Persian ي/ك/digit shapes; PDF without embedded font. Before release, verify: licence recorded;
real weight files + `font-synthesis: none`; full Arabic `unicode-range`; DevTools font check on
digits, punctuation and riyal sign; unclipped vowelled/descender sample; mixed baseline parity;
and PDF copy-paste joined.

## Sources

[Sources for this guide](../citations/localization/arabic-typography.md)
