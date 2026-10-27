You are updating the saudi-context agent skill in this repository so that every time-sensitive fact is current as of today. Read README.md ("Conventions"), SKILL.md, references/core/sources.md (claim labels and source precedence) and CHANGELOG.md first.

## Task
Find and fix **outdated information** in `SKILL.md`, `references/**/*.md` and `scripts/README.md`: regulated figures, fees, thresholds, dates, deadlines, laws and their status, programme and platform names, organisation names and domains, officeholders, app and company status, market statistics, and "as of" notes. Leave `research/` alone, except for writing your report there.

Prioritise in this order:
1. Anything with a date that has now passed. Examples: the Enforcement Law M/237 (about 28 Oct 2026), the CMA foreign-market dealing rules (due 1 Nov 2026), the comment and consultation deadlines in references/sectors/capital-markets.md, the ZATCA Wave 25 date (1 Feb 2027), the procurement law commencement, the Riyadh Metro, Riyadh Air, and any event dates.
2. Items listed in research/coverage-gaps.md (the verification backlog) that you can now confirm.
3. Claims labelled **verify**, **unverified** or **secondary-only** where you can find an official Saudi source (gov.sa, uqn.gov.sa, laws.boe.gov.sa, spa.gov.sa, regulator sites, in Arabic or English).

## Rules
- **Be critical.** Change a fact only on clear evidence, preferably an official Saudi source; give the effective date and cite the URL in the file's Sources section. If sources conflict, keep both, say which is official, and keep the label weak. Never guess, and never fill a gap from memory.
- **Keep labels honest:** use only the labels defined in references/core/sources.md. Upgrade **unverified** or **secondary-only** to **verify** only on an official source; never remove a "verify" from a fact that changes over time.
- **Don't restructure:** keep the section skeletons, headings that other files link to, and one owner per rule. Make minimal, surgical edits in the existing plain style: no em dashes in prose, light bold, no marketing tone.
- **Don't touch:** scripts/*.py, scripts/*.mjs, the Arabic example copy (beyond factual fixes) or the review PDF tooling.
- If you change a fact in its owner file, update any file that repeats it (grep first).
- Bump "Last reviewed" in SKILL.md (both the comment and the line) to today's date only if you checked the time-sensitive items above.
- Don't commit or push.

## Report
Write `research/reports/currency-review-<today's date>.md`. Give a table of every change: file, old text, new text, source URL, source type, effective date. Then list what you checked and found still current, and what you couldn't confirm, with the reason. Finish with a short summary of the most consequential updates.
