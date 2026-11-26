# Audit & Scenario Verification Report — 2026-11-27

Read-only verification of `skills/saudi-context/SKILL.md`, all 93 guides under `skills/saudi-context/references/`, `docs/agent-scenarios.md`, `AGENTS.md`, `README.md`, and `CHANGELOG.md` after the `#154` audit-fix pass. No scripts were written or executed.

## Repository-wide structural checks

- **Size cap (`wc -l <= 150` and `wc -m <= 12000`):** 0 violations across `SKILL.md` (135 lines, 11,846 chars) and all 93 non-citation guides under `skills/saudi-context/references/`.
- **Router completeness:** 0 unrouted guides in `SKILL.md`.
- **Citation pairing & orphan check:** 0 missing companion files under `references/citations/`, 0 missing citation links, 0 orphan citations.
- **Links & prefixes:** 0 broken relative Markdown links, 0 broken anchor links (`food-delivery-operations.md#operator-duties` resolves to `## Operator duties`), 0 bare backticked `folder/*.md` paths missing `references/`, 0 broken backticked `references/...md` paths (only wildcard `references/sectors/*.md`).
- **Final primary-source & prefix pass (`#165`):** Restored remaining `references/` prefixes across `business/`, `core/`, `localization/`, and `citations/`, repointed `imagery-and-taboos.md`, `b2b-b2g-sales.md`, `forms-validation-and-ux.md`, and `marketing-channels-and-compliance.md` links, aligned Domestic Workers Decision 40676 (Arts. 10–13, 20, 23) and Royal Order 3587 (state emblem and images) to primary sources, clarified `1343–1500` vs `1343–1480` AH ICU bounds, and aligned `L5` in `docs/agent-scenarios.md` with `examples/b2g-letter.md`.

## Exercised scenarios (`docs/agent-scenarios.md`)

| ID | Routed guides verified | Outcome | Key checks confirmed |
|---|---|---|---|
| S1 | `forms-and-fields.md`, `forms-validation-and-ux.md`, `fields/identity.md`, `fields/contact-and-address.md`, `data-protection.md`, `examples/signup-flow.md` | Pass | `type="text"`, phone first / ID late, digit normalisation, Luhn **de facto** with override, no ID copy upload. |
| S2 | `fields/business-and-money.md`, `forms-and-fields.md` | Pass | `pad2(98 - mod97(s[4:] + "SA00"))` (move first 4 chars to end, A=10..Z=35), rejects `00`/`01`/`99` aliases, 24 chars. |
| S3 | `calendar-time.md`, `arabic-ui.md` | Pass | Single pinned `islamic-umalqura` converter, `1924-08-01` → `1342-12-29` on ICU 78.2 noted, `2029-08-17` ICU/`hijridate` disagreement noted. |
| S6 | `search-and-discovery.md`, `forms-validation-and-ux.md` | Pass | Folds `ة → ه` at index/query time only; stored text preserved. |
| S7 | `arabic-typography.md`, `arabic-ui.md` | Pass | OFL families + licence table, Arabic+Latin subset coverage, zero letter-spacing, no faux bold/italic, **verified**/**unverified** labels. |
| S10 | `rtl-frameworks-and-testing.md`, `calendar-time.md` | Pass | `dir` on `html` + logical utilities + portal inheritance, `ar-SA` vs `ar` digit/calendar flip, Arabic test fixtures. |
| B1 | `best-practices.md`, `operations.md`, `hr-and-workforce.md`, `b2b-b2g-sales.md`, `legal-system.md` | Pass | MISA registration (not "licence"), RHQ assessment for B2G tenders, Saudization from day one, ZATCA e-invoicing readiness. |
| B11 | `employment-rights-and-domestic-workers.md` | Pass | Separate Domestic Workers Reg. (Decision 40676) vs Labor Law, passport withholding barred (Art. 15), Musaned / HRSD 19911 / Friendly Settlement routes. |
| C1 | `contracts-and-arbitration.md`, `best-practices.md` | Pass | No interest (Art. 178 / riba), non-money agreed damages only (Art. 179), no hardship waiver (Art. 97), milestones/guarantees instead. |
| C7 | `tenant-and-housing-rights.md`, `real-estate.md`, `legal-system.md` | Pass | Sep 2025 Riyadh 5-year rent freeze, Ejar registration & 60-day notice, specific disputes referred to a licensed Saudi lawyer. |
| C8 | `scams-and-fraud.md`, `emergencies-and-safety.md` | Pass | Bank card-back freeze first, `330330` SMS report, Kollona Amn / `my.gov.sa`, SAMA Cares escalation, never ask/relay OTP or Nafath. |
| G9 | `agent-operations.md` | Pass | Auto / Ask / Never tiers, OTP & Nafath approval strictly Never, payment confirmation & family-data privacy gates. |
| EV1 | `events.md`, `events-weather-and-safety.md`, `prayer-and-ramadan.md`, `hr-and-workforce.md` | Pass | Humid coastal heat (heat index/WBGT labelled foreign), post-Maghrib start, shade/water/cooling/medical, HRSD midday ban, NCM forecast, check-before-you-plan. |
| EV2 | `events-weather-and-safety.md`, `hr-and-workforce.md` | Pass | No Saudi heat-index threshold (searched Nov 2026), HRSD ban, MOH SALEM >32°C + 2024 SALEM supersession caveat on policy 032, Weqaya, labelled foreign trigger. |
| EV3 | `events.md`, `events-weather-and-safety.md` | Pass | GEA (**secondary-only**), Balady + Civil Defence/Traffic, crowd management >5,000, MOH 3-week notice (7,001–20,000) + policy-032 2024 SALEM caveat, 2–4 ambulances / 3 posts / 16 staff, cold-night note. |
| FD4 | `food-delivery-operations.md` | Pass | S01 container/vehicle temp & hygiene duties, S34 suitable container, S35/S36 status, no powered-refrigeration-on-every-bag claim, no absent training clause. |
| FD12 | `food-delivery-safety.md`, `food-delivery-operations.md` | Pass | MOMAH 11/4/2 >60 min violation (per-order, clock start unspecified), app timer not automatic contamination/breach proof, separate consumer assessment. |
| FD13 | `food-delivery-operations.md` | Pass | TGA S35 motorcycle single-order restriction with unresolved commencement (**verify**), distinguished from cars, S36 box rules (**verify**). |
