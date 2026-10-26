# Coverage gaps and verification backlog

Maintainers only. What the skill does not yet cover well, what was written without live confirmation, and where to verify it. Updated 25 Oct 2026: the expanded healthcare, education, transport and logistics, and media modules are now routed. Verification is partial; the latest evidence is in `research/reports/verification-2026-10-24.md`, `research/reports/currency-review-2026-10-25.md` and `research/reports/Arabic LLM landscape October 2026.md`.

## Why some content is unconfirmed

The October 2026 expansion ran after the session's web-search budget was spent. Writers used direct fetches of known official URLs only. Many Saudi government sites block or challenge foreign traffic (my.gov.sa, vision2030.gov.sa, pif.gov.sa, alifta.gov.sa, absher.sa services, saher.gov.sa, sakani.sa, visa portals, laws.boe.gov.sa intermittently). Claims behind those failures are labelled **unverified** in the references. A pass from a Saudi IP with search available would confirm most of them quickly.

## Verification backlog (highest value first)

| Area | What to confirm | Where | Changes |
|---|---|---|---|
| Government services | Family-visit visa entry and stay conditions; the foreign-licence recognition list; dependant-levy changes; Najm accident-attendance scope; current Premium Residency product eligibility beyond the published tiers | absher.sa, saher.gov.sa, pr.gov.sa, moi.gov.sa | Yearly or on policy change |
| Social support | Remaining Citizen's Account criteria; live product eligibility beyond the verified statutory exceptions and published job-search allowance payment schedule | ca.gov.sa, sbis.hrsd.gov.sa | Yearly |
| Islam in practice | 2010 royal order on fatwa; any legal penalty for public eating in Ramadan; SFDA halal import scope; AAOIFI adoption by SAMA | alifta.gov.sa, laws.boe.gov.sa, sfda.gov.sa, sama.gov.sa | Rarely |
| Vision 2030 | The Line's revised scope; club ownership changes; renewables and hydrogen targets | vision2030.gov.sa, pif.gov.sa, spa.gov.sa | Programme changes every few years |
| Everyday life | SIM-per-ID caps; scholarship programme form | cst.gov.sa, moe.gov.sa | Yearly |
| Country primer | Madinah entry boundary for non-Muslims | spa.gov.sa, official announcements | Rarely |
| Consumer apps | Periodic refresh of operator status, ownership and Saudi availability; earlier source checks do not establish future status | App stores, company sites | Quarterly |
| Glossary | Native review of [verify] terms (مقاضي، كشتة، عزومة، وايت، معقّب، Arabizi 6/8/9) | Native Saudi reviewer | Rarely |
| Capital markets | Final adoption of pending drafts (foreign-market dealing rules, IPO underwriting) and any ownership-cap change; proposed dates stay conditional until adopted | cma.gov.sa | Monthly in 2026 |
| Legal | Enforcement Law M/237 and procurement-law commencement; final status of consumer-protection and AI law drafts on Istitlaa | laws.boe.gov.sa, uqn.gov.sa, istitlaa.ncc.gov.sa | Monthly |
| Arabic models | Current BALSAM leaderboard tables, OALL refresh, exact checkpoint licences and actual Saudi endpoint processing locations | benchmarks.ksaa.gov.sa, huggingface.co/spaces/OALL/Open-Arabic-LLM-Leaderboard; research report for access limits | Quarterly |
| Tax and excise | Reconcile Arabic/English Wave 25 deadline wording and conflicting sweetened-drink FAQ summaries; retain the owner file's source caveats | zatca.gov.sa | On source update |
| Research gaps | Arbitration Law details, merger thresholds, AML DNFBP list, translation-office licensing | laws.boe.gov.sa, gac.gov.sa, safiu.gov.sa | Rarely |

## Covered, but incomplete

Unresolved areas carried over from each module's own Sources section.

- **Healthcare:** per-hospital cluster transfer dates, the telecare annex's commencement date, SCFHS classification steps, health-data hosting rules.
- **Education:** NeLC commencement date, private-school fee rules, international-school curriculum approval, licensing scope for school software and tutoring marketplaces.
- **Transport and logistics:** implementing-regulation commencement date, regional rollout of driver rules, own-fleet and parcel-courier licensing, freight.
- **Media:** fees and documents for each GAMR service, aerial-filming permits, start dates of the podcast and games services.
- **Employment:** domestic workers (Musaned) and the midday sun ban are now covered in operations; remaining gaps are wage-protection edge cases and detailed occupational-safety duties.
- **Accessibility:** the disability law and launch guidance exist; remaining gaps are private-sector scope and sector-specific requirements.

## Topics not yet covered (candidates for new modules)

- **Energy and utilities for business:** commercial tariffs, solar rooftop rules.
- **Gulf and cross-border:** GCC customs union, VAT in GCC states (kept minimal by design).
- **Arabic speech technology:** Saudi-dialect ASR/TTS vendors and quality (partly in content-production).
- **Datasets:** no machine-readable datasets ship yet beyond the scripts; candidates are a holidays-by-year file (with provisional flags), a regions and cities file with Arabic and English names, and a bank-code map. Each needs an owner and a refresh routine before shipping.

## Native review still needed

All Arabic examples, dialect tables, glossary terms and seasonal lines marked [verify]. See README and the examples.

## Validation

Scenario tests live in `tests/agent-scenarios.md`. Script tests run with the scripts' `--test` flags. Record each run's results under `research/reports/`.
