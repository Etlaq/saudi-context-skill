You are running a verification pass on the saudi-context agent skill in this repository. Today is 26 Oct 2026. Read README.md ("Conventions"), SKILL.md, references/core/sources.md (claim labels) and research/coverage-gaps.md first.

## Task
1. Time-sensitive items first: the Enforcement Law M/237 commencement (about 29 Oct 2026), the CMA foreign-market dealing rules (due 1 Nov 2026), the Government Tenders and Procurement Law commencement, Microsoft's Saudi cloud region (November target), and any other date in references/ that falls between 20 Oct and 30 Nov 2026. State whether each is in force, delayed or unchanged, with the official source.
2. Then work down the "Verification backlog" table in research/coverage-gaps.md. Try official Saudi sources (gov.sa, uqn.gov.sa, laws.boe.gov.sa, spa.gov.sa, cma.gov.sa, sama.gov.sa, regulator sites), in Arabic and English. Many sites block foreign traffic; record each failure.
3. Apply confirmed findings to the owner file in references/ with minimal, surgical edits, and cite the URL in that file's Sources section.

## Rules
- Be critical. Change a fact only on clear official evidence; give the effective date. If sources conflict, keep both and keep the label weak. Never fill a gap from memory.
- Use only the labels in references/core/sources.md. Upgrade **unverified**/**secondary-only** to **verify** only on an official source. Never remove "verify" from a fact that changes.
- Keep section skeletons and one owner per rule; grep for repeats of any fact you change. Plain style: no em dashes in prose, light bold.
- Edit only existing files under references/ and research/coverage-gaps.md. Do NOT create new reference files, and do NOT touch: SKILL.md, README.md, CHANGELOG.md, scripts/, data/, references/language/speech-technology.md, references/business/energy-utilities.md (another agent is writing those in parallel).
- Don't commit or push.

## Report
Write research/reports/verification-2026-10-26.md: a table of every change (file, old, new, source URL, source type, effective date); then items checked and still current; then items you could not confirm, with the reason (blocked, not found, conflicting). End with a short summary.
