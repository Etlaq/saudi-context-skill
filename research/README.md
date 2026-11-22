# Research

Maintainers only. The skill's reference files are the shipped guidance; this folder is the evidence and working record behind them. The routing table does not load anything here, and agents answering a task should not read it unless a reference file cites it.

## Layout

| Path | Holds |
|---|---|
| `coverage-gaps.md` | What the skill does not cover well, what was written without live confirmation, and the verification backlog. Read it before a maintenance pass. |
| `sources-and-research.md` | The research record: source precedence notes, recorded disagreements and the full-record trail behind the claim labels in `references/core/sources.md`. |
| `native-review-sheet.md` | Arabic lines awaiting a native Saudi reviewer. |
| `notes/` | Source notes, one folder per project. Each folder holds the claims, figures and caveats gathered for one report. |
| `notes/food-delivery-safety/claims.md` | Saudi meal-delivery claim register, source dates/status, transport limits, international science and unresolved conflicts. |
| `reports/` | Dated reports. One file per review or research pass, with what was checked, what changed, what could not be confirmed and the sources used. |
| `prompts/` | Use the currency prompt for a fresh review. The dated briefs record earlier assignments. Set new dates and output paths before reusing them. |
| `review-pdf/` | The build script that renders the skill to a PDF for human review. `python3 research/review-pdf/build.py <output.pdf>`; requires Pandoc, Chromium, pdfinfo and pdftotext. |

## Conventions

- Reports are named either `topic-YYYY-MM-DD.md` or `Topic Title.md`; the file name is what reference files cite, so renaming one means updating the citations.
- A report states its review date, its baseline commit and what it could not confirm. It does not restate what the reference files already say.
- Source notes hold raw material. A report may cite them; the reference files cite the report.
- Claim labels come from `references/core/sources.md` and are not invented here. A note that cannot be sourced says so rather than dropping the label.
- Failed source fetches are recorded (blocked, TLS error, WAF challenge) in the report, not in a reference file.
- History stays. Earlier reports keep their original dates, findings and conclusions even when a later pass supersedes them.

### Source access logs

`reports/source-access-log-A.md` to `-G.md` hold the fetch and access notes moved out of the reference files' Sources sections, one letter per group of files. The citations and URLs stayed in the references; these logs record only how and when each source behaved. Reference files point at the log that covers them.

| Log | Covers |
|---|---|
| A | `references/business/business-culture.md`, `cultural-differences.md`, `best-practices.md` |
| B | `references/business/marketing.md`, `content-production.md`, `sales-ecommerce.md`, `consumer-apps.md` |
| C | `references/language/communication-defaults.md`, `transcreation.md`, `copywriting.md`, `arabic-slop.md`, `dialects.md` |
| D | `references/core/` government services, everyday life, directory, primer, Islam in practice, calendar and time |
| E | `references/compliance/` legal system, data protection, tax and e-invoicing; `references/business/operations.md`, `company-ownership.md`, `official-documents.md` |
| F | `references/localization/` developer resources, fields, digital product launch |
| G | `references/sectors/` and the remaining references: Vision 2030, energy and utilities, speech technology, poetry, religious text, tools |

## Adding to this folder

- New material goes in `notes/` (per project) or `reports/` (per dated pass). Do not add loose files to the root.
- After a pass, add the report path to the reference files that changed and record the change in `CHANGELOG.md`.
- Cite a report by its path from the repo root (`research/reports/name.md`), the way the reference files do.
