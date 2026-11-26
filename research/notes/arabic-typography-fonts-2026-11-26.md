# Arabic fonts and typography for Saudi products (research, 2026-11-26)

Labels follow `skills/saudi-context/references/core/sources.md`. "Fetched" means I read the primary file in this session on 2026-11-26. "Search summary" means only the `search_web` summary, whose citations are redirect URLs, so I could not confirm the underlying page. Treat those as **secondary-only** until re-fetched. Governmental sites (SAMA, DGA) were **not** fetched directly.

## 1. Riyal sign U+20C1

| Claim | Evidence | Label |
|---|---|---|
| U+20C1 SAUDI RIYAL SIGN is in the Currency Symbols block, Unicode 17.0. Unicode 17.0 was announced 2025-09-09 | Fetched <https://www.unicode.org/versions/Unicode17.0.0/> (shows only the "2025 September 9 (Announcement)" line); the code point and name come from search summaries (fileformat.info, Wikipedia) | Release date: verified fact. Code point and name: secondary-only. Re-check `https://www.unicode.org/charts/PDF/U20A0.pdf`; the PDF did not parse with curl |
| SAMA announced the symbol on 2025-02-20, after approval by King Salman | Search summary (Wikipedia) | secondary-only. **verify** at sama.gov.sa |
| SAMA publishes SVG, PNG and EPS assets, a Symbol Guidelines PDF and a "Font Designers' Guidelines" PDF. It does not publish a font file | Search summary citing sama.gov.sa | unverified (page not fetched) |
| Placement: symbol left of the number in both Arabic and Latin text, with a consistent space. For negatives the symbol goes left of the minus sign. Clear space is at least 1/3 of the symbol height. Never mirror, stretch or redraw it | Search summary citing metch.sa and SAMA | secondary-only. **verify** against the SAMA guidelines PDF. Matches the repo's existing "unmirrored, visual left" rule |
| Google Fonts' CSS API for Cairo (fetched 2026-11-26, Chrome UA) gives the `arabic` subset `U+0600-06FF, U+0750-077F, U+0870-0891, …, U+FB50-FDFF, U+FE70-FEFC…` with no U+20C1. The `latin-ext` subset's `unicode-range` includes `U+20AD-20C4`, so U+20C1 falls inside it. The `latin` subset stops at `U+20AC` | Fetched `https://fonts.googleapis.com/css2?family=Cairo:wght@400` | verified fact for the ranges. **inferred**: the range only routes the code point to the latin-ext file, and whether that file has the glyph is not confirmed. Test with `CSS.getPlatformFontsForNode` |
| Noto requests for U+20C1 are tracked in `notofonts/arabic` issues (#269, #291 per a search summary), and the glyph's presence in shipped Noto or Google Fonts builds is unknown | Search summary only | unverified. Do not assume any Google Fonts file has the sign |
| Community packages (an npm "riyal" font) fill the gap | Search summary | secondary-only. Licence not checked |

Takeaways:
- Never rely on a webfont subset for the sign.
- Use SVG or a verified self-hosted glyph font limited by `unicode-range: U+20C1`.
- Fall back to "ر.س" or "SAR" in plain-text channels.
- Test it on the fonts users actually receive.

## 2. Typefaces and licences

| Family | Licence and source | Notes | Label |
|---|---|---|---|
| Cairo | OFL, Google Fonts `METADATA.pb` (fetched). Variable `Cairo[slnt,wght]`, wght 200–1000, slnt −11..11; subsets arabic, latin, latin-ext | The `slnt` axis is a slant, not a true Arabic italic | verified fact |
| IBM Plex Sans Arabic | OFL, Google Fonts `METADATA.pb` (fetched). IBM Plex repo LICENSE.txt (fetched): OFL 1.1, Reserved Font Name "Plex". **Static** weights 100–700 (Thin→Bold; I saw Thin and ExtraLight in the file, the rest assumed from the family naming) | Designed by Bold Monday, Mike Abbink, Khajag Apelian and Wael Morcos. No variable file in Google Fonts | verified fact (licence); inferred (weight list) |
| Noto Sans Arabic | OFL. Variable `NotoSansArabic[wdth,wght]`, wght 100–900, wdth 62.5–100 | Pair with Noto Sans or another Latin font | verified fact |
| Noto Naskh Arabic | OFL. Variable `[wght]`; category SERIF | Long reading | verified fact |
| Noto Kufi Arabic | OFL. Variable `[wght]` | Display and UI headings | verified fact |
| Tajawal | OFL; Boutros Fonts. Static weights, starting at ExtraLight 200 | | verified fact |
| Almarai | OFL; Boutros Fonts. Static weights, Light 300 up | | verified fact |
| Readex Pro | OFL. Variable `ReadexPro[HEXP,wght]`. `HEXP` is a horizontal-expansion axis | Designed for reading and Latin/Arabic parity (Nadine Chahine et al.) | verified fact |
| Thmanyah (Sans, Serif Text, Serif Display) | Official page <https://font.thmanyah.com/> (fetched, Framer page published 2026-11-12). The FAQ says the font is free for personal use and for commercial use in print, branding and website/app UI; it points to a separate usage-policy page that I could not read. The page says the font supports UI work. It offers stylistic alternates ("الحروف المرسلة") via OpenType `salt`. It tells users to write the riyal sign as "ر.س" via shortcut | The search summary adds restrictions: no modification, renaming or standalone redistribution, so **no self-hosted webfont conversion unless the policy allows it**. Delivery is by email request (desktop .otf). Weights 300/400/500/700/900 come from the summary | Free use: verified fact. No-modification/redistribution terms: secondary-only. **verify** the policy page before shipping webfonts |
| SF Arabic (Apple) | Proprietary Apple licence. Search summaries say it is limited to UI mock-ups and apps for Apple platforms, with no web or non-Apple use | System UI on iOS and macOS uses it automatically via `-apple-system` or `system-ui`. Do not bundle it | secondary-only. Safe operating rule: use it only through the system font stack |
| Dubai font | Created for the Dubai government and Microsoft by Nadine Chahine (Monotype). Free via dubaifont.com and bundled in Microsoft 365. EULA is proprietary | Not OFL, so check the EULA before web embedding or app bundling | secondary-only. **verify** the EULA |
| Bahij fonts | Mostly commercial or personal-use terms; each package differs | Do not ship without a purchased licence | secondary-only (a font-aggregator site) |
| Saudi government typefaces | DGA "Platforms Code" (`design.dga.gov.sa`) specifies **IBM Plex Sans Arabic** per two search summaries (taqweed.com and a dga.gov.sa redirect) | I found no dedicated Saudi government typeface. The Saudi national brand uses custom lettering that I could not verify | DGA font: secondary-only. **verify** at design.dga.gov.sa. "No government typeface": unknown |

Production-safe default stack (**inferred**):
- The "IBM Plex Sans Arabic" primary matches the DGA design system, if confirmed.
- Self-host it.
- Fallbacks: `system-ui`, then Noto Sans Arabic, Tahoma.
- Use Noto Naskh Arabic for long reading.
- Use Noto Kufi Arabic, Cairo or Thmanyah for headings (after the licence check).

## 3. Web loading, subsetting, variable fonts

- Self-host WOFF2. Send the Arabic subset only when Arabic is on the page, using `unicode-range`. Google's own split (fetched) is arabic / latin-ext / latin, and the Arabic range includes ZWNJ/ZWJ/LRM (U+200C-200E), Presentation Forms A/B and Arabic Extended-B/C. Don't hand-trim it below that. Cutting `U+0600-06FF` is unsafe, because tashkeel (U+064B–0652) and the Arabic comma, semicolon and question mark (U+060C, U+061B, U+061F) live there. **inferred** from the Google ranges; verified for the ranges.
- Keep the Latin subset in the same family or a metric-matched Latin font. Arabic subsets often drop Latin letters and digits (the latin subset is a separate file). Add a build check that every character on each page is covered by a shipped file. **inferred**.
- Variable fonts (Noto Sans Arabic, Cairo, Readex Pro) replace multiple static files. IBM Plex Sans Arabic, Tajawal and Almarai are static on Google Fonts, so each weight is a separate file. Load only the weights you render. **verified fact** (Google metadata).
- `font-display: swap` is a generic recommendation (search summary). Fallback and webfont metrics differ, so reflow is likely. Mitigate with `size-adjust`, `ascent-override`, `descent-override` and `line-gap-override` on a local fallback `@font-face`. These are standard CSS Fonts features; I did not test them on Arabic fallbacks. **general knowledge / unverified for Arabic**.
- `font-synthesis: none` stops faux bold and faux italic. Arabic has no true italic tradition. The `slnt` axis in Cairo is a slant and not an italic. **general knowledge**.
- Warning: a search summary claims an `@font-face` with `format('woff2-variations')` followed by a duplicate `src` line is valid. The second `src` replaces the first. Use a single `src` with `format('woff2')`. **general knowledge**.

## 4. Size, line-height, weights, diacritics

- W3C Arabic Layout Requirements §7.4 (fetched <https://www.w3.org/TR/alreq/>): "Arabic ascenders and descenders extend much further than those of the Latin script, and care must be taken to correctly align text in the different scripts when they appear together." That is the only normative statement. **ALReq gives no numeric line-height.** verified fact.
- Numbers such as "1.7–1.85 for Arabic body" came from voxire.com, arabicfont.net and similar search summaries. Treat them as **secondary-only**. **product default** or **inferred** ranges for review: body 1.6–1.8, headings 1.3–1.5, buttons and single lines at least 1.4. Raise the line-height for fully vowelled text (tashkeel) by about 10–20% and test with real marks. **inferred**; test, don't trust.
- Arabic usually looks smaller than Latin at the same `font-size`, so Arabic body text often needs 1–2 px more. Match x-height visually in mixed lines. A fallback Latin face may need `size-adjust`. **general knowledge / inferred**.
- Use a real weight for emphasis. The Arabic bold weights of IBM Plex Sans Arabic, Cairo, Tajawal, Almarai and others exist as real files. Faux bold distorts joins, so load every weight you use. **general knowledge**.
- Thin weights (100–200) are poor on small Arabic text because the dots and tashkeel disappear. **inferred**.
- Clip risk: `overflow: hidden` with a tight line-height cuts dots and tashkeel. The `-webkit-line-clamp` box also clips descenders. Add block padding or use `line-height` ≥ 1.4. **inferred**.

## 5. Kashida, justification, letter-spacing

- ALReq §7.2.5 (fetched): kashida extends the horizontal connection between joined letters. It gives a flexible justification tool with less effect on colour than spacing. Excessive or very long kashidas give uneven colour, and nearby kashidas look unnatural. Some fonts need curved kashidas. verified fact.
- ALReq §7.2.6 covers tatweel (U+0640). I saw only the table of contents. Do not insert U+0640 into stored data, because it breaks search, identity matching and name comparison. **inferred** (cross-check `localization/search-and-discovery.md`).
- Browser support for `text-justify: inter-character|kashida` is limited. I could not extract the MDN compatibility table (page fetched; compat data did not parse). **unverified**. Default to `text-align: start` for UI. Justify only long-form prose after testing in each engine. **inferred**.
- `letter-spacing` on Arabic breaks joins in the browsers that apply it between connected letters. The repo already says zero. Supported by the ALReq-aligned description in a search summary only. **general knowledge**; keep `:lang(ar){letter-spacing:0}` and also zero `word-spacing` unless justified.
- `text-transform` and small-caps do nothing for Arabic. Don't build uppercase styles into shared components. **general knowledge**.

## 6. Numerals

- ALReq Appendix A.3 (fetched) lists Arabic-Indic digits U+0660–0669 for Arabic and Extended Arabic-Indic U+06F0–06F9 for Persian only. Saudi Arabic content must not use the Persian forms (۴۵۶ look different from ٤٥٦). verified fact for the code points; "Saudi must not use Persian digits" is **inferred**.
- Digit choice is a product rule, covered by the repo's field guides (identity, contact, business and money). Fonts can swap digits at render time with `font-variant-numeric` only if the font has alternates. In general, don't rely on it. Store ASCII digits and format at the edge (`Intl.NumberFormat('ar-SA-u-nu-latn')` or `arab`). **general knowledge**.
- Keep digits in the font's tabular form for tables and money (`font-variant-numeric: tabular-nums`) if the font supports it. Check per family. **unverified per family**.

## 7. Mixed Arabic and Latin, bidi

- ALReq §7.4: align scripts carefully. Pair Arabic and Latin from the same family or from designs built together (IBM Plex Sans Arabic with IBM Plex Sans, Noto Sans Arabic with Noto Sans). Mismatched pairs leave the Latin looking small or the Arabic looking heavy. verified fact (ALReq); the pairing advice is **inferred**.
- Isolate embedded Latin, numbers, URLs and codes with `<bdi>`, `dir="auto"`, or `unicode-bidi: isolate`. Keep a plain-text amount in logical order. **general knowledge** (the Unicode bidi algorithm and the HTML spec).
- Mirror directional icons (arrows, back) but not logos, media-play icons, checkmarks, clocks or the riyal sign. SAMA's guidance (secondary-only) says never mirror the symbol.

## 8. Print and PDF

- Embed (don't link) fonts. PDF generators (headless Chromium, wkhtmltopdf, ReportLab) need an Arabic shaping engine (HarfBuzz). Older tools show disconnected letters or reversed text. **general knowledge**.
- Check the licence for embedding: OFL allows it. Dubai, SF and Bahij EULAs need review. **inferred**.
- Check that the riyal sign is in the embedded font or embedded as vector paths. A glyph the embedded font lacks becomes tofu in the PDF. **inferred**.
- Check tashkeel anchors in the PDF viewer, copy-paste and search. Copy-paste from PDFs with presentation forms (U+FB50–FEFF) yields reversed or unjoined text unless `ToUnicode` maps are correct. **general knowledge**; ZATCA e-invoice PDF/A-3 specifics were **not researched** here.

## 9. Common failures

1. The riyal sign shows as tofu because the subset or system font lacks U+20C1.
2. A Latin fallback paints digits and punctuation, so the baseline and weight mismatch.
3. Letter-spacing from a utility class breaks joins.
4. The browser synthesises bold or italic because only Regular was loaded.
5. A tight line-height or `overflow: hidden` clips tashkeel and dots.
6. A `latin`-only `unicode-range` or a hand-trimmed Arabic subset drops U+200C/U+200D, causing missing ZWNJ shaping, or drops U+0640 and Arabic punctuation.
7. Faux Arabic made by reversing strings or using presentation forms, which breaks search and screen readers.
8. Persian digits or Persian letter forms (ک ی) are used where Arabic is expected. A Persian font swaps the shapes of ي and ك in Arabic. **general knowledge**.
9. Truncation with a CSS ellipsis in RTL: confirm the ellipsis lands at the end of the line (left side) and doesn't cut a joined word's last letter. **inferred**.
10. A PDF with a missing embedded font.

## 10. Top findings

1. The riyal sign is U+20C1 (Unicode 17.0, announced 2025-09-09). Google's Arabic subset ranges exclude it. Test the actual font, and fall back to SVG or text.
2. Cairo, IBM Plex Sans Arabic, Noto Sans/Naskh/Kufi Arabic, Tajawal, Almarai and Readex Pro are all OFL (Google metadata fetched).
3. Variable fonts are available for Cairo, Noto Sans/Naskh/Kufi Arabic and Readex Pro. IBM Plex Sans Arabic, Tajawal and Almarai are static.
4. Thmanyah is free for commercial UI use (official page fetched), but the redistribution and modification terms are unverified. Don't convert to webfonts without reading the policy.
5. SF Arabic, Dubai font and Bahij fonts are proprietary or commercial, so use them only through the system stack or under a bought licence.
6. DGA's design system reportedly uses IBM Plex Sans Arabic (secondary-only).
7. ALReq gives no numeric line-height, only the warning about taller ascenders and descenders. Treat 1.6–1.8 as a tested product default.
8. Kashida: ALReq warns against overuse. Default to start alignment, and don't insert tatweel into stored data.
9. Persian digits (U+06F0–06F9) differ from Arabic-Indic digits (U+0660–0669). Store ASCII, format at the edge.
10. Set `font-synthesis: none`, keep letter-spacing at 0, and load real weights.

## 11. Claims I could not verify

- SAMA's guideline PDFs (page and font-designer rules).
- Direct DGA Platforms Code font and type scale (page not fetched).
- Thmanyah's usage-policy text, and its delivery formats and weights.
- SF Arabic, Dubai and Bahij licence texts.
- Presence of U+20C1 in any shipped Google Fonts or Noto binary, and the Noto issue numbers.
- The MDN `text-justify` compatibility table.
- IBM Plex Sans Arabic's full weight list.
- Print/PDF handling of Arabic in specific generators, and ZATCA PDF/A-3.
- Whether a Saudi government typeface exists.
