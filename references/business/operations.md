# Business operations in Saudi Arabia

Use this reference for company setup, employment, Saudization, residency workflows and administration. Check current fees, quotas and entitlements on the named official platform.

## Defaults

1. Treat labour, GOSI, fee, levy, quota and fine figures as changing. Explain the concept, then say "check the current figure on [platform]". Label any number you give approximate and dated.
2. Name the government platform for every HR process (Qiwa, GOSI, Mudad, Muqeem and so on).
3. **Document employment contracts on Qiwa; the Arabic text prevails.** HR letters and policies are bilingual, with Arabic as the legal text.
4. Plan on the Saudi working week (`../core/calendar-time.md`). Private-sector payday follows the contract and the Mudad/WPS due date; decide weekend and holiday handling there. The government schedule is a separate rule: the 27th, Friday moved back to Thursday, Saturday forward to Sunday, and holidays can move it (**verify** on MoF). Plan around Ramadan hours and Eid leave.
5. Put both dates, Hijri and Gregorian, on official letters. Use company letterhead showing the Unified National Number (starting with 7), the VAT number and the National Address. Check the recipient's template for a stamp or other authentication requirement.
6. Model the Nitaqat band before planning headcount. Saudization constrains hiring.
7. For terminations, disputes, visas and licensing, recommend a licensed Saudi adviser or the official platform.
8. Separate Saudi and expat employees. Contract types, social insurance, end-of-service and residency workflows differ.

## Decision guide

- HR question (leave, notice, probation, overtime, termination): explain the principle and cite the Labor Law concept (amended, with changes in force from 2025). Point to the Ministry of Human Resources and Social Development (HRSD) or Qiwa for the current entitlement; recommend counsel for terminations.
- Payroll question: compare Mudad wage-protection records, GOSI contribution records and Qiwa contracts. Reconcile differences before diagnosing the payment issue; this review did not establish how often a mismatch causes payroll failures.
- Hiring an expat: the steps run Qiwa (visa), then the MOFA visa, entry, Muqeem or Absher Business (Iqama), then Qiwa contract and GOSI registration. The company's Nitaqat band and its compliance status decide whether visas are available.
- Household employer hiring a domestic worker (driver, housekeeper, nanny): use Musaned, not Qiwa, and the Domestic Workers Regulation, not the Labor Law hours (Domestic workers, below).
- Outdoor or field work in summer: apply the midday sun ban and the employer's safety duties (Workplace safety and heat, below).
- Startup or SME: check Monsha'at programmes, Kafalah-guaranteed finance, the Estrdad fee refund (registration closes end-2026) and the audit exemption before budgeting (Small business and startups, below).
- Company setup: foreign (non-GCC) investors register with MISA. The Investment Law (Royal Decree م/19) replaced the MISA licence with registration from February 2025 (**verify**); activity-specific licences may still apply. The CR (Commercial Registration) is issued through the Saudi Business Center. Then come municipal and safety licences, and registration with ZATCA, GOSI, Qiwa and Mudad. Sector regulators add their own licences (SAMA, SFDA, CST and others).
- Building software (HRMS, payroll, ERP): model the Unified National Number, Iqama and National ID, Hijri dates, and allowances (basic, housing, transport) as separate fields (employment record fields: `../localization/fields/sector-records.md`). Keep EOSB accruals as a liability. Treat integrations with official platforms as available only where documented APIs exist, such as Wathq for verified CR data.
- Ask the user: Saudi or expat employee? Fixed-term or indefinite contract? Which sector and company size (this drives Nitaqat)? Is the company foreign-owned? Is a government entity the client? For a new company: expected revenue, assets and headcount (these decide the audit exemption and SME programmes).

## Core knowledge

### Company setup
- Entity types: the LLC is the common default; the Simplified Joint Stock Company suits startups and VC; JSCs are used for listing; foreign companies can open a branch after MISA registration; sole establishments are for Saudi and GCC nationals only.
- Commercial Register Law (2025): CRs no longer expire; each merchant files an annual confirmation instead. The Unified National Number, starting with 7, is the primary identifier: update vendor, bank and ERP master data to use it. Branch CRs are being phased out.
- The Regional Headquarters (RHQ) programme (MISA) affects eligibility for government contracts. Exception route and tender assessment: `sales-ecommerce.md` Government (B2G) sales.

### Small business and startups
- Monsha'at (SME General Authority) is the front door: size certificate (micro/small/medium), support programmes, and the Estrdad initiative. Get the company's size class first; most programmes key on it.
- Estrdad (استرداد) refunds listed government fees to new SMEs: CR issuance and renewal, articles publication, chamber membership, municipal and activity licences, Saudi Post, one trademark and one patent, and up to 80% of the expat levy (cap 30 workers, dependants excluded). Eligible: activity started on or after 1 Jan 2024 and within three years (the first employee's registration counts), a valid CR and size certificate, Nitaqat compliance, and Saudi ownership rules by activity. Registration closes 31 Dec 2026; payouts run to 2028 or until the allocated budget is exhausted; eligibility is rechecked before payment (Monsha'at; **verify**).
- Kafalah, a government guarantee programme, covers SME financing from banks and finance companies; the business applies through the lender, not to Kafalah. Coverage caps differ by product (one product page states up to 80% of the financing); quote the current product terms (**verify**). Not related to كفيل sponsorship (`../language/glossary.md`).
- Saudi Venture Capital (SVC): government-backed, mainly a fund-of-funds that commits to VC managers, plus co-investment. Startups usually raise from those funds, angels and corporate VCs, not from SVC directly. Fund counts and capital figures move quickly; quote a dated source (secondary-only unless SVC publishes it).
- Entity for VC: the Simplified Joint Stock Company (above) suits share classes and investor rounds (share classes, ESOPs, OQAL Note: `company-ownership.md`). Micro and small companies may skip the auditor (exemption under Finance basics).

### HR and labour
- Contracts are written and documented on Qiwa. Expat contracts are fixed-term; if no term is stated, the contract runs one year from the worker's actual start, and continued work renews it for a like period (Labor Law Art. 37 as amended, HRSD; **verify**). Saudi contracts can be fixed-term or indefinite. The probation period must be stated in the contract.
- Hours: the standard is an 8-hour day or 48-hour week. Ramadan limits for Muslim employees (private sector 6 a day, 36 a week) and who they cover: `../core/calendar-time.md`. Overtime is paid at a premium, and work on official holidays counts as overtime. A Riyadh flexible-hours pilot (HRSD and the Royal Commission for Riyadh City, from 2 Jun 2026, 50+ entities) sets civil-service starts at 05:30–09:30 and Labour-Law entities at 07:00–11:00, excluding health and public education (secondary-only; **verify** current scope).
- Leave: statutory annual, sick, maternity, paternity, marriage, bereavement and Hajj leave all exist. Entitlements depend on service length and changed with the 2025 amendments; quote them from HRSD.
- Notice and termination: notice must be written and give a lawful reason. The law lists serious causes that allow dismissal without notice, and the employee must first be given a chance to respond. Termination without a valid reason triggers compensation on top of EOSB.
- End-of-service benefit (EOSB, مكافأة نهاية الخدمة): half a month's wage per year for the first five years, then a full month per year, calculated on the last wage (Art. 84). Article 87 provides full EOSB for a worker who leaves because of force majeure beyond their control, and for a woman who ends the contract within 6 months of her marriage contract or 3 months of giving birth (Art. 87, **verify**). Otherwise, on resignation: nothing under 2 years' service, one-third for 2–5 years, two-thirds for 5–10, full from 10 (Art. 85). It is due in full on termination or contract expiry, except dismissals under the Art. 80 cases (**verify** on HRSD).
  - The wage basis is statutory, not a contract choice. The parties may agree only to exclude commissions and sales percentages, which rise and fall by nature (Art. 86); basic pay alone is not a permitted substitute.
  - For non-GCC expats, accrue it monthly as a liability, because they have no GOSI pension.
- Wage protection (WPS/Mudad): salaries are paid by bank transfer to a Saudi account, and payroll files are uploaded monthly. Non-compliance blocks Qiwa services such as visas, renewals and transfers.
- GOSI: Saudis pay pension and unemployment contributions, which are rising in steps for new entrants under the 2024 law. Non-GCC expats are covered only for occupational hazards. GCC nationals are covered for pension (old age, disability, death) under their home state's scheme through the GCC insurance-protection extension, paid via GOSI; occupational hazards follow Saudi rules. Rates follow the home state, all **verify**: UAE nationals, employee 5%, 15% combined, any employer shortfall deducted from the employee; Omani nationals, 7% employee and 9% employer of basic wage; other GCC states per GOSI. Get rates from GOSI.
- Pay structure: a package is usually basic pay plus housing and transport allowances. Do not assume a standard allowance split; apply the statutory GOSI and EOSB wage bases to the actual package. Health insurance is mandatory for all private-sector employees, Saudi and expat, and their covered family members: spouses, sons to 25, unmarried non-working daughters and fostered orphans. The employer pays the premium (Insurance Authority, which took over CHI's health-insurance mandate in 2024; **verify** scope and exceptions).
- Remote work: 190,000 registered remote workers at Q2 2025, 85% of them women (HRSD, secondary-only). Offer remote or hybrid as a benefit to all; expect women candidates to weigh it (**inferred**).
- Employer value proposition for Saudi Gen Z: lead with stability, growth, learning and flexibility (LinkedIn 2024, UAE and KSA combined: 74% of Gen Z put a stable, secure career first; secondary-only), and avoid hustle framing (**inferred**).

### Saudization (Nitaqat)
- Bands: Platinum, High Green, Medium Green, Low Green or Red, set by the employer's Saudi ratio for its activity and size.
- A higher band unlocks visas, transfers and faster services. Red blocks new visas and renewals, and lets expats transfer out.
- Profession localisation: some job titles are reserved for Saudis or carry their own quotas, such as sales, HR, accounting, customer service, and several health and engineering roles. These quotas often come with a minimum wage a Saudi must earn to count toward the quota. Per HRSD Decision 132249's procedural guide, 100% Saudization covers 69 administrative-support professions: 19 from 5 Apr 2026 and 50 from 4 Oct 2026 under its transition schedule. Both phases are now in effect. It applies to private-sector establishments with at least one worker in a covered profession (**verify** on HRSD/Qiwa).
- The rules change in phases. **Only contracts documented on Qiwa count.** Look up current ratios, wage thresholds and the profession list on Qiwa or HRSD.

### Expat workforce
- The Iqama (residence permit) is issued and renewed through Muqeem or Absher Business. It requires medical insurance and payment of the expat levy.
- Labour Reform Initiative (effective 14 Mar 2021): an eligible professional worker covered by Labour Law can transfer after contract expiry without the current employer's consent. Transfers during a contract remain subject to notice and service conditions (**verify**; HRSD initiative and user guide). Qiwa handles labour contracts and mobility, not every visa step.
- The March 2021 HRSD guide, section 1.2, lists exceptions to normal mobility conditions, including no documented contract, three consecutive months of unpaid wages, no work permit issued within 90 days of entry, or an expired work permit or Iqama. These are scoped service exceptions, not a blanket right to ignore a contract; confirm current eligibility on Qiwa (**verify**). Nitaqat band effects are covered above.
- Eligible workers can request exit/re-entry through their own Absher account with electronic employer notification. After contract expiry they can request final exit without employer consent; exit during a contract can carry contractual consequences. Do not extend this self-service eligibility automatically to domestic workers (**verify**; HRSD initiative and user guide).
- Labour Law Art. 40 makes the employer pay the non-Saudi worker's recruitment, Iqama and work-permit issuance and renewal fees, and delay fines caused by the employer (**verify**). Do not transfer those fees to the worker or assume the rule automatically covers family-dependant levies. Qiwa handles the work permit; Muqeem or Absher Business handles the residence step.
- Before final exit, settle EOSB, cancel medical cover and close out the Qiwa contract.
- Absence-from-work report (بلاغ انقطاع عن العمل), for absence without lawful cause of more than 30 days in a contract year or more than 15 consecutive days: it ends the contractual relationship, removes the worker from the employer's records, and cannot be withdrawn. The worker then has 60 days to transfer to a new employer (if in the Kingdom more than 12 months) or take final exit. After that the status becomes absent from work (متغيب عن العمل), both are blocked and the worker is treated as violating the regulations (HRSD 2022 procedure, **verify**). File one only with care.
- Recurring costs (verify before budgeting): the expat levy, Iqama fees, the dependents fee and medical insurance.

### Domestic workers (Musaned)
- Musaned (مساند) is HRSD's platform for recruiting and contracting domestic workers. Contracting needs an activated Musaned account and an issued visa; the employer picks a recruitment office, accepts its offer and a CV, then chooses the insurer and books the contract insurance (HRSD service page, updated 10 Sep 2026).
- The Domestic Workers Regulation (لائحة العمالة المنزلية ومن في حكمها), Ministerial Decision 40676 of 17/03/1445H, published 6 Oct 2023, replaced the 2013 regulation (Council of Ministers Decision 310). It took effect one year after issuance, per the decision.
- Hours (Arts. 10–11): at most 10 actual working hours a day; no more than 5 consecutive hours without a break of at least 30 minutes, which does not count as work; at least 8 consecutive hours of daily rest; a paid weekly rest day of at least 24 consecutive hours, set in the contract on the ministry's templates. Work on that day earns a substitute day or cash, as agreed.
- Contract term: fixed-term, and a contract with no stated term is treated as one renewable year; a missing written contract does not remove the worker's rights (HRSD explainer; the page did not load in this review, **unverified**).
- Contract insurance: since 1 Feb 2024, insurance is included for the first 2 years of the contract for newly recruited workers contracted through Musaned; after that it is the employer's choice. It compensates the employer (recruitment costs if the worker is absent, absconds, dies or cannot work; repatriation on death) and the worker (accident disability; unpaid wages if the employer dies or is disabled). It is not health insurance.
- Exit/re-entry and final exit for a domestic worker run through Absher Individuals, Labour Services (`../core/government-services.md`). Don't promise quarterly Iqama renewal for domestic workers; the 2021 quarterly scheme excluded them at launch (**verify** the category's live options).

### Workplace safety and heat
- Summer midday sun ban: work under direct sun is banned in all private-sector establishments from 12:00 to 15:00 (HRSD, 15 Jun–15 Sep 2026). It covers work in direct sun, not indoor work. The 2026 notice lists no exemptions. Dates are set each year: check HRSD's announcement before planning shifts (**verify**).
- Re-plan field, delivery and construction shifts around the window. Violations are reported on HRSD's 19911 line or app.
- The ban sits on top of the employer's general duties: safe work methods, protective equipment, heat-risk planning and rest. HRSD's workplace-safety page did not load in this review, so quote those duties from HRSD or the Labor Law, not from here (**unverified** detail).

### Key government platforms

| Platform | Use it for |
|---|---|
| Qiwa (قوى) | Establishment file, Nitaqat band, work visas, contract documentation, transfers |
| GOSI (التأمينات الاجتماعية) | Registering employees, contributions, wage changes, injury claims |
| Mudad (مدد) | Payroll and wage-protection (WPS) uploads |
| Musaned (مساند) | Domestic-worker recruitment, contracts and contract insurance |
| Muqeem / Absher Business | Expat Iqama issuance and renewal, exit/re-entry, final exit (dependants and individual services: `../core/government-services.md`) |
| Balady (بلدي) | Municipal licences, signage, health certificates |
| Etimad (اعتماد) | Government tenders, contracts, supplier payments |
| ZATCA / Fatoora | Zakat, VAT, e-invoicing (see `../compliance/tax-einvoicing.md`) |
| SBC / business.sa | Issuing the CR, annual confirmation, trade names |

Also relevant: Nafath (national login), MISA (foreign investment, RHQ), Najiz (labour cases, powers of attorney), Ejar (leases, needed for Balady), Salamah (Civil Defense certificate) and HRDF (Saudi hiring subsidies).

### Admin norms
- Hours: private offices run roughly Sunday to Thursday, 8 or 9 am to 5 or 6 pm; government offices close in the early afternoon; retail stays open late. Replies slow on Thursday afternoon and almost stop on Friday. In Ramadan, many private offices run ~09:00–15:00 and meetings move to the morning (Arab News PK, secondary-only; statutory limits and civil-service hours in `../core/calendar-time.md`). Some staff log back in after taraweeh, but don't expect or chase late-night replies (**inferred**).
- Payroll timing: many employers pay near the end of the Gregorian month. Paying before Eid, when Eid falls late in the month, is appreciated.
- Prayer: short breaks for the prayers that fall in working hours, a prayer room (مصلى), and Dhuhr clear of meetings; times and scheduling in `../core/calendar-time.md`.
- Mixed workplaces are lawful and normal. Provide separate restrooms and prayer areas, an anti-harassment policy and a complaint channel.
- Communication: WhatsApp is the default for quick coordination. Keep official decisions in email or the HRMS, and personal data out of group chats. Work messages default to text, with decisions in writing (`../language/communication-defaults.md` WhatsApp).
- Government Relations Officer (GRO, معقّب): most companies have one, or use a provider, for platform work and in-person visits.
- Summer midday sun ban and shift planning: Workplace safety and heat, above.
- Shop signs need Arabic, with any foreign-language name secondary. Follow the city's guide on Balady.

### HR letter outlines
Follow the company's approved templates where they exist, and the conventions in `../language/dialects.md`. Use bilingual letterhead and include a reference number. Write both dates, for example `التاريخ: 1448/05/08هـ الموافق 2026/10/19م`. Use gendered forms where needed (السيد/السيدة، يعمل/تعمل).

- Offer letter (عرض وظيفي): job title, start date, location; contract type (fixed or indefinite) and probation; basic pay, housing and transport allowances, other benefits; hours and annual leave "as per the Labor Law"; a clause that the offer is subject to Qiwa contract documentation and that the Arabic text prevails; the deadline to sign.
- Salary certificate (تعريف بالراتب): addressed "To whom it may concern" (إلى من يهمه الأمر); the company's Unified National Number; the employee's name, nationality, and ID or Iqama number; job title and start date; total salary in figures and words, with the breakdown; the line "issued at the employee's request without liability"; signature and stamp.
- Experience certificate (شهادة خبرة): the employee's identity, job title and dates of employment; a neutral or positive conduct line; the "issued at request" line. The employer must provide it free of charge when employment ends.
- Written warning (إنذار كتابي): the violation, described precisely, with its date; the date the employee was investigated and heard; the article of the company's approved work regulations that was breached; the consequence of a repeat; the appeal window; the employee's acknowledgement. **The penalty process requires written notice and a hearing.** Act promptly after discovering the violation, and check the statutory window. Recognition can be public; warnings, PIPs, rankings and attendance lists stay private; publish no individual performance league tables (**inferred**).

### Finance basics
- Corporate bank accounts need the CR or Unified National Number, the Articles of Association, the MISA registration for foreign-owned companies (some banks still say "licence"), the National Address, signatories' IDs or Iqamas, and beneficial ownership details (UBO Rules: MoC Decision 99 replaced the 2025 rules, **unverified**; `company-ownership.md`). Confirm the bank's KYC steps, signing options and expected processing time.
- Payment rails: SARIE handles transfers, with instant payments available; SADAD is the bill-pay rail for most government fees. IBANs start with `SA` (see `../localization/fields/business-and-money.md`).
- B2B terms are commonly 30 to 60 days, and longer with large corporates and government. Budget working capital for slow government receivables. Submit government claims on Etimad, with invoices cleared on Fatoora.
- Books and audit: companies generally need a SOCPA-licensed auditor and IFRS as endorsed in KSA, and file financial statements on Qawaem. Keep books in Arabic or bilingual. Zakat and tax filings: `../compliance/tax-einvoicing.md`.
  - Audit exemption: a micro or small company needs no auditor when it meets two of three: annual revenue ≤ SAR 10M, assets ≤ SAR 10M, ≤ 49 employees. The manager files a statement with the financial statements, and partners holding the share set in Companies Law Art. 19(3) can still demand an auditor (MoC, 2023; **verify**).

## Check before delivering

- [ ] GOSI rates, levies, Iqama and visa fees, leave day-counts and Nitaqat thresholds are labelled approximate and dated, with the platform to check.
- [ ] Private-sector payday follows the contract and Mudad/WPS; the government schedule (Friday → Thursday, Saturday → Sunday) is not applied to it by default.
- [ ] Transfers and exits follow the Labour Reform Initiative (2021); kafala-era consent rules appear only as history.
- [ ] CRs are non-expiring with an annual confirmation; records key on the Unified National Number.
- [ ] Non-GCC expats get GOSI occupational-hazard cover only, and their EOSB is accrued monthly; GCC nationals get home-state pension cover through GOSI at that state's rates.
- [ ] Hire plans model the Nitaqat band, with quotas looked up on Qiwa or HRSD.
- [ ] Deadlines, audits and launches avoid the last ten days of Ramadan and Eid.
- [ ] Platform integrations rest on documented APIs (such as Wathq); otherwise the portal step is manual.
- [ ] Domestic workers are handled on Musaned under the Domestic Workers Regulation (10-hour cap, 8 hours' rest, weekly day off), not Qiwa.
- [ ] Outdoor shifts from 15 Jun to 15 Sep avoid 12:00–15:00 direct sun, with the year's HRSD dates checked.
- [ ] Corrective feedback, rankings and attendance stay private; work messaging defaults to text with written decisions.

## Sources

Check figures on HRSD, Qiwa, GOSI, Mudad, Muqeem, the Ministry of Commerce (MoC), MISA, Monsha'at, the Insurance Authority or Balady, or ask a licensed Saudi adviser.

- HRSD, working hours and the Labor Law: https://hrsd.gov.sa/en/knowledge-centre/articles/312
- Al Tamimi, key amendments to the Labor Law: https://www.tamimi.com/news/key-amendments-to-saudi-arabias-labour-law/
- HRSD administrative-support professions, Decision 132249 (5 Apr 2026), guide section 3.4 (4 Oct 2026 second phase): https://www.hrsd.gov.sa/en/node/5580248 ; https://www.hrsd.gov.sa/sites/default/files/2026-04/aldlyl-alajrayy-lqrar-twtyn-almhn-aladaryt-almsandt--2-.pdf . The guide, section 3.4, gives the phase dates; the announcement page states the 5 Apr 2026 effective date without the split (indexed guide text checked 26 Oct 2026).
- Al Tamimi, Saudisation overview, 2026–2027: https://www.tamimi.com/news/saudi-arabias-2026-2027-saudisation-overview/
- SAMA Rulebook, circular on the Commercial Register Law: https://rulebook.sama.gov.sa/en/node/10428
- Arab News, Labour Reform Initiative (2021): https://arabnews.com/node/1825046
- HRSD, Labour Reform Initiative (effective 14 Mar 2021): https://www.hrsd.gov.sa/media-center/news/770957 ; user guide: https://www.hrsd.gov.sa/sites/default/files/2021-03/13032021.pdf . The announcement confirms worker-requested exit/re-entry; guide section 1.2 lists the mobility exceptions (indexed text checked 26 Oct 2026).
- HRSD, Labour Law Art. 40: https://www.hrsd.gov.sa/sites/default/files/2025-11/labor-law.pdf ; employer-cost explainer: https://www.hrsd.gov.sa/knowledge-centre/articles/64434 . Verification record: `../../research/reports/verification-2026-10-24.md`, rows 1.2b and 1.5b.
- HRSD, employing non-Saudis (Art. 37 contract term): https://www.hrsd.gov.sa/en/توظيف-غير-السعوديين ; labour relations (Arts. 80, 84–86): https://www.hrsd.gov.sa/علاقات-العمل ; Labor Law Arabic text (Art. 87): https://www.hrdf.org.sa/media/iy2ixjvn/labor-law-ar.pdf ; absence-from-work report procedure (2022): https://www.hrsd.gov.sa/sites/default/files/2022-10/23102022.pdf ; EOSB explainer: https://www.hrsd.gov.sa/en/knowledge-centre/articles/317
- Insurance Authority FAQ (regulator since 2023; CHI health-insurance mandate transferred 2024; who must be covered): https://www.ia.gov.sa/en/help-and-supports/faqs
- MoF government salary schedule 2026 (Friday → Thursday, Saturday → Sunday): https://www.mof.gov.sa/mediacenter/Payroll/Pages/2026.aspx (TLS/redirect errors on direct fetch Oct 2026; rule read from the search index)
- MoC, Companies Law relief for micro and small companies (audit exemption, 2023): https://mc.gov.sa/ar/mediacenter/News/Pages/29-01-23-01.aspx
- Etimad, RHQ exception service manual (Nov 2025): https://portal.etimad.sa/getattachment/e00fb2ec-bb7a-4c6e-9be0-4bb4e2c2c24d/usermanual0712usermanual0712.pdf?disposition=attachment
- Riyadh flexible-hours pilot (DLA Piper): https://knowledge.dlapiper.com/dlapiperknowledge/globalemploymentlatestdevelopments/2026/flexible-working-hours-initiative-launched-to-ease-traffic ; remote workers Q2 2025 (Argaam): https://www.argaam.com/en/article/articledetail/id/1831391
- Gen Z careers (LinkedIn via Gulf Business): https://gulfbusiness.com/en/2024/insights/gen-z-at-the-workplace-linkedin-survey-results ; Ramadan office hours (Arab News PK): https://www.arabnews.pk/node/2634669
- Monsha'at, Estrdad guide v1.1 (registration to 31 Dec 2026, disbursement through 2028 subject to funding): https://www.monshaat.gov.sa/sites/default/files/2025-10/الدليل%20التعريفي%20لمبادرة%20استرداد%20V1.1.pdf
- Monsha'at, Estrdad initiative: https://monshaat.gov.sa/en/node/360739 ; progress update (Aug 2026): https://www.monshaat.gov.sa/en/node/507371
- Kafalah: https://www.kafalah.gov.sa/en/Pages/default.aspx ; SVC: https://svc.com.sa (secondary coverage of fund counts: https://sharikatmubasher.com/media-hub/news/21539897/report-svcs-total-committed-capital-records-sar-45-bn?lang=en)
- GOSI, GCC nationals: UAE https://www.gosi.gov.sa/GOSIOnline/Emirati_Workers ; Oman https://www.gosi.gov.sa/GOSIOnline/Omani_Workers
- HRSD, midday sun ban 2026: https://www.hrsd.gov.sa/media-center/news/تطبيق-قرار-حظر-العمل-تحت-أشعة-الشمس ; workplace safety (did not load Oct 2026): https://www.wide.hrsd.gov.sa/care-about-you/health-and-safety
- Domestic workers: Musaned contracting service https://www.hrsd.gov.sa/ministry-services/services/خدمة-التعاقد-حسب-المواصفات ; regulation adoption decision (Umm al-Qura) https://www.uqn.gov.sa/details?p=23821 ; hours and weekly rest https://www.hrsd.gov.sa/تنظيم-العمل-ساعات-العمل-–-الراحة-الأسبوعية ; contract insurance (Dec 2023) https://www.hrsd.gov.sa/media-center/news/251220231 ; contract-term explainer (did not load Oct 2026) https://prod.hrsd.gov.sa/knowledge-centre/articles/64453
- Official portals: https://qiwa.sa · https://www.gosi.gov.sa · https://mudad.com.sa · https://muqeem.sa · https://balady.gov.sa · https://business.sa · https://etimad.sa · https://zatca.gov.sa · https://misa.gov.sa · https://mc.gov.sa
