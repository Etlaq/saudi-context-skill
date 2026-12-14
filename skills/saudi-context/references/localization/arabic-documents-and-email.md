# Arabic documents, PDFs, email and OG cards

Rendering Arabic and bilingual PDFs, Word/PowerPoint files, HTML emails and Open Graph (OG) social cards without detached letters, reversed numbers or broken tables. UI typography: `references/localization/arabic-typography.md`; web RTL: `references/localization/arabic-ui.md`.

## Defaults

1. **Never pass pre-shaped Arabic into an engine that already shapes.** Reshaping + bidi (`arabic_reshaper` + `python-bidi`) is for engines with no text shaper (such as legacy ReportLab configurations); using it on Word, PowerPoint, browsers or WeasyPrint double-shapes glyphs into unreadable, unsearchable text (**secondary-only**).
2. **Default to a HarfBuzz/browser engine for HTML-to-PDF.** Headless Chromium (Playwright/Puppeteer) or WeasyPrint (Pango + HarfBuzz) handles cursive joins and CSS logical properties; verify shaping separately in ReportLab.
3. **Repeat `dir="rtl"` and `style="direction: rtl; text-align: right;"` on every HTML email `<table>` and `<td>`.** Gmail and Outlook strip or ignore inherited direction (**secondary-only**).
4. **Embed fonts and render a PNG preview before shipping.** Extracted text looks normal even when glyphs are detached or reversed; only visual inspection catches layout failure (**inferred**).
5. **For ZATCA e-invoices, generate UBL 2.1 XML first and embed it in PDF/A-3 when a shareable PDF is needed.** Legal and signing rules: `references/compliance/tax-einvoicing.md`.

## Decision guide

| Output | Recommended engine | Key rule |
|---|---|---|
| Invoices, contracts, reports from HTML/CSS | Headless Chromium (Playwright) or WeasyPrint (`Pango >= 1.44`, HarfBuzz) | Pin `lang="ar-SA" dir="rtl"`, load `.ttf`/`.otf` weights, test print preview |
| ZATCA Phase 2 PDF/A-3 invoice | PDF/A-3-capable pipeline attaching signed UBL 2.1 XML | Keep legal XML authoritative; verify PDF/A-3 conformance and TLV QR |
| Legacy Python `reportlab` / Pillow (no `libraqm`) | `reportlab` + `arabic-reshaper` + `python-bidi` | Manual line wrapping before bidi; avoid for new bilingual layouts |
| Word (`.docx`) / PowerPoint (`.pptx`) | `python-docx` / `python-pptx` with OOXML RTL flags | Feed raw logical Unicode; set `w:bidi`/`w:rtl`/`w:cs` or `rtl="1"` |
| Transactional / marketing HTML email | Table layout with inline RTL styles | Physical RTL column order in markup; `<bdi dir="ltr">` on codes/emails |
| Social / OG cards | Satori (`@vercel/og`) or Chromium screenshot | Keep lines simple (no inline elements inside bidi lines in Satori) |

## Core knowledge

### PDF engines: HarfBuzz/Pango vs `reportlab` vs Office

- **Chromium / Playwright:** uses HarfBuzz and full CSS Grid/Flexbox/logical properties; reliable for mixed Arabic-English tables, `<bdi dir="ltr">` and `@page` print CSS (**inferred**).
- **WeasyPrint:** depends on Pango (`>= 1.44.0`), HarfBuzz (`libharfbuzz.so.0`), Fontconfig and `fontTools` (**verified fact**, v70.0 docs). In minimal containers (e.g. Alpine), missing Pango/HarfBuzz or Arabic fonts causes detached letters. Avoid `text-align: justify` with inline `<span>` tags in RTL, which can collapse text or strip ligatures (**secondary-only**).
- **ReportLab 4.4.0** introduced experimental shaping and RTL (provider documentation). Check installed version, shaping options and fonts. Use logical text when shaping is enabled. In legacy unshaped pipelines, wrap each line before visual reordering (**secondary-only**).
- **Inferred QA:** compare copied account numbers and extracted invoice totals with the source, check screen-reader order and inspect joins in a rendered preview. PDF/A validation alone cannot show that a copied number is correct.
- **Word (`.docx`) and PowerPoint (`.pptx`):** have full bidi/shaping engines and expect **raw logical-order Unicode** (**secondary-only**). `python-docx` and `python-pptx` omit OOXML RTL flags by default; without `w:bidi`, `w:rtl`, `w:bidiVisual`, complex-script font/size slots (`w:cs`, `w:bCs`, `w:szCs`), or PowerPoint `rtl="1"` and per-run `lang`, Arabic renders left-aligned, unbolded or mis-ordered with Latin tokens.

### ZATCA invoice and contract PDFs

- Under Phase 2, the legal invoice is UBL 2.1 XML; a shareable human copy is **PDF/A-3** with the signed XML embedded (`references/compliance/tax-einvoicing.md`).
- Standard (B2B/B2G) invoices require Fatoora clearance before issue; Simplified (B2C) invoices are issued with a visible TLV QR code and reported within 24 hours (**secondary-only**).
- Plain Chromium `page.pdf()` outputs standard PDF, not PDF/A-3 with an embedded XML attachment; attach the XML and set PDF/A-3 metadata/colour profile in a post-processor or PDF/A-3 library (**inferred**). Keep `references/assets/saudi-riyal-symbol.svg` or verified font glyphs, and lock one digit system (`references/localization/arabic-ui.md`).

### HTML email (`dir="rtl"` in Gmail and Outlook)

All client-quirk rules below are **secondary-only**:

- **Repeat direction inline:** Gmail can strip `dir="rtl"` from `<html>`/`<body>`; Outlook's Word engine ignores `<style>` `direction: rtl`. Set `dir="rtl" lang="ar-SA"` on `<html>` and `<body>`, and repeat `dir="rtl" align="right" style="direction: rtl; text-align: right;"` on every structural `<table>` and `<td>`.
- **Physical column order:** Outlook can fail to mirror `<td>` columns under `dir="rtl"`. Put the right-hand RTL column first in HTML markup, with `align="right"` on each `<td>`.
- **Mixed bidi & typography:** wrap emails, order IDs, URLs and phone numbers in `<bdi dir="ltr">` (or `dir="ltr"` inline-block). Set `letter-spacing: 0;` and `line-height: 1.5`–`1.8`; avoid webfont-only reliance (stack `'IBM Plex Sans Arabic', Tahoma, Arial, sans-serif`). Always include a plain-text Arabic fallback and bilingual unsubscribe (`references/localization/digital-product-launch.md`).

### Open Graph (OG) and social cards

- **Satori (`@vercel/og`):** uses HarfBuzz for Arabic shaping and a simplified bidi algorithm, supports `direction: 'rtl'` and TTF/OTF/WOFF/WOFF2 fonts (**verified fact**, Satori README).
- **Documented Satori limits** (**verified fact**): `dir="auto"`, `unicodeBidi`, bracket pairs and **reordering text when inline elements sit inside a line** are not supported yet (lines align right, but inline spans do not bidi-reorder). Keep each Arabic/English run in separate flex boxes or plain text nodes, use a current Satori release with full `GSUB`-table fonts (Noto Sans Arabic, Cairo, IBM Plex Sans Arabic; **secondary-only**), and never wrap with `arabic_reshaper`.

### Verification before shipping

- Render every PDF page to PNG (`pdftoppm` / `pypdfium2`) and inspect joins, mixed-script order, table columns, riyal sign and embedded fonts (**inferred**).
- For ZATCA PDF/A-3, extract the embedded XML and run it through the official ZATCA validator (`references/compliance/tax-einvoicing.md`).
- Test HTML emails in Gmail (web/mobile) and Outlook desktop before launch (**inferred**).

## Sources

[Sources for this guide](../citations/localization/arabic-documents-and-email.md)
