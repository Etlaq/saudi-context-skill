# Verification brief, 26 October 2026

Historical brief. For a new run, set the review date, scope and output paths first.

You are running a verification pass on the saudi-context agent skill in this repository. Read AGENTS.md, skills/saudi-context/SKILL.md, skills/saudi-context/references/core/sources.md (claim labels) and research/coverage-gaps.md first.

## Task
1. Time-sensitive items first: the Enforcement Law M/237 commencement (about 29 Oct 2026), the CMA foreign-market dealing rules (due 1 Nov 2026), the Government Tenders and Procurement Law commencement, Microsoft's Saudi cloud region (November target), and any other date in skills/saudi-context/references/ that falls between 20 Oct and 30 Nov 2026. Use the official source to distinguish an announced date from a rule in force at the cutoff. Record unresolved status explicitly.
2. Then work down the "Verification backlog" table in research/coverage-gaps.md. Try official Saudi sources (gov.sa, uqn.gov.sa, laws.boe.gov.sa, spa.gov.sa, cma.gov.sa, sama.gov.sa, regulator sites), in Arabic and English. Many sites block foreign traffic; record each failure.
3. Apply confirmed findings to the owner file in skills/saudi-context/references/ with minimal, surgical edits, and cite the URL in its companion citation file.

## Rules
- Change a fact only on clear official evidence; give the effective date. If sources conflict, keep both and keep the label weak. Never fill a gap from memory.
- Use only the labels in skills/saudi-context/references/core/sources.md. Upgrade **unverified**/**secondary-only** to **verify** only on an official source. Never remove "verify" from a fact that changes.
- Keep section skeletons and one owner per rule; grep for repeats of any fact you change. Plain style: no em dashes in prose, light bold.
- For corrections, edit only existing files under skills/saudi-context/references/ and research/coverage-gaps.md. Write findings in the separate report below. Do NOT create new reference files, and do NOT touch: skills/saudi-context/SKILL.md, README.md, CHANGELOG.md, skills/saudi-context/scripts/, skills/saudi-context/references/language/speech-technology.md, skills/saudi-context/references/business/energy-utilities.md (those files were assigned separately).
- Don't commit or push.

## Report
Write research/reports/verification-2026-10-26.md: a table of every change (file, old, new, source URL, source type, effective date); then items checked and still current; then items you could not confirm, with the reason (blocked, not found, conflicting). End with a short summary.
