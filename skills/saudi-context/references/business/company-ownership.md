# Company ownership and equity in Saudi Arabia

Use the company type to determine how to record equity, transfer ownership and identify beneficial owners in unlisted LLCs, JSCs and SJSCs. The guide also covers startup instruments and family firms. Facts as of 24 Oct 2026.

Elsewhere: setup, MISA, CR Law and SVC in `references/business/operations.md`; zakat/income tax in `references/compliance/tax-einvoicing.md`; listed shares in `references/sectors/capital-markets.md`; SAMA/CMA licensing in `references/sectors/fintech.md`.

Articles come from an English translation of the Companies Law (Royal Decree M/132, in force 19 Jan 2023). Arabic controls.

## Defaults

- Model LLC stakes (حصص) and JSC/SJSC shares (أسهم) separately. Date transfers from CR registration (LLC) or shareholders' register entry (JSC, SJSC), not signing (Art. 25, **verify**).
- Use the SJSC for venture rounds and employee equity (market practice). Put investor protections in the articles as well as the SHA: only articles bind the company and void non-compliant transfers (both **inferred**).
- Keep the shareholders' register and UBO register in KSA. Record every holder's nationality. This statutory field determines the zakat/income-tax split.
- Drop repealed 2015 Companies Law figures (e.g. "SAR 5m for a single-person JSC"; **inferred**).

## Decision guide

Companies Law tables (**verify** unless marked):

| Entity | Unit | Ownership passes on | Minimum capital | Share classes |
|---|---|---|---|---|
| LLC | stakes (حصص) | CR registration (Art. 25) | none in statute (**secondary-only**) | none in law; economics in MoA/side agreement (**inferred**) |
| Unlisted JSC | shares (أسهم) | register entry (Art. 25) | SAR 500,000, 25% paid (Art. 59) | ordinary, preferred, redeemable (Art. 108) |
| SJSC | shares (أسهم) | register entry (Art. 25) | none (Art. 139) | as JSC; articles set classes/rights (Art. 140) |
| Listed JSC | shares | Capital Market Law | n/a | `references/sectors/capital-markets.md` |

All three unlisted forms allow single ownership (Arts. 98, 150, 156). Old 50-partner LLC cap appears gone (**inferred** from English text).

| Clause | Basis | Approval |
|---|---|---|
| Drag and tag, JSC / LLC | Art. 113 / Art. 181 | ≥90% of voting shares (JSC) / capital (LLC) |
| SJSC lock-up (≤10 yrs), transfer consent | Art. 151 | unanimous (Art. 154) |
| SJSC compulsory transfer (leaver) | Art. 152 | unanimous (Art. 154) |
| Conversion into redeemable shares | Art. 109 | unanimous |
| Varying class rights / senior shares | Art. 110 | special assembly of affected holders + EGM |
| Convertible debt or sukuk | Art. 117 | EGM resolution setting max conversion shares |

Ask for the entity type if unknown. Get details if a foreign holder is involved (MISA/tax in `references/business/operations.md`), if SAMA or CMA regulates the company (sector rules prevail), or if an heir is involved.

## Core knowledge

### The law and its dates
Unless labelled: **verify**.
- Companies Law: Royal Decree M/132 of 1/12/1443H (30 Jun 2022), in force 19 Jan 2023. Existing companies had 2 years to conform, to ~19 Jan 2025 (**inferred**; one firm counts from 30 Dec 2022, **secondary-only**).
- The law preserves the powers of SAMA over banks, the Insurance Authority over insurers and the CMA over listed companies when ownership changes.
- SJSC governance (Art. 138): shareholders replace general assemblies; gaps filled from JSC rules except listed articles (English exclusion list looks garbled; check Arabic).
- SJSC articles state share count, classes, nominal value, rights, transfer rules and quorums (Art. 140), unanimity matters (Art. 145(4)). Holders of ≥10% voting shares can call a meeting on 5 days' notice (Art. 146). Disputes may go to arbitration (Art. 153).

### Share classes, buybacks and pledges
All articles: **verify**.
- Art. 108: ordinary, preferred, redeemable; one class, equal rights. Art. 109: conversion needs articles + EGM unless issue resolution sets automatic conversion (e.g. IPO conversion is lawful).
- Shares carry nominal value and cannot issue below it (Art. 106); cap tables need nominal value and premium per issue (**inferred**).
- MoC Implementing Regulations (25/6/1444H, 18 Jan 2023) apply to all JSCs (**verify**): preferred + redeemable shares capped at 50% of capital on issue (Art. 51(1)) and post-conversion (Art. 52(1)); treasury shares capped at 10% of class (Art. 34).
- Art. 114: JSC may buy back or pledge own shares if articles allow. Bought-back shares don't vote. Pledgee gets profits and share rights unless agreed otherwise, not assembly attendance/voting. Unlisted buybacks at fair value (Art. 137). Art. 180: LLC may buy/pledge own stakes if MoA allows; pledgee may get profits.
- Share pledge perfection (**inferred**): record in shareholders' register (JSC) or CR/movables registry (LLC). Commercial Pledge Law not researched.

### Transfers, pre-emption and shareholder agreements
Articles: **verify**.
- LLC (Art. 178): internal transfers per MoA. Sale to outsider goes through manager; partners or company may buy pro rata within 30 days (MoA may lengthen) at agreed price or appraised fair value. Exempts inheritance, bequest, court judgment.
- JSC (Arts. 128–131): pre-emption applies to cash capital increases, not transfers; EGM may suspend if articles allow. Exempts employee allotments (Art. 127(2)).
- JSC articles may restrict trading but not ban it outright (Art. 111(2)); SJSCs are excluded and may go further under Art. 151 (**inferred**).
- SHAs and family charters recognised (Art. 11); secondary sources read them as unable to override law or articles (**secondary-only**). Insert protections at incorporation/round while unanimity is easy (**inferred**). No court/arbitration decisions found on enforcing drag, tag or SHA clauses.

### Registers
- Unlisted JSCs/SJSCs keep a shareholders' register in KSA (name, nationality, residence, profession, shares, registration numbers, paid amounts) and file changes with CR within 15 days (Art. 112, **verify**); third party may keep it.
- Shareholders view holdings via MoC e-service (**verify**). Edaa offers optional register service to closed JSCs (~SAR 30,000–50,000/yr, **secondary-only**).
- LLC transfer needs amended MoA + CR update; ineffective until registered (**inferred**).
- Register software (**inferred** from Arts. 25, 112, UBO Rules): `unit_type` stake/share; nominal value + premium per issue; Art. 112 holder fields incl. nationality; transfer effective date separate from signing; 15-day CR task; separate UBO register (indirect chains, control flags, change log, separate change deadline and annual confirmation window); key entities on Unified National Number (prefix 7; `references/business/operations.md`).

### Beneficial ownership (UBO Rules)
- Current rules: MoC Decision 99 of 5/6/1447H (announced 8 Dec 2025), replacing rules from 3 Apr 2025 (**unverified**: MoC announcement only; gazette/commencement unconfirmed). Decision 186 already penalises missed annual confirmation.
- Sequence: natural person with ≥25% direct/indirect ownership; else control by other means; else senior manager/board member (MoC guide, **unverified**; 2025 rules used same sequence, **secondary-only**). 25% alone is incomplete.
- Disclose at incorporation. Submit changes with reasons within 15 days. Annual confirmation is due on the CR registration anniversary and may be submitted up to 30 days early (MoC guide §§2.3–2.4, **verify** before filing).
- Scope under 2025 rules: all KSA-registered companies except listed JSCs, wholly state-owned, in bankruptcy liquidation, or ministerially exempted (**secondary-only**; unverified against Decision 99).
- Penalties (Decision 186 of 24/8/1447H, in force 13 Feb 2026, **verify**): warning + 30 days from day after notice; then fine by capital: SAR 4,000 (<SAR 500k), 20,000 (≤2.5m), 40,000 (≤5m), 80,000 (>5m). Repeated failure to file annual confirmation in the following year after a final penalty doubles the fine, up to SAR 500,000.

### Startup equity and crowdfunding
- An SJSC can serve as an onshore VC vehicle. Employee equity: EGM-approved allotments outside pre-emption (Art. 127(2), **verify**) or treasury pool; vesting via contract + Art. 152 compulsory transfer (**inferred**).
- No statutory share-option concept: ESOP "option" is a contractual promise to allot/transfer later (needs resolution then). LLC has no ESOP route short of making employee a registered partner (**inferred**). No ZATCA ESOP guidance found; KSA has no personal income tax on wages (**secondary-only**).
- SAFEs/convertibles have no statute/official model; interest raises riba issues. OQAL Note (Sharia-adapted KISS/SAFE with Qard Hassan variant, Nov 2021) and VCPEA term-sheet template: **secondary-only**. No SVC models found.
- Funding: $1.72bn across 257 deals in 2025; $219m across 72 deals in H1 2026, down 74% (MAGNiTT, **secondary-only**).
- Crowdfunding (`references/sectors/fintech.md`): CMA arranging firms (incl. debt/sukuk since Sep 2025, CMA_N_3862, **verify**); SAMA licenses debt platforms. CMA Offer Rules (11/2025): SAR 25,000 retail per-offering cap (crowdfunding applicability **verify**); offers <SAR 10m limited to 50 offerees / SAR 200,000 each and non-Saudi shares barred to retail (general private-offer limits, **secondary-only**). May 2026 CMA draft proposed SAR 2m min capital for client-money platforms (not in force, **secondary-only**). Many small holders make unanimity clauses hard to use (**inferred**).

### Family firms, nationality and open questions
Articles: **verify**.
- ~538,000 family establishments, 63% of total (SPA/Arab News 2022, **secondary-only**). Family charters recognised (Art. 11). Sharia inheritance (faraid) cannot be overridden by buy-sell clauses; wills capped at 1/3 without heirs' consent (**secondary-only**). LLC stake indivisible: co-heirs name one holder, or company suspends rights and sells after period, offering to partners first (Art. 174). Waqf company has only waqf shares (**secondary-only**). Register software needs court-deed transfers, fractional heir interests, frozen status until deed issues (**inferred**).
- Nitaqat governs workforce, not ownership. Non-GCC investor buying into Saudi firm triggers MISA registration and income tax on foreign share (**inferred**; `references/business/operations.md`, `references/compliance/tax-einvoicing.md`). Privatization: Royal Decree M/63, 2021 (**secondary-only**). No golden-share/PIF pattern source found. Property companies: `references/sectors/real-estate.md`. Personal data: `references/compliance/data-protection.md`.
- Open: 12-month buyback execution (Nova Legal, **secondary-only**); preferred shares typically non-voting (**secondary-only**); no official SJSC model articles with share classes; no offshore "flip" data.

## Sources

[Sources for this guide](../citations/business/company-ownership.md)
