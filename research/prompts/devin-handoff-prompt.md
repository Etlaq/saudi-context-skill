# Editorial handoff, 25 October 2026

Historical brief. For a new run, set the review date, scope and output paths first.

You are finishing work on the saudi-context agent skill in this repo. Read AGENTS.md, skills/saudi-context/SKILL.md, skills/saudi-context/references/core/sources.md and CHANGELOG.md first. Never invent facts. Use only the labels defined in sources.md. Keep the plain style: no em dashes in prose, light bold.

1. Arabic model note. Read research/notes/Arabic LLM landscape October 2026/*.md and write research/reports/Arabic LLM landscape October 2026.md: current frontier closed models, open-weight models (including Qwen3.8 2.4T and Kimi K3), Arabic and Gulf models (ALLaM, HUMAIN, Jais, Fanar, Falcon), Saudi-dialect evidence, in-Kingdom hosting, and why evals lag or mislead. Then update the "Arabic generation" bullet and the model section in skills/saudi-context/references/localization/developer-resources.md. Attribute the historical model preference to the maintainer and label it inferred. For any new comparison, identify the models tested, date and Saudi tasks used. Add a dated, short landscape and a warning that leaderboards are stale and often vendor-run: teams should test on their own Saudi tasks with native raters.
2. Pending edits:
   - skills/saudi-context/references/business/operations.md: eligible workers can request final exit themselves after the contract ends; the employer pays Iqama and work-permit fees (Labour Law art. 40). Check research/reports/verification-2026-10-24.md rows 1.2b and 1.5b.
   - skills/saudi-context/references/sectors/real-estate.md: Sakani rows 2.4a–c.
   - skills/saudi-context/references/localization/fields/contact-and-address.md: cite api.address.gov.sa.
3. Add routes in skills/saudi-context/SKILL.md for the sector guides in this assignment. Preserve routes to other guides already in the file. Update README coverage and files, add a CHANGELOG entry for 2026-10-25, and update research/coverage-gaps.md.
4. Check relative links, run both field validators with `--test`, and run `git diff --check`.
5. Build the review PDF at the destination specified for this run.
6. Commit with a clear message, staging only the changes made for this handoff. Do NOT push.
