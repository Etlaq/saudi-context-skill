You are finishing work on the saudi-context agent skill in this repo. Read README.md "Conventions", SKILL.md, references/core/sources.md and CHANGELOG.md first. Be critical. Never invent facts. Use only the labels defined in sources.md. Keep the plain style: no em dashes in prose, light bold.

1. Arabic model note. Read research/research_notes/Arabic LLM landscape October 2026/*.md and write research/reports/Arabic LLM landscape October 2026.md: current frontier closed models, open-weight models (including Qwen3.8 2.4T and Kimi K3), Arabic and Gulf models (ALLaM, HUMAIN, Jais, Fanar, Falcon), Saudi-dialect evidence, in-Kingdom hosting, and why evals lag or mislead. Then update the "Arabic generation" bullet and the model section in references/localization/developer-resources.md. Keep the maintainer's judgement (default to frontier closed models; only the largest open-weight models come close), labelled inferred. Add a dated, short landscape and a warning that leaderboards are stale and often vendor-run: teams should test on their own Saudi tasks with native raters.
2. Pending edits:
   - references/business/operations.md: eligible workers can request final exit themselves after the contract ends; the employer pays Iqama and work-permit fees (Labour Law art. 40). Check research/reports/verification-2026-10-24.md rows 1.2b and 1.5b.
   - references/sectors/real-estate.md: Sakani rows 2.4a–c.
   - references/localization/fields/contact-and-address.md: cite api.address.gov.sa.
3. SKILL.md: replace the sector routing row with "Sector rules: food and beverage, real estate, tourism and hospitality, fintech, healthcare, education, transport and logistics, media | `references/sectors/*.md` |". Update README coverage and files, add a CHANGELOG entry for 2026-10-25, and update research/coverage-gaps.md.
4. Checks: every relative link resolves; `python3 -I -B scripts/saudi_fields.py --test` passes; `git diff --check` is clean.
5. Build the PDF: `python3 research/review-pdf/build.py "$HOME/Documents/Saudi Context skill - review copy.pdf"`.
6. Commit with a clear message, staging only SKILL.md README.md CHANGELOG.md references scripts tests research. Do NOT push.
