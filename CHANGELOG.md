# Changelog

One entry per change set, newest first. Several agents (Claude, Codex, GPT) work on this repo: run one editing session at a time, read this file and `git log` before starting, and add an entry when you finish.

## 2026-10-27

- Content cut (Claude sub-agents): repeated rules across files replaced by pointers to their owner (details moved to the owner first), padding and repeated caveats removed, and source-fetch narration (HTTP errors, blocked-from-abroad notes, check dates) moved from Sources sections to `research/reports/source-access-log-A..G.md`; every citation and URL stays. A repo-wide guard confirmed no URL, Arabic string, heading or number left the repo, and each dropped label copy still labels its claim in the owner file (one exception: a sick-leave line replaced by a pointer to the more precise Seha rule). Fixed a ksavisa.sa conflict between government-directory and government-services.

## 2026-10-26

- Simplify and humanize pass over `SKILL.md` and all references (Codex, Devin, then Claude sub-agents): shorter sentences, plainer wording, padding and repeated rules cut, AI-style phrasing removed. About 3% fewer words (128.0k to 124.1k); earlier passes had already removed most padding. A guard script confirmed no claim label, figure, URL, Arabic string, path or H1/H2 was lost.
- Product research (from Etlaq's internal product-research spec, method only): new `references/business/product-research.md` (question map, Saudi-first benchmarking, rules by activity, evidence types, traceability) and `references/examples/product-brief.md`; per-screen state and copy inventory in `forms-and-fields.md`; PSP-checkout line in `fintech.md`; scenarios B8–B9. Platform engineering parts of the spec were left out.
- Kimi audit fixes: G1 no longer requires Nafath; scenarios pass only when every Pass item is met; launch checklist scoped to bilingual and enabled features; DPIA conditional on Art. 25 triggers; B2B ex-VAT pricing allowed when labelled; prayer-time shop rule keeps its secondary-only label; bank-name comments updated.
- Verification pass (Codex, gpt-6.1-sol): the Enforcement Law M/237 still starts 29 Oct 2026 (SPA); CMA drafts 4127 (foreign-market dealing) and 4123 (IPO underwriting) remain unadopted; procurement law and Microsoft's November region target unchanged. Madinah wording now cites eVisa terms §12.2 with no drawn perimeter; SFDA halal-import scope widened to poultry and gelatine; Riyadh Season date conflict recorded. Report: `research/reports/verification-2026-10-26.md`.
- New modules (Devin, reviewed): `references/language/speech-technology.md` (ASR/TTS vendors labelled secondary-only, Saudi eval recipe, cloning consent) and `references/business/energy-utilities.md` (SERA tariffs to 31 Dec 2026 and from 1 Jan 2027, connection fees, solar frameworks, NWC 2027 water tariff; key figures re-fetched from SERA, SPA and Saudi Energy). New `data/` with regions, IBAN bank codes and holidays 2026–2028 (2027–28 Eids provisional). Routed in `SKILL.md`, pointers added from content-production, calendar-time, lists and business-and-money. Report: `research/reports/new-modules-2026-10-26.md`.
- `research/native-review-sheet.md`: 39 Arabic items for a native Saudi reviewer.

- Compaction pass: `SKILL.md` cut 11.4 KB to 8.9 KB (routing as one-line entries, shorter checklist, trigger terms and scope qualifiers kept); references trimmed of intro prose, repeated Defaults and duplicate bullets, about 1% overall (806 KB to 795 KB across changed files). Labels, figures, citations, URLs, Arabic strings and H2 headings were checked against `HEAD` with a guard script; every flagged drop was restored or confirmed to survive elsewhere. Deeper cuts would need content removal and were not made. `SKILL.md` now tells agents to read each file's `## Sources` section (14% of reference text) only to verify or cite, which cuts per-task reading without removing evidence. Not a maintenance review; review date unchanged. PDF build was not verified (headless Chromium failed in the sandbox).

- Applied independent-review corrections: added the Gemini 4 Argon follow-up and corrected the legacy Gemini availability record; clarified source-specific freshness and the currency-review report's scope; restored qualified Labour Reform Initiative mobility and exit/re-entry detail; strengthened the Vision 2030 launch citation and Saudization phase attribution. Added unresolved tax-source conflicts to the backlog. Historical research retains its original findings beneath dated follow-ups. No validator code changed.

## 2026-10-25

- Currency review against official sources: recorded closed and upcoming CMA dates, confirmed pending Enforcement and procurement commencement, clarified ZATCA Wave 25 wording, and updated BNPL, Saudization, food-menu and real-estate advertising guidance. Confirmed government-service fees and conditions, officeholder history, event dates and current bank names; updated cloud and airline status. Kept unresolved claims and source conflicts labelled. Evidence, exact changes and remaining gaps: `research/reports/currency-review-2026-10-25.md`. No validator code changed.

- Finished the verification handoff: routed healthcare, education, transport/logistics and media; refreshed README coverage and the verification backlog. Added the Arabic LLM landscape report and dated developer guidance, retaining the frontier-closed preference as inferred maintainer judgement rather than a benchmark conclusion. Applied final-exit eligibility, employer-paid Iqama/work-permit fees, Sakani support and National Address API citations. No validator code changed.

## 2026-10-24

- **Coverage expansion:** new `references/core/country-primer.md`, `everyday-life.md`, `government-services.md`, `islam-in-practice.md`, `references/business/consumer-apps.md`, `vision-2030.md`, `references/language/glossary.md`, `references/localization/developer-resources.md`; router regrouped into five areas with progressive loading; validation scenarios in `tests/agent-scenarios.md`; gaps and verification backlog in `research/coverage-gaps.md`; regional assortment practice (from a Mukhtalif/Batroli podcast clip).

- **Final de-slop pass:** bold cut to hard rules and labels across business, sectors, compliance, core, localization and examples; shared labels consolidated per block; em dashes removed from prose; one-owner fixes (RHQ exception and commercial agency in sales-ecommerce; best-practices points to owners).

- **Audit, de-slop and new references (afternoon):** Codex audit A01–A16 (`research/reports/content-audit-2026-10-24.md`) and a parallel de-slop pass; new `references/sectors/capital-markets.md`, `references/business/company-ownership.md`, `references/compliance/legal-system.md`, `references/core/government-directory.md`, `references/business/official-documents.md` and `references/business/best-practices.md`, from the stocks, legal and culture research reports; Quran, tafsir and hadith remain MCP-first with التفسير الميسر as the default tafsir; Nafath link updated (portal inferred at iam.gov.sa).

- Audit and editorial review: [report](research/reports/content-audit-2026-10-24.md) records 16 findings and their corrections, supporting-research issues, source-access results and qualification limits. Simplified active prose, narrowed cultural and legal generalizations, aligned religious-text fallback and invoice/transfer examples, and corrected IBAN check digits and Python date validation. Documented ICU/hijridate disagreement and added reproducible evidence under `research/reports/audit-2026-10-24/`. Concurrent expansion beyond checkpoint `82435c4` remains separately identified in the report.

- **Culture research** (`research/reports/Saudi culture and differences 2026.md`, `research/reports/Saudi cultural behaviour patterns.md`) applied: new `references/business/cultural-differences.md`; updates to business culture, marketing, content production, copywriting, dialects, communication defaults, digital product launch, sales and operations; new checklist items.

- **Worked examples:** Ramadan campaign, landing page, sign-up flow, B2G letter, store policies (`references/examples/`).
- **New references:** `references/language/transcreation.md` (workflow, brand-voice template, termbase, Arabic plurals) and `references/sectors/` (food and beverage, real estate, tourism and hospitality, fintech).
- **Reference scripts:** `scripts/` (field validators, phone normaliser, Arabic search normaliser, amount parser, Hijri), with self-tests.
- **New sections:**
  - brand and visual direction; Arabic voice-over and subtitles (`content-production.md`);
  - subscriptions and BNPL placement (`sales-ecommerce.md`);
  - research with Saudi users (`marketing.md`).
- **Consistency fixes from the new files:** marketing vs transactional push register; one-segment OTP template; minister suffix «المحترم»; ID check-digit failure lets the user continue (flagged); search folds Persian ی/ک; Arabic plural ranges; SAMA cloud rule sourced to the SAMA Rulebook; finance and real-estate ad rules expanded; sugar-tier excise noted (secondary-only).
- **Manual evaluation:** 8 tasks; 8 routing and consistency fixes (`research/reports/manual-evaluation-2026-10.md`).
- **Codex audit (`research/reports/content-audit-2026-10-23.md`):** F01–F29 applied. Covers the expat contract term, EOSB, health insurance, PDPL lawful bases, transfers and ID copies, NPHIES, names, money precision, e-invoicing applicability, zakat, RHQ, the 2026 Copyright Law, Qafiyah and Nabati, and poetry tools.
- **More new references:** `religious-text.md` (Quran, tafsir and hadith via MCP), `content-production.md`, `search-and-discovery.md`, `digital-product-launch.md`, `tools.md`.
- **SMEs and startups** (`operations.md`); **performance marketing, B2B/LinkedIn, landing pages** (`marketing.md`).

## 2026-10-23

- Fixed the frontmatter: an HTML comment above `---` hid the skill's description.
- Bounded the maintenance note: agents flag a due update instead of rewriting the skill mid-task.
- Applied the findings from four reviewers and from GPT. Among them: MISA licence → registration, ID-image classification, Saudization dates, e-commerce return window, procurement law date, IBAN alphanumerics, plate wording, the slop-pass comma rule, honorifics, and the "neutral Saudi spoken" register name.
- Added Qafiyah (poetry reference and MCP) to `poetry.md`.

## 2026-10-20

- Initial skill, reorganised into `references/` subfolders; register renamed from "white Najdi"; monthly maintenance note.
