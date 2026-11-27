# Arabic documents and email claim register

Claims for `skills/saudi-context/references/localization/arabic-documents-and-email.md`.
Fetch date for primary sources: 2026-11-27.

| ID | Claim | Source URL | Document date | Status | Label |
|---|---|---|---|---|---|
| D01 | WeasyPrint 70.0 depends on Pango >= 1.44.0, HarfBuzz (`libharfbuzz.so.0`), Fontconfig and `fontTools` >= 4.59.2 for text shaping and font subsetting | https://doc.courtbouillon.org/weasyprint/stable/first_steps.html | 2026 (v70.0) | verified | verified fact |
| D02 | WeasyPrint `text-align: justify` with inline spans in RTL can collapse text or strip ligatures | search summary (Kozea/WeasyPrint issues) | undated | not fetched directly | secondary-only |
| D03 | `reportlab` (and Pillow without `libraqm`) has no Arabic text-shaping engine and requires reshaping + bidi + manual wrapping; Word/PowerPoint expect raw logical-order Unicode plus OOXML direction flags (`w:bidi`, `w:rtl`, `w:bidiVisual`, `w:cs`, `rtl="1"`) and break if pre-shaped | https://github.com/asadeisa/arabic-office-skills | 2026-10-23 | verified (community repo) | secondary-only |
| D04 | Satori (`vercel/og`) uses HarfBuzz for Arabic shaping and a simplified bidi algorithm, supports `direction: rtl` and TTF/OTF/WOFF/WOFF2, but does not support `dir="auto"`, `unicodeBidi`, bracket pairs or reordering text with inline elements inside a line | https://github.com/vercel/satori | 2026 | verified | verified fact |
| D05 | Satori older releases rendered Arabic disconnected without `GSUB`-capable fonts or latest patches | search summary (vercel/satori issues) | undated | not fetched directly | secondary-only |
| D06 | HTML email: Gmail can strip/ignore `dir="rtl"` on `<html>`/`<body>` alone; Outlook (Word HTML engine) ignores `<style>` `direction: rtl` and can mis-order multi-column tables unless `dir="rtl"` and `align="right"` sit on every `<table>`/`<td>` with RTL column order in markup | search summary (email-rendering guides) | undated | not fetched directly | secondary-only |
| D07 | ZATCA Phase 2 shareable copy uses PDF/A-3 with embedded UBL 2.1 XML (`references/compliance/tax-einvoicing.md`); Standard (B2B/B2G) uses clearance while Simplified (B2C) uses reporting + visible QR | https://zatca.gov.sa/en/E-Invoicing/SystemsDevelopers/Pages/default.aspx ; search summaries | 2026 | portal fetched; PDF/A-3 details from summaries | secondary-only |
| D08 | Prefer browser-engine (Chromium/Playwright) or HarfBuzz/Pango PDFs for complex Arabic/bilingual HTML layouts, and verify every generated PDF/DOCX/email/OG output by rendering to PNG/real client | derived from D01–D06 | 2026-11-27 | inferred | inferred |
