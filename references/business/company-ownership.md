# Company ownership and equity in Saudi Arabia

Equity in unlisted LLCs, joint stock companies (JSCs) and simplified joint stock companies (SJSCs): cap tables, share classes, transfers, registers, beneficial ownership, startup instruments and family firms. Facts as of 24 Oct 2026; orientation, not legal or tax advice. Company setup, MISA registration, the Commercial Register (CR) Law and SVC: `operations.md`. Zakat and corporate income tax by ownership: `../compliance/tax-einvoicing.md`. Listed shares and foreign caps: `../sectors/capital-markets.md`. SAMA and CMA licensing: `../sectors/fintech.md`.

Article numbers come from an English translation of the Companies Law (Royal Decree M/132, in force 19 Jan 2023). The Arabic text governs.

## Defaults

- Model LLC stakes (حصص) and JSC or SJSC shares (أسهم) separately. Date each transfer from CR registration (LLC) or entry in the shareholders' register (JSC, SJSC), not from signing (Art. 25, **verify**).
- Use the SJSC for venture rounds and employee equity (market practice), and put investor protections in the articles as well as the shareholder agreement: only the articles bind the company and void a non-compliant transfer (both **inferred**).
- Keep the shareholders' register and the UBO register in the Kingdom. Store nationality for every holder; it is a statutory register field and drives the zakat and income-tax split.
- Treat the 2015 law as history. Figures such as "SAR 5m for a single-person JSC" are out of date (**inferred**).

## Decision guide

Entity and ownership unit (both tables, Companies Law: **verify** unless marked):

| Entity | Unit | Ownership passes on | Minimum capital | Share classes |
|---|---|---|---|---|
| LLC | stakes (حصص) | registration in the commercial register (Art. 25) | none in the statute (secondary-only) | none in the law; economics go in the MoA or a side agreement (**inferred**) |
| Unlisted JSC | shares (أسهم) | entry in the shareholders' register (Art. 25) | SAR 500,000, a quarter paid up (Art. 59) | ordinary, preferred, redeemable (Art. 108) |
| SJSC | shares (أسهم) | entry in the shareholders' register (Art. 25) | none (Art. 139) | as JSC; articles set classes and rights (Art. 140) |
| Listed JSC | shares | Capital Market Law rules | n/a | `../sectors/capital-markets.md` |

All three unlisted forms may have a single owner (Arts. 98, 150, 156). The old 50-partner cap on LLCs appears to be gone (**inferred** from the English text).

Clause and approval threshold:

| Clause | Basis | Approval to insert or change |
|---|---|---|
| Drag and tag, JSC | Art. 113 | holders of ≥90% of voting shares |
| Drag and tag, LLC | Art. 181 | holders of ≥90% of capital |
| SJSC lock-up (up to 10 years), consent to transfer | Art. 151 | unanimous (Art. 154) |
| SJSC compulsory transfer (leaver) | Art. 152 | unanimous (Art. 154) |
| Conversion into redeemable shares | Art. 109 | unanimous |
| Varying class rights or issuing shares ranking ahead | Art. 110 | special assembly of affected holders, plus EGM |
| Convertible debt or sukuk | Art. 117 | EGM resolution setting the maximum conversion shares |

Ask the user when the entity type is unknown; a foreign holder is involved (MISA and income tax, `operations.md`); the company is SAMA- or CMA-regulated, since sector rules on ownership changes prevail; an heir is involved.

## Core knowledge

### The law and its dates
Unless labelled: **verify**.
- Companies Law: Royal Decree M/132 of 1/12/1443H (30 Jun 2022), in force 19 Jan 2023. Existing companies had two years to conform, to about 19 Jan 2025 (**inferred**); one law firm counts from 30 Dec 2022 (secondary-only).
- The law does not displace SAMA's or the CMA's powers, so banks, insurers and listed companies follow sector rules on ownership changes.
- SJSC governance (Art. 138): shareholders replace the general assemblies, and gaps are filled from JSC rules except listed articles. The English exclusion list looks garbled; check the Arabic.
- SJSC articles state the number, classes and nominal value of shares, each class's rights, transfer rules and quorums (Art. 140). They list the matters that need unanimity (Art. 145(4)). Holders of ≥10% of voting shares can call a meeting on 5 days' notice (Art. 146). Disputes may go to arbitration (Art. 153).

### Share classes, buybacks and pledges
All article references in this subsection: **verify**.
- Art. 108: ordinary, preferred and redeemable shares; the articles may create classes with rights or restrictions; one class, equal rights.
- Art. 109: conversion needs the articles plus an EGM, unless the issue resolution sets automatic conversion on conditions or after a time. So a preferred-to-ordinary conversion at IPO is lawful.
- Shares carry a nominal value and cannot be issued below it (Art. 106). Cap tables need nominal value and premium per issue (**inferred**).
- MoC's Companies Law Implementing Regulations (dated 25/6/1444H, 18 Jan 2023) cap preferred and redeemable shares combined at 50% of capital at any time, on issue (Art. 51(1)) and after a conversion (Art. 52(1)), and treasury shares at 10% of the class being bought (Art. 34). These are MoC rules for joint stock companies, not only listed ones (**verify**). A VC round with a large preferred class must stay under 50%.
- Art. 114: a JSC may buy back or pledge its own shares if the articles allow. Bought-back shares do not vote. A pledgee receives profits and exercises share rights unless agreed otherwise, but may not attend or vote at the general assembly. Unlisted buybacks are at fair value (Art. 137).
- Art. 180: an LLC may buy or pledge its own stakes if the MoA allows; a pledgee may receive profits unless agreed otherwise.
- How to perfect a share pledge is **inferred**: record it in the shareholders' register (JSC) or with the CR or movables registry (LLC). The Commercial Pledge Law was not researched.

### Transfers, pre-emption and shareholder agreements
Article references below: **verify**.
- LLC (Art. 178): partners transfer among themselves on the MoA's terms. A sale to an outsider goes through the manager; any partner, or the company, may buy pro rata within 30 days at the agreed price or an appraised fair value. The MoA may lengthen the period. The right does not apply to inheritance, bequest or a court judgment.
- JSC (Arts. 128–131): pre-emption applies to cash capital increases, not to transfers. The EGM may suspend it if the articles allow. No pre-emption applies to shares allotted to employees (Art. 127(2)).
- A JSC's articles may restrict trading but not ban it outright (Art. 111(2)). That limit is excluded for SJSCs, which may go further under Art. 151 (**inferred**).
- Shareholder agreements and family charters are recognised (Art. 11). Secondary sources read them as unable to override the law or the articles (secondary-only). Insert protections at incorporation or a new round, while unanimity is easy (**inferred**).
- No Saudi court or arbitration decisions on enforcing drag, tag or SHA clauses were found.

### Registers
- Unlisted JSCs and SJSCs keep a shareholders' register in KSA: names, nationality, residence, profession, shares, registration numbers and amounts paid. The company files the data and every change with the CR office within 15 days (Art. 112, **verify**). A third party may keep the register.
- Shareholders can view their holdings through an MoC e-service (**verify**). Edaa sells an optional register service to closed JSCs, about SAR 30,000–50,000 a year (secondary-only).
- An LLC transfer means an amended MoA plus a CR update; it is not effective until registered (**inferred**).

Register software, all **inferred** from Arts. 25 and 112 and the UBO Rules:
- `unit_type` is stake (LLC) or share (JSC, SJSC); each issue stores nominal value and premium.
- Each holder stores the Art. 112 fields, including nationality.
- Each transfer stores its effective date (registration or register entry) apart from the signing date.
- A register change opens a 15-day CR filing task.
- The UBO register is separate. It computes indirect holdings through holding chains, carries control flags, logs changes and schedules the annual confirmation. Make the change and confirmation deadlines settings: the 15-day and 30-day figures come from the superseded 2025 rules.
- Entities key on the Unified National Number (prefix 7; `operations.md`).

### Beneficial ownership (UBO Rules)
- Current rules: Minister of Commerce Decision 99 of 5/6/1447H, announced 8 Dec 2025, replacing the rules in force from 3 Apr 2025 (**unverified**: reported from MoC's announcement, which did not load on 25 Oct 2026; gazette publication and commencement not confirmed). Decision 186 below, which is on the gazette, already penalises missing the annual confirmation.
- Test, in order: a natural person with at least 25% ownership, direct or indirect; failing that, a person with control by other means; failing that, the relevant senior manager or board member (MoC guide, **unverified**; the 2025 rules used the same 25%-then-control-then-manager sequence, secondary-only). A 25% threshold alone is incomplete.
- Duties: disclose at incorporation, confirm annually and update changes. The register holds identity, nationality, birth and contact details, and the basis and date of ownership or control (MoC, Feb 2026, **unverified**). Deadlines under Decision 99 were not confirmed: the 15-day update and the confirmation in the 30 days before the registration anniversary come from the 2025 rules (**unverified**).
- Scope under the 2025 rules: every company registered in KSA except listed JSCs, wholly state-owned companies, companies in bankruptcy liquidation and those exempted by ministerial decision (secondary-only; not re-checked against Decision 99).
- Penalties (Decision 186 of 24/8/1447H, in force on publication 13 Feb 2026, **verify**): a warning first, with 30 days from the day after notification to disclose or confirm. Uncorrected, the fine runs by capital: SAR 4,000 below SAR 500,000; SAR 20,000 up to SAR 2.5m; SAR 40,000 up to SAR 5m; SAR 80,000 above. Missing the next year's confirmation after a final penalty doubles the fine, up to SAR 500,000.

### Startup equity
- The SJSC is the onshore VC vehicle: no minimum capital, articles-driven governance, share classes, lock-ups and compulsory transfer.
- Employee equity comes from EGM-approved allotments outside pre-emption (Art. 127(2), **verify**) or a treasury pool. Vesting is enforced by contract plus Art. 152 compulsory transfer (**inferred**).
- The law has no share-option concept. An ESOP "option" is a contractual promise to allot or transfer shares later, which needs a resolution at that time; describe it that way. An LLC has no ESOP route short of making the employee a registered partner (both **inferred**).
- No ZATCA guidance on ESOPs was found. Saudi Arabia has no personal income tax on wages (secondary-only).
- SAFEs and convertible notes have no statute or official model. Interest on a note raises riba problems. OQAL, a Saudi angel network, publishes the OQAL Note, a Sharia-adapted instrument modelled on KISS and SAFE, with a Qard Hassan variant (Nov 2021). The Saudi VC and PE association (VCPEA) offers a term-sheet template. All three: secondary-only. No SVC model documents were found.
- Funding: Saudi startups raised $1.72bn across 257 deals in 2025, then $219m across 72 deals in H1 2026, down 74% (MAGNiTT, secondary-only).

### Crowdfunding
- Licensing sits in `../sectors/fintech.md`: CMA arranging firms run equity crowdfunding, and since Sep 2025 crowdfunding of CMA debt instruments and sukuk (CMA_N_3862, **verify**); SAMA licenses debt-based lending platforms.
- The CMA Offer Rules (11/2025) contain a SAR 25,000 per-offering limit for retail clients. Whether it applies to crowdfunding offers is unconfirmed (**verify**). The same rules reportedly limit offers under SAR 10m to 50 offerees and SAR 200,000 per offeree, and bar retail clients from shares of non-Saudi issuers; these look like general private-offer limits (secondary-only).
- A May 2026 CMA draft proposed SAR 2m minimum capital for securities crowdfunding firms that hold client money. It is a proposal, not in force (secondary-only).
- A crowdfunded round adds many small holders to the register; the unanimity clauses above get harder after it (**inferred**).

### Family firms and inheritance
Article references below: **verify**.
- About 538,000 family establishments, 63% of the total (SPA via Arab News, 2022, secondary-only).
- A family charter may cover ownership, governance, family employment, dividends, disposal of shares and disputes; agreements may set how legal heirs take part (Art. 11).
- Shares pass under Sharia inheritance (faraid), which buy-sell clauses cannot override; wills are limited to one third without the heirs' consent (secondary-only). Inheritance runs through court deeds; estate mechanics are outside this file.
- An LLC stake is indivisible. Co-heirs name one holder, or the company may suspend the stake's rights and, after a set time, sell it, offering it to partners first (Art. 174).
- A waqf company is one whose shares are all waqf (secondary-only).
- A register needs inheritance transfers that cite the court deed, fractional heir interests, and a frozen status until the deed issues (**inferred**).

### Nationality and the state
- Nitaqat governs the workforce, not ownership. When a non-GCC investor buys into a Saudi-owned company, it newly needs MISA registration and income tax on the foreign share (both **inferred**; `operations.md`, `../compliance/tax-einvoicing.md`).
- Privatization runs under the Private Sector Participation Law (Royal Decree M/63, 2021; secondary-only). No source on government golden shares or PIF ownership patterns was found.
- Property-owning companies: `../sectors/real-estate.md`. Personal data in registers: `../compliance/data-protection.md`.

### Open questions
- Buybacks executed within 12 months (Nova Legal, secondary-only); the 50% and 10% caps themselves are under Share classes.
- Holders of preferred shares typically cannot vote them, so investors also hold ordinary shares (secondary-only; class rules largely untested).
- UBO Rules: the full text of Decision 99 and its deadlines not retrieved. Whether the 2023 regulations required UBO data before April 2025 is unconfirmed.
- SJSC exclusion list in Art. 138: English text garbled.
- No official SJSC model articles with share classes; no data on offshore holding companies or "flips" for Saudi startups.

## Check before delivering

- [ ] Stakes and shares modelled per entity; transfer dated from CR registration (LLC) or register entry (JSC, SJSC).
- [ ] Drag and tag clauses had 90% approval; SJSC lock-up and compulsory-transfer clauses had unanimous consent; protections sit in the articles.
- [ ] Preferred plus redeemable above 50%, or treasury above 10%, flagged for counsel.
- [ ] Shareholders' and UBO registers kept in KSA; 15-day register filings and the annual UBO confirmation scheduled, with UBO deadlines checked against Decision 99.
- [ ] ESOPs described as allotment promises or treasury pools, not options; convertibles checked for interest; OQAL Note named as the local Sharia-adapted model.
- [ ] Inheritance transfers cite the court deed and faraid shares; co-heirs of an LLC stake name one holder.
- [ ] Each article number and figure keeps its label; the Arabic text checked before relying on a translation.

## Sources

Verify on the Arabic Companies Law (Bureau of Experts, laws.boe.gov.sa; MoC, mc.gov.sa), MoC e-services and cma.gov.sa. The MISA-hosted English translation and the MoC regulation pages returned HTML or errors on 24 Oct 2026. Research record: `research/reports/Saudi stocks and company ownership.md`.

- Companies Law, English translation: https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf ; Bureau of Experts translation (MISA, unreachable): https://misa.gov.sa/app/uploads/2025/07/Companies-Law.pdf
- MoC entry-into-force notice: https://mc.gov.sa/en/mediacenter/News/Pages/04-01-23-01.aspx ; shareholder e-service: https://mc.gov.sa/en/eservices/Pages/ServiceDetails.aspx?sID=150 ; SJSC incorporation: https://mc.gov.sa/en/eservices/Pages/ServiceDetails.aspx?sID=94
- CMA debt crowdfunding (Sep 2025): https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3862.aspx ; Offer Rules 11/2025: https://cma.gov.sa/en/RulesRegulations/Regulations/Documents/Rules_on_the_offer_of_securities_and_continuing_obligations_11_2025_EN.pdf
- Implementing Regulations (Arts. 34, 51, 52): https://www.uqn.gov.sa/details?p=21325
- UBO: Decision 99 announcement https://mc.gov.sa/ar/mediacenter/News/Pages/08-12-25-01.aspx ; MoC guide https://mc.gov.sa/ar/guides/Documents/BOG.pdf ; MoC workshop, Feb 2026 https://mc.gov.sa/ar/mediacenter/News/Pages/17-02-26-02.aspx ; portal https://mc.gov.sa/ar/about/pages/rb.aspx ; penalties, Decision 186 https://www.uqn.gov.sa/decisions-and-regulations/4000311
- Secondary-only: Nova Legal on share capital and treasury shares (https://novalegal.sa/en/blog/amending-share-capital-joint-stock-company-treasury-shares-saudi-arabia); Greenberg Traurig on UBO (https://www.gtlaw.com/en/insights/2025/3/ksa-introduces-new-ultimate-beneficial-ownership-rules); Gibson Dunn on UBO (https://www.gibsondunn.com/publication-of-ultimate-beneficial-ownership-rules-in-saudi-arabia/?pdf=display); CMS on family businesses (https://cms.law/en/are/legal-updates/the-legal-framework-for-sustainable-family-businesses-in-the-kingdom); Edaa unlisted-issuer services (https://fi.saudiexchange.sa/wps/portal/edaa/services/unlistedissuersservices?locale=en); OQAL Note (https://oqal.org/en/our-services-and-program/oqal-note/); Wamda (https://www.wamda.com/2021/11/oqal-launches-shariah-compliant-oqal-note-fund-early-stage-startups); VCPEA (https://vcpea.org.sa/en/newsletter/understanding-term-sheets-during-fundraising/); MAGNiTT H1 2026 (https://www.magnitt.com/research/KSA-Venture-Capital-The-H1-2026-Review-51048); Arab News (https://www.arabnews.com/node/2651440/amp ; https://arabnews.com/node/2119721/); TradeArabia on equity crowdfunding (https://www.tradearabia.com/News/298272/Saudi-Arabia-approves-crowdfunding-via-capital-market-institutions-); Batic on faraid (https://baticfirm.com/estate-distribution-saudi-arabia-faraid-law-guide/); SESRIC on waqf companies (https://journal.sesric.org/Article/Detail/ART20120803); Lexology on the transition date.
- Gaps (unverified until sourced): ZATCA guidance on ESOPs; golden shares and PIF ownership patterns; Commercial Pledge Law mechanics for share pledges; whether the 2023 regulations required UBO data before April 2025.
