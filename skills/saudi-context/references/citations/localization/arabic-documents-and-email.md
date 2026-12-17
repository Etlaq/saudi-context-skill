# Sources: Arabic documents, PDFs, email and OG cards

Open these sources only to verify or cite a claim in `references/localization/arabic-documents-and-email.md`. Accessed 2026-11-27.

Claim register: (repository only, `research/notes/arabic-documents-and-email/claims.md`).

- WeasyPrint 70.0 installation & Pango/HarfBuzz/fontTools dependencies: https://doc.courtbouillon.org/weasyprint/stable/first_steps.html (**verified fact**). WeasyPrint RTL `justify`/span bugs: search summaries (**secondary-only**).
- Satori (`vercel/og`) README (HarfBuzz shaping, `direction: rtl`, `unicodeBidi`/`dir="auto"`/inline-reordering limits, TTF/OTF/WOFF/WOFF2): https://raw.githubusercontent.com/vercel/satori/HEAD/README.md (**verified fact**).
- `asadeisa/arabic-office-skills` README (MIT, `reportlab` vs `python-docx`/`python-pptx` OOXML flags and double-shaping): https://github.com/asadeisa/arabic-office-skills (**secondary-only**, community repository).
- HTML email RTL quirks (Gmail `<html>`/`<body>` stripping, Outlook Word-engine inline `direction: rtl` and column order): search summaries (**secondary-only**).
- ZATCA e-invoicing developer portal: https://zatca.gov.sa/en/E-Invoicing/SystemsDevelopers/Pages/default.aspx (fetched) and `references/compliance/tax-einvoicing.md`; PDF/A-3 attachment/QR details from search summaries (**secondary-only**).
- Cross-source notes: [sources-and-research](https://github.com/Etlaq/saudi-context-skill/blob/main/research/sources-and-research.md).

[ReportLab 4.4 release notes](https://docs.reportlab.com/releases/notes/whats-new-44/) and [Arabic support](https://docs.reportlab.com/rl-arabic/) document experimental shaping and RTL, checked 14 Dec 2026. Limit the earlier community recommendation to legacy pipelines. Copy and reading-order checks are **inferred**.
