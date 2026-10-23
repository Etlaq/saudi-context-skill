# Day-to-Day Business Operations in Saudi Arabia

Setup, HR, Saudization, expat workflows, admin, finance. Names the platform and the question to ask; verify current figures on the platform.

## Defaults

1. **Treat labour, GOSI, fee, levy, quota and fine figures as changing.** Explain the concept, then say "check the current figure on [platform]". Label any number you give approximate and dated.
2. **Name the government platform for every HR process** (Qiwa, GOSI, Mudad, Muqeem and so on).
3. **Document employment contracts on Qiwa; the Arabic text prevails.** HR letters and policies are bilingual, with Arabic as the legal text.
4. **Plan on the Saudi working week** (`../core/calendar-time.md`). When payday falls on the weekend, common practice is to pay on Thursday (**verify** against the Mudad/WPS due date). Plan around Ramadan hours and Eid leave.
5. **Put both dates, Hijri and Gregorian, on official letters.** Use company letterhead showing the Unified National Number (starting with 7), the VAT number and the National Address. Banks and embassies still expect a stamp.
6. **Model the Nitaqat band before planning headcount.** Saudization constrains hiring.
7. **For terminations, disputes, visas and licensing,** recommend a licensed Saudi adviser or the official platform.
8. **Separate Saudi and expat employees.** Contract types, social insurance, end-of-service and residency workflows differ.

## Decision guide

- **HR question** (leave, notice, probation, overtime, termination)? Explain the principle and cite the Labor Law concept (amended, with changes in force from 2025); point to the Ministry of Human Resources and Social Development (HRSD) or Qiwa for the current entitlement; recommend counsel for terminations.
- **Payroll question?** Mudad (wage protection), GOSI (contributions) and Qiwa (contracts) must agree; a mismatch between them is the usual root cause.
- **Hiring an expat?** The steps run Qiwa (visa), then the MOFA visa, entry, Muqeem or Absher Business (Iqama), then Qiwa contract and GOSI registration. The company's Nitaqat band and its compliance status decide whether visas are available.
- **Company setup?** Foreign (non-GCC) investors register with MISA (the Investment Law, Royal Decree م/19, replaced the MISA licence with registration from February 2025; **verify**); activity-specific licences may still apply. The CR (Commercial Registration) is issued through the Saudi Business Center. Then come municipal and safety licences, and registration with ZATCA, GOSI, Qiwa and Mudad. Sector regulators add their own licences (SAMA, SFDA, CST and others).
- **Building software** (HRMS, payroll, ERP)? Model the Unified National Number, Iqama and National ID, Hijri dates, and allowances (basic, housing, transport) as separate fields (employment record fields: `../localization/fields/sector-records.md`). Keep EOSB accruals as a liability. Treat integrations with official platforms as available only where documented APIs exist, such as Wathq for verified CR data.
- **Ask the user:** Saudi or expat employee? Fixed-term or indefinite contract? Which sector and company size (this drives Nitaqat)? Is the company foreign-owned? Is a government entity the client?

## Core knowledge

### Company setup
- **Entity types:** the LLC is the common default; the Simplified Joint Stock Company suits startups and VC; JSCs are used for listing; foreign companies can open a branch after MISA registration; sole establishments are for Saudi and GCC nationals only.
- **Commercial Register Law (2025):** CRs no longer expire; each merchant files an **annual confirmation** instead. The **Unified National Number**, starting with 7, is the primary identifier: update vendor, bank and ERP master data to use it. Branch CRs are being phased out.
- **The Regional Headquarters (RHQ) programme** (MISA) affects eligibility for government contracts. Exceptions exist; verify the current rules before advising.

### HR and labour
- **Contracts:** written and documented on Qiwa. Expat contracts are fixed-term; if no term is stated, the contract runs for the Iqama's term (2025 amendment, **verify**); Saudi contracts can be fixed-term or indefinite. The probation period must be stated in the contract.
- **Hours:** the standard is an 8-hour day or 48-hour week. Ramadan limits for Muslim employees (private sector 6 a day / 36 a week) and who they cover: `../core/calendar-time.md`. Overtime is paid at a premium; work on official holidays counts as overtime.
- **Leave:** statutory annual, sick, maternity, paternity, marriage, bereavement and Hajj leave all exist. Entitlements depend on service length and changed with the 2025 amendments; quote them from HRSD.
- **Notice and termination:** notice must be written and give a lawful reason. The law lists serious causes that allow dismissal without notice, and the employee must first be given a chance to respond. Termination without a valid reason triggers compensation on top of EOSB.
- **End-of-service benefit (EOSB, مكافأة نهاية الخدمة):** about half a month's wage per year for the first five years, then a full month per year, calculated on the last wage. It is reduced when the employee resigns with short service and paid in full on termination or contract expiry.
  - Whether "wage" means basic pay only or the actual wage with allowances is disputed. Define it in the contract and verify.
  - For expats, accrue it monthly as a liability, because expats have no GOSI pension.
- **Wage protection (WPS/Mudad):** salaries are paid by bank transfer to a Saudi account, and payroll files are uploaded monthly. Non-compliance blocks Qiwa services such as visas, renewals and transfers.
- **GOSI:** Saudis pay pension and unemployment contributions, which are rising in steps for new entrants under the 2024 law. Expats are covered only for occupational hazards. Get rates from GOSI.
- **Pay structure:** a package is usually basic pay plus housing and transport allowances. Basic pay is often a minority of the package, which affects GOSI and EOSB calculations. Medical insurance is mandatory for expats, and employers commonly cover Saudi staff too.

### Saudization (Nitaqat)
- **Bands:** employers are banded Platinum, High Green, Medium Green, Low Green or Red, based on their Saudi ratio for their activity and size.
- **What the band controls:** a higher band unlocks visas, transfers and faster services. Red blocks new visas and renewals, and lets expats transfer out.
- **Profession localisation:** some job titles are reserved for Saudis or carry their own quotas, such as sales, HR, accounting, customer service, and several health and engineering roles. These quotas often come with a minimum wage a Saudi must earn to count toward the quota. HRSD has set 100% Saudization for 69 administrative-support professions (from 5 Apr 2026: 19 immediately, 50 after a six-month grace period per secondary reports; **verify** on HRSD/Qiwa) and higher quotas for other professions.
- **The rules change in phases.** Only contracts documented on Qiwa count. Look up current ratios, wage thresholds and the profession list on Qiwa or HRSD.

### Expat workforce
- **Iqama** (residence permit): issued and renewed through Muqeem or Absher Business. It requires medical insurance and payment of the expat levy.
- **Labour Reform Initiative (2021):** a worker can transfer to a new employer without the current employer's consent in defined cases, including an ended contract, unpaid wages, a contract not documented on Qiwa, or an employer in the Red band. Workers request exit/re-entry and final exit themselves, and the employer is notified.
- **Before final exit,** settle EOSB, cancel medical cover and close out the Qiwa contract.
- **Absconding reports** end a worker's legal status; file one only with care.
- **Recurring costs** (verify before budgeting): the expat levy, Iqama fees, the dependents fee and medical insurance.

### Key government platforms

| Platform | Use it for |
|---|---|
| **Qiwa** (قوى) | Establishment file, Nitaqat band, work visas, contract documentation, transfers |
| **GOSI** (التأمينات الاجتماعية) | Registering employees, contributions, wage changes, injury claims |
| **Mudad** (مدد) | Payroll and wage-protection (WPS) uploads |
| **Muqeem** / **Absher Business** | Expat Iqama issuance and renewal, exit/re-entry, final exit |
| **Balady** (بلدي) | Municipal licences, signage, health certificates |
| **Etimad** (اعتماد) | Government tenders, contracts, supplier payments |
| **ZATCA / Fatoora** | Zakat, VAT, e-invoicing (see `../compliance/tax-einvoicing.md`) |
| **SBC / business.sa** | Issuing the CR, annual confirmation, trade names |

Also relevant: Nafath (national login), MISA (foreign investment, RHQ), Najiz (labour cases, powers of attorney), Ejar (leases, needed for Balady), Salamah (Civil Defense certificate) and HRDF (Saudi hiring subsidies).

### Admin norms
- **Hours:** private offices run roughly Sunday to Thursday, 8 or 9 am to 5 or 6 pm; government offices close in the early afternoon; retail stays open late. Replies slow on Thursday afternoon and almost stop on Friday.
- **Payroll timing:** many employers pay near the end of the Gregorian month. Paying before Eid, when Eid falls late in the month, is appreciated.
- **Prayer:** short breaks for the prayers that fall in working hours, a prayer room (مصلى), and Dhuhr clear of meetings; times and scheduling in `../core/calendar-time.md`.
- **Mixed workplaces** are lawful and normal. Provide separate restrooms and prayer areas, an anti-harassment policy and a complaint channel.
- **Communication:** WhatsApp is the default for quick coordination. Keep official decisions in email or the HRMS, and personal data out of group chats.
- **Government Relations Officer (GRO, معقّب):** most companies have one, or use a service provider, to handle platform work and in-person visits.
- **Summer midday outdoor-work ban:** outdoor work in direct sun is banned around midday through the summer months. Re-plan field, delivery and construction shifts, and check each year's announcement for the dates.
- **Signage:** shop signs need Arabic, with any foreign-language name secondary. Follow the city's guide on Balady.

### HR letter outlines
Follow the company's approved templates where they exist, and the conventions in `../language/dialects.md`. Use bilingual letterhead and include a reference number. Write both dates, for example `التاريخ: 1448/05/08هـ الموافق 2026/10/19م`. Use gendered forms where needed (السيد/السيدة، يعمل/تعمل).

- **Offer letter (عرض وظيفي):** job title, start date, location; contract type (fixed or indefinite) and probation; basic pay, housing and transport allowances, other benefits; hours and annual leave "as per the Labor Law"; a clause that the offer is subject to Qiwa contract documentation and that the Arabic text prevails; the deadline to sign.
- **Salary certificate (تعريف بالراتب):** addressed "To whom it may concern" (إلى من يهمه الأمر); the company's Unified Number; the employee's name, nationality, and ID or Iqama number; job title and start date; total salary in figures and words, with the breakdown; the line "issued at the employee's request without liability"; signature and stamp.
- **Experience certificate (شهادة خبرة):** the employee's identity, job title and dates of employment; a neutral or positive conduct line; the "issued at request" line. The employer must provide it free of charge when employment ends.
- **Written warning (إنذار كتابي):** the violation, described precisely, with its date; the date the employee was investigated and heard; the article of the company's approved work regulations that was breached; the consequence of a repeat; the appeal window; the employee's acknowledgement. The penalty process requires written notice and a hearing: act promptly after discovering the violation, and check the statutory window.

### Finance basics
- **Corporate bank accounts** need the CR or Unified Number, the Articles of Association, the MISA registration for foreign-owned companies (some banks still say "licence"), the National Address, signatories' IDs or Iqamas, and beneficial ownership details. Expect weeks of KYC and in-person signing.
- **Payment rails:** SARIE handles transfers, with instant payments available; SADAD is the bill-pay rail for most government fees. IBANs start with `SA` (see `../localization/fields/business-and-money.md`).
- **B2B terms** are commonly 30 to 60 days, and longer with large corporates and government. Budget working capital for slow government receivables. Submit government claims on Etimad, with invoices cleared on Fatoora.
- **Books and audit:** companies generally need a SOCPA-licensed auditor and IFRS as endorsed in KSA, and file financial statements on Qawaem. Keep books in Arabic or bilingual. Zakat and tax filings: `../compliance/tax-einvoicing.md`.

## Check before delivering

- [ ] GOSI rates, levies, Iqama and visa fees, leave day-counts and Nitaqat thresholds are labelled approximate and dated, with the platform to check.
- [ ] A weekend payday moves to Thursday.
- [ ] Transfers and exits follow the Labour Reform Initiative (2021); kafala-era consent rules appear only as history.
- [ ] CRs are non-expiring with an annual confirmation; records key on the Unified National Number.
- [ ] Expats get GOSI occupational-hazard cover only, and their EOSB is accrued monthly.
- [ ] Hire plans model the Nitaqat band, with quotas looked up on Qiwa or HRSD.
- [ ] Deadlines, audits and launches avoid the last ten days of Ramadan and Eid.
- [ ] Platform integrations rest on documented APIs (such as Wathq); otherwise the portal step is manual.

## Sources

Check figures on HRSD, Qiwa, GOSI, Mudad, Muqeem, the Ministry of Commerce (MoC), MISA or Balady, or ask a licensed Saudi adviser.

- HRSD, working hours and the Labor Law: https://hrsd.gov.sa/en/knowledge-centre/articles/312
- Al Tamimi, key amendments to the Labor Law: https://www.tamimi.com/news/key-amendments-to-saudi-arabias-labour-law/
- Al Tamimi, Saudisation overview, 2026–2027: https://www.tamimi.com/news/saudi-arabias-2026-2027-saudisation-overview/
- SAMA Rulebook, circular on the Commercial Register Law: https://rulebook.sama.gov.sa/en/node/10428
- Arab News, Labour Reform Initiative (2021): https://arabnews.com/node/1825046
- Official portals: https://qiwa.sa · https://www.gosi.gov.sa · https://mudad.com.sa · https://muqeem.sa · https://balady.gov.sa · https://business.sa · https://etimad.sa · https://zatca.gov.sa · https://misa.gov.sa · https://mc.gov.sa
