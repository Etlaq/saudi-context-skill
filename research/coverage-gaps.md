# Coverage gaps and verification backlog

Maintainers only. What the skill does not yet cover well, what was written without live confirmation, and where to verify it. Updated 24 Oct 2026 after the expansion that added the country primer, everyday life, government services, Islam in practice, consumer apps, Vision 2030, glossary and developer resources.

## Why some content is unconfirmed

The October 2026 expansion ran after the session's web-search budget was spent. Writers used direct fetches of known official URLs only. Many Saudi government sites block or challenge foreign traffic (my.gov.sa, vision2030.gov.sa, pif.gov.sa, alifta.gov.sa, absher.sa services, saher.gov.sa, sakani.sa, visa portals, laws.boe.gov.sa intermittently). Claims behind those failures are labelled **unverified** in the references. A pass from a Saudi IP with search available would confirm most of them quickly.

## Verification backlog (highest value first)

| Area | What to confirm | Where | Changes |
|---|---|---|---|
| Government services | Absher steps and eligibility for exit/re-entry, family visit visa, dependants; Saher payment and discounts; Premium Residency tiers; foreign licence conversion | absher.sa, saher.gov.sa, sapr.gov.sa, moi.gov.sa | Yearly or on policy change |
| Social support | Citizen's Account, social security, job-search allowance criteria | ca.gov.sa, sbis.hrsd.gov.sa, hrdf.org.sa | Yearly |
| Islam in practice | 2010 royal order on fatwa; Madinah restricted-area scope; any legal penalty for public eating in Ramadan; SFDA halal import scope; AAOIFI adoption by SAMA | alifta.gov.sa, laws.boe.gov.sa, sfda.gov.sa, sama.gov.sa | Rarely |
| Vision 2030 | Current VRP list and Arabic names; KPI targets; The Line's revised scope; Expo 2030 dates; PIF stakes | vision2030.gov.sa, pif.gov.sa, bie-paris.org | Programme changes every few years |
| Everyday life | Riyadh Metro lines and dates; MVNO list; SIM-per-ID limits; fuel prices; electricity company's current brand; scholarship programme form | rcrc.gov.sa, cst.gov.sa, aramco.com, se.com.sa, moe.gov.sa | Prices monthly to yearly |
| Country primer | Sept 2022 Crown Prince as PM order (SPA); plug type and voltage; 911 rollout | spa.gov.sa, saso.gov.sa | Rarely |
| Consumer apps | Status and ownership of Keeta, Ninja, Nana, Jeeny, Bolt, Barq, Vision Bank, Saudi Digital Bank, Riyadh Air launch, Careem ownership | App stores, company sites, SAMA licensed entities | Quarterly |
| Glossary | Native review of [verify] terms (مقاضي، كشتة، عزومة، وايت، معقّب، Arabizi 6/8/9) | Native Saudi reviewer | Rarely |
| Capital markets | 49% cap review outcome; CMA foreign-market dealing rules (draft due 1 Nov 2026); IPO underwriting proposals | cma.gov.sa | Monthly in 2026 |
| Legal | Enforcement Law M/237 in force (~28 Oct 2026); Copyright Law on BOE; consumer protection and AI law drafts on Istitlaa | laws.boe.gov.sa, uqn.gov.sa, istitlaa.ncc.gov.sa | Monthly |
| Research gaps | Arbitration Law details, merger thresholds, AML DNFBP list, translation-office licensing | laws.boe.gov.sa, gac.gov.sa, safiu.gov.sa | Rarely |

## Topics not yet covered (candidates for new modules)

- **Healthcare as a sector:** MOH and the health clusters, NPHIES beyond fields, licensing of clinics and telehealth, SFDA medical devices (partly in marketing).
- **Education as a sector:** private school licensing, edtech rules, ETEC, university admissions (Qiyas).
- **Transport and logistics as a sector:** TGA licensing for delivery fleets, last-mile rules, customs brokers.
- **Energy and utilities for business:** commercial tariffs, solar rooftop rules.
- **Employment details:** wage protection edge cases, occupational safety (summer midday work ban dates), domestic workers (Musaned).
- **Media and publishing:** GAMR licensing for media outlets, podcasts and film permits; censorship classifications.
- **Accessibility law:** Persons with Disabilities law, Authority for the Care of Persons with Disabilities guidance, beyond WCAG targets.
- **Gulf and cross-border:** GCC customs union, VAT in GCC states (kept minimal by design).
- **Arabic speech technology:** Saudi-dialect ASR/TTS vendors and quality (partly in content-production).
- **Datasets:** no machine-readable datasets ship yet beyond the scripts; candidates are a holidays-by-year file (with provisional flags), a regions and cities file with Arabic and English names, and a bank-code map. Each needs an owner and a refresh routine before shipping.

## Native review still needed

All Arabic examples, dialect tables, glossary terms and seasonal lines marked [verify]. See README and the examples.

## Validation

Scenario tests live in `tests/agent-scenarios.md`. Script tests run with the scripts' `--test` flags. Record each run's results under `research/reports/`.
