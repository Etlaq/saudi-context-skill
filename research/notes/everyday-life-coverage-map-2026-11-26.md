# Everyday-life coverage map, 26 Nov 2026

Scope: what an agent may be asked about Saudi life, what the repo covers now, and which new guides to write. Benchmark: [food-delivery-safety.md](../../skills/saudi-context/references/sectors/food-delivery-safety.md), which has a quick answer, dated primary-source claims, a citation file and a claim register ([food-delivery-claims.md](../../skills/saudi-context/evidence/food-delivery-claims.md)).

Method: read the router ([SKILL.md](../../skills/saudi-context/SKILL.md)) and the headings of every daily-life guide. Then grepped every area. Paths below are under `skills/saudi-context/references/`. Ratings:

- **none**: no guidance, only incidental mentions.
- **thin**: a pointer or a line or two, with no decision guide, no consumer steps and no primary-source claims.
- **ok**: a decision guide plus dated sources.

No area is rated above "ok". Only food-delivery safety meets the benchmark. Grep line numbers come from this session. "No hit" means no substantive hit, not a proof of absence.

Key observation: the existing daily-life files are **product-and-copy oriented**. Examples: `core/everyday-life.md` is written for localisers, and `core/government-services.md` is a routing table of Absher paths. They explain what things are called and where to click. They rarely explain **rights, deadlines, penalties or what to do when something goes wrong**. That is where wrong or harmful answers come from.

## 1. Coverage by area

| # | Area | Audience | Coverage | Where (file:line) and what is missing |
|---|---|---|---|---|
| 1 | Renting, Ejar, tenant rights, eviction | R, B | thin to ok | `sectors/real-estate.md` Ejar and leasing (L45); `core/everyday-life.md` Housing (L48-56) is vocabulary only. Missing: tenant-side rights, deposit, dispute route, eviction, the Riyadh rent freeze from a tenant's view. |
| 2 | Buying property, title deeds, foreign ownership | R, C, B | thin to ok | `sectors/real-estate.md` L56 non-Saudi ownership, L63 Sakani. It is written for operators, not for a buyer. |
| 3 | Utilities (power, water, SADAD) | R | ok for names | `core/everyday-life.md` L31-37. Missing: disputes, estimated bills, disconnection, summer tariffs, a tenant moving out. `business/energy-utilities.md` is B2B. |
| 4 | Telecom, SIM, home internet | R, V | ok | `core/everyday-life.md` L39-46. SIM cap is marked unverified there. |
| 5 | Marriage, divorce, custody, maintenance | C, R | **none** | Only a routing line, `compliance/legal-system.md` L20 ("Personal status court"). `core/islam-in-practice.md` covers ruling vs custom, not procedure. No guide on marriage contract, Maazoun, mahr, khul, custody or alimony procedure, or non-Saudi/non-Muslim spouses. |
| 6 | Births, birth registration, newborn documents | C, R | **none** | Only attestation of birth certificates, `business/official-documents.md` L54. No guide on registration deadlines, nationality of the child or iqama for newborns. |
| 7 | Deaths, funerals, burial, repatriation of remains | R, V | **none** | No guide on death notification or certificate, burial customs or rules, or repatriating remains. |
| 8 | Inheritance, wills, guardianship | C, R, B | **none** | Only `compliance/legal-system.md` L20. Faraid, non-Muslim heirs, bank accounts of the deceased and iqama cancellation are all missing. |
| 9 | Health insurance (CCHI), care access, claims | R, V | thin | `core/everyday-life.md` L70-72; `sectors/healthcare.md` is licensing and telehealth for operators (L35-53). No guide on mandatory cover, what the policy must cover, claim rejection or the complaint route. |
| 10 | Vaccination, pharmacy, medicines rules | R, V | **none** to thin | Vaccination only via Sehhaty mentions (`core/everyday-life.md` L24, L70). Missing: the travel and Hajj/Umrah vaccine requirements, medicine import limits, controlled and prescription drugs, pharmacy sales rules. Medicine import is a high-risk traveller question. |
| 11 | Mental health, emergencies, crisis lines | R, C | **none** | `localization/fields/contact-and-address.md` L54-57 holds 911/997/998/993 for form design only. No consumer guidance. |
| 12 | Emergencies: 911/997/998/999/993/937 | all | thin | `localization/fields/contact-and-address.md` L54-57. `food-delivery-safety.md` uses 997/911 for one case. Needs a single owner guide: which number, which agency, when to use it, how to report from a phone without a Saudi SIM. |
| 13 | Schools, curriculum, enrolment, universities | R, C | thin | `sectors/education.md` is private schools and e-learning (L27-40); `core/everyday-life.md` L76. Missing: enrolment for expat children, Noor/Madrasati, school calendar, scholarships, degree equivalency. |
| 14 | Driving licence, traffic fines, accidents, vehicle registration | R, C, V | ok to thin | `core/government-services.md` L65-73 is the best coverage: Saher discounts, objection window, registration. Missing: licence conversion or foreign licence for visitors, accident procedure (Najm), penalty schedule, insurance. |
| 15 | Public transport (metro, bus, rail) | R, V | thin to ok | `core/everyday-life.md` L58-65 has Riyadh Metro fares and opening dates. Missing: Jeddah, Dammam, Makkah/Madinah bus, rail booking and ticket refunds. |
| 16 | Air travel, passenger rights, airports | V, R | **none** | GACA appears only as a directory row, `core/government-directory.md` L77. No guide on air passenger protection, delay compensation or baggage rules. |
| 17 | Banking, cards, consumer credit, SIMAH | R, C | thin | `sectors/fintech.md` is for operators (BNPL, L47, L75). Missing: opening an account as a resident, credit score, loan default, travel ban and enforcement for personal debt. |
| 18 | Remittance | R | thin | Only passing mentions. Missing: licensed channels, fees, the limits on sending money out, and fraud. |
| 19 | Scams, fraud, impersonation, phishing | all | **thin** | `core/government-services.md` L72 has "never pay through a link" for fines only. `sectors/fintech.md` L47 and L75 are for operators. No victim-side guide covering Absher or bank phishing, fake fine SMS, marketplace fraud or reporting channels. |
| 20 | Consumer rights, returns, complaints | R, V | thin to ok | `business/sales-ecommerce.md` L35-38 (7-day withdrawal marked verify; Balagh Tijari app and 1900 hotline). Written for sellers. No consumer-side guide: warranty, defects, refunds, price display. |
| 21 | Shopping, markets, VAT refund for visitors | V | thin | Only the sellers' side. |
| 22 | Domestic workers (household employer and worker) | R | thin | `business/operations.md` L21 and `core/government-services.md` L59-60 point to Musaned. Missing: contract, wages, rest, runaway reports, transfer, worker's own complaint channel. High harm potential in both directions. |
| 23 | Employees' labour rights, contracts, end of service | R, C | thin to ok | `business/operations.md` L14, L55 (EOSB formula, Qiwa). Written for the employer. Missing: probation, notice, termination, wage delay, Wage Protection System, labour office and court complaint process, transfer of sponsorship. |
| 24 | Iqama, visas, residency, exit/re-entry, Absher | R, V | ok | `core/government-services.md` L53-106 ok for routing. Visitor rules in `sectors/tourism-hospitality.md` L47. Missing: overstays, penalties, visa types, who can sponsor whom (premium residency and dependants). |
| 25 | Zakat, tax, personal obligations | R, B | thin | `compliance/tax-einvoicing.md` is for business. Individuals: zakat on citizens' wealth, VAT and no personal income tax: not in a consumer guide. |
| 26 | Charity, donations, volunteering | all | thin | Only campaign angles: `business/marketing.md` and `examples/ramadan-campaign.md`. Missing: licensed charities, donation platforms (Ehsan), fundraising rules, the ban on unlicensed collection. |
| 27 | Sports and football, stadiums, tickets | R, V | thin | `core/everyday-life.md` L99-104, `business/events.md`. Missing: ticketing platforms, stadium rules, fan conduct. |
| 28 | Entertainment, events, tickets, age limits | R, V | ok for operators | `business/events.md` incl. Public Decency, L124. No consumer guide. |
| 29 | Public conduct, dress, photography, decency | V, R | thin to ok | `business/business-culture.md` L50-51 and `business/cultural-differences.md` L169-186. Written for content creators. Missing: a traveller version with the 2019 Public Decency regulation's actual items and a dated claim register. |
| 30 | Alcohol, drugs, vaping, tobacco, customs | V, R | thin | `core/islam-in-practice.md`, `business/business-culture.md`. High legal risk for visitors; customs and narcotics penalties are not covered. |
| 31 | Hosting, guest etiquette, coffee, dates | all | thin | `core/everyday-life.md` L83-97; `business/business-culture.md`. Dated claims are rarely needed. |
| 32 | Food, restaurants, halal, allergens | R, V | ok | `sectors/food-and-beverage.md`; `sectors/food-delivery-safety.md` is the benchmark. |
| 33 | Weather safety: heat, floods, dust, rain | R, V | thin | `business/events.md`, `core/calendar-time.md` mention weather; `research/notes/events-weather-2026-11-13.md` exists but is not a consumer guide. Missing: NCM alert levels, Civil Defense guidance, midday outdoor work ban for workers, flash-flood driving. |
| 34 | Pets, animals, veterinary | R, V | **none** | No hit for pets or import. Missing: dog and cat import, public rules on dogs, municipal rules, animal cruelty. |
| 35 | Social media, cyber law, defamation | all | thin to ok | `compliance/legal-system.md` L169 (Anti-Cyber Crime Law), `business/content-production.md` L10, L90. Missing: a user-side guide on what gets reported, review and posting risk, and what to do if accused or harassed. |
| 36 | Privacy at home, CCTV, photographing neighbours | R | thin | `compliance/data-protection.md` is PDPL for business. No domestic CCTV or neighbour guide. |
| 37 | Noise, neighbours, building rules, shared housing | R | **none** | No hit. Balady covers municipal services (`core/government-services.md` L91-95). |
| 38 | Hajj, Umrah, Madinah and Makkah visits | V | ok | `sectors/tourism-hospitality.md` L51. Operator-centred. Nusuk, permits and health requirements need a visitor guide. |
| 39 | Social support, disability, elderly | C, R | thin | `core/government-services.md` L82-89 (means-tested, citizens). Disability and elderly services are not covered. |
| 40 | Pension and social insurance (GOSI) | R, C | thin | Mentioned in `business/operations.md`; no guide for employees. |
| 41 | Police, courts, arrest and detention, legal help | R, V | thin | `compliance/legal-system.md` L101-115 (courts, Najiz). Missing: what happens after a police report or arrest, the right to a lawyer, travel bans, how a visitor gets consular help. |
| 42 | Starting and closing a small business | B | ok | `business/operations.md`, `business/company-ownership.md`. |

Audience key: R = resident, C = citizen, V = visitor, B = business. Areas 1-42 span the 40 areas in the brief plus missing ones I added: scams (19), travel bans and police (41), mental health (11), social insurance (40), disability (39), noise and neighbours (37), substances and customs (30).

## 2. Gaps ranked

Score: need (N) x risk of a wrong or harmful answer (H), each 1-3. Both are my judgement.

| Rank | Gap | N | H | Why |
|---|---|---|---|---|
| 1 | Scams and fraud, victim side (19) | 3 | 3 | Frequent, time-critical (money moves in minutes), and agents may repeat a scammer's link or instruction. |
| 2 | Emergencies and safety numbers (11, 12) | 3 | 3 | A wrong number or delay costs lives. Today the numbers live only in a form-design file. |
| 3 | Employee and domestic-worker rights (22, 23) | 3 | 3 | Large resident population, wage and passport disputes, strong penalties both ways. Existing material is employer-facing. |
| 4 | Family law: marriage, divorce, custody (5) | 3 | 3 | High volume; answers differ by nationality, religion and school of law, so agents tend to guess. |
| 5 | Death, funeral, repatriation and inheritance (7, 8) | 2 | 3 | Rare but urgent and emotional. Deadlines for burial and for the iqama and bank account are unknown to most agents. |
| 6 | Visitor legal risk: drugs, medicines, customs, alcohol, conduct (10, 29, 30, 41) | 3 | 3 | Penalties are severe and visitors do not know the rules. Medicine import is the commonest trap. |
| 7 | Renting and tenant rights (1) | 3 | 2 | The most common housing question; existing guide is operator-facing. |
| 8 | Health insurance and care access (9) | 3 | 2 | CCHI rules, claim rejection, and the emergency-care rule. |
| 9 | Consumer rights, returns, complaints, air passenger rights (16, 20) | 3 | 2 | Frequent; the sellers' guide cannot be read backwards safely. |
| 10 | Traffic: accidents, licences, foreign licences (14) | 3 | 2 | Partly covered; the accident process and visitors' licence are missing. |
| 11 | Weather and heat safety (33) | 2 | 3 | Heat illness, flash floods and midday work rules. Linked to health risk like the delivery work. |
| 12 | Banking, credit and personal debt, remittance (17, 18) | 3 | 2 | Debt enforcement and travel-ban consequences are poorly known. |
| 13 | Schools for expat children and degree recognition (13) | 3 | 1 | High need, moderate risk. |
| 14 | Charity and donation rules, Zakat for individuals (25, 26) | 2 | 2 | Unlicensed collection is an offence; Ramadan peak. |
| 15 | Vaccination and Hajj/Umrah health requirements (10, 38) | 2 | 2 | Seasonal. |
| 16 | Pets (34), neighbours and noise (37), CCTV (36) | 1 | 1 | Low volume, low harm. Small guides or sections. |

Top 12: scams; emergency numbers; employee and domestic-worker rights; family law; death and inheritance; visitor legal risk (drugs, medicines, customs); tenant rights; health insurance; consumer and air-passenger rights; traffic accidents and licences; heat and weather safety; banking, debt and remittance.

## 3. Proposed new guides (10)

Common rules, from the benchmark:

- Open with a "Quick answer".
- Date every claim and use primary Saudi sources, with the evidence label from `core/sources.md`.
- Write a citation companion and link it, as AGENTS.md requires.
- Link from SKILL.md.
- Update the changelog.
- Take the consumer's side, not the seller's.
- Where a rule depends on nationality, religion or facts the user has not given, say so and ask.
- No Vision 2030 framing, no exaggeration of Saudi-ness.

A claim register (`evidence/<name>-claims.md`, as for food delivery) is proposed where one wrong figure, deadline or penalty could harm someone.

### core/

| Path | Scope | Primary authorities | Register |
|---|---|---|---|
| `core/emergencies-and-safety.md` | Which number for which emergency (911, 997, 998, 993, 937, 920033360 etc.), calling from abroad or without a SIM, what to say, Kingdom-wide vs region-specific coverage, the 997/911 split. Single owner for numbers; the field guide links here. | MOI, Saudi Red Crescent Authority, Civil Defense (998.gov.sa), MOH, NCMH | **Yes**, since numbers and coverage are dated. |
| `core/family-law-and-life-events.md` | Marriage contract and registration, divorce types, custody and maintenance, births and registration, deaths and burial, inheritance outline, who is covered (Saudi / resident / non-Muslim). Procedure and routing, not legal advice. | MoJ (Najiz, Maazoun), MOI civil affairs, courts, MOFA | **Yes** |
| `core/weather-and-heat-safety.md` | NCM alert levels, heat illness, flash floods, dust, midday outdoor work ban, driving in floods, where to get alerts. | NCM, NCEC, Civil Defense, MHRSD, MOH | **Yes** |

Split family law into two guides if it exceeds ~250 lines. Inheritance and death would then become their own file.

### compliance/

| Path | Scope | Primary authorities | Register |
|---|---|---|---|
| `compliance/scams-and-fraud.md` | Victim-side steps for bank/Absher/fine phishing, fake delivery and marketplace fraud, OTP rules, how to report and freeze, what an agent must never repeat. | SAMA, National Cybersecurity Authority, MOI, Public Prosecution, CST, the banks' fraud pages | **Yes** |
| `compliance/visitor-legal-risk.md` | Narcotics and medicine import, alcohol, customs, public decency, photography, drones, online posts, detention and consular help. Dated penalty ranges only from primary text. | ZATCA customs, SFDA, MOI, Public Decency regulation text, Bureau of Experts, MoJ | **Yes** |
| `compliance/consumer-rights.md` | Returns, warranty, e-commerce and price display, complaint routes, air passenger rights, bank and telecom complaints. Takes the consumer's side. | Ministry of Commerce, GACA, SAMA, CST, SFDA, GAC (General Authority for Competition) | **Yes** |

### sectors/

| Path | Scope | Primary authorities | Register |
|---|---|---|---|
| `sectors/tenant-and-housing-rights.md` | Renting through Ejar, deposits, repairs, early exit, eviction, rent freeze, utility handover; buying, with title-deed checks. Tenant and buyer side, links to `sectors/real-estate.md` for operators. | REGA, Ejar, Najiz, MOMAH, NWC and Saudi Energy | **Yes** |
| `sectors/health-insurance-and-care.md` | Mandatory insurance, emergency treatment rule, claim rejection, pharmacy and prescription rules, vaccinations, travel health requirements. Consumer side; links to `sectors/healthcare.md`. | CCHI, MOH, SFDA, Saudi Public Health Authority (Weqaya) | **Yes** |

### business/ (employment is a household and employer topic)

| Path | Scope | Primary authorities | Register |
|---|---|---|---|
| `business/employment-rights-and-domestic-workers.md` | Employee view: contract types, probation, wages and the Wage Protection System, notice and termination, EOSB, transfer, complaint route; and household employer and worker duties under the Domestic Workers regulation. Counterpart to `business/operations.md`. | MHRSD, Qiwa, Musaned, labour courts, GOSI | **Yes** |

Not proposed now (fold into existing files or a later pass): traffic accidents and foreign licences, extend `core/government-services.md`; banking, debt and remittance, extend `sectors/fintech.md` or add `compliance/personal-finance.md`; schools for expat children, extend `sectors/education.md`; charity rules; pets; neighbours; vaccination. These carry less risk.

## 4. Order of work and risks

1. `emergencies-and-safety`, `scams-and-fraud`, `employment-rights-and-domestic-workers`, `family-law-and-life-events`. These have the highest harm and a clear source base.
2. `visitor-legal-risk`, `tenant-and-housing-rights`, `health-insurance-and-care`, `consumer-rights`.
3. `weather-and-heat-safety`, then the folded items.

Risks:

- Many Saudi laws have been replaced or amended recently (Civil Transactions Law, Personal Status Law, Enforcement Law). Check "in force" via `compliance/legal-system.md` before relying on any article.
- Penalty figures are the point agents get wrong most. Quote them only from the regulation's official text on Bureau of Experts, Umm Al-Qura or the authority site. Otherwise mark them as unverified and do not quote them.
- Arabic wording of any consumer-facing text needs the native-review flag. Add new terms to [the review sheet](../native-review-sheet.md).
- Per AGENTS.md, each new guide needs a router entry, a citation companion, an agent-scenario test with a report in `research/reports/`, and a changelog entry.
