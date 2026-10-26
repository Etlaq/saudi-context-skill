# Sector: Fintech (KSA)

Which regulator and licence for payments, BNPL, consumer and SME finance, open banking, investment and crowdfunding products. Payment UX and PSP roles: `../business/sales-ecommerce.md`. Ad licensing: `../business/marketing.md`. Hosting: `../compliance/data-protection.md`. Nafath: `../localization/digital-product-launch.md`. Consumer wallets, banks and BNPL brands: `../business/consumer-apps.md`.

## Defaults

- **Name the regulator before designing.** SAMA covers payments, banking, finance companies (consumer, BNPL, SME, debt crowdfunding through lending platforms) and open banking. The CMA covers securities: investment, robo-advice and equity crowdfunding. A product can touch both.
- Confirm licensing before launch. Holding funds, lending, issuing a wallet, initiating payments and providing account-information services can require distinct SAMA permissions. Accessing bank data with user consent does not establish permission to offer a regulated service, and integrating a licensed PSP is not the same (`../business/sales-ecommerce.md`). Say "licensed by SAMA" only when the entity appears on SAMA's licensed-entities list.
- **Finance ads show the APR** (معدل النسبة السنوي) and finance term where required, never a term-cost rate instead. Arabic is the default ad language, with the non-Arabic-audience exception described below. The ad states that the firm is supervised by SAMA (rules below, verify).
- Remote onboarding for any SAMA-supervised institution uses Nafath biometric verification at high assurance or above. **SMS OTP alone is not enough** (SAMA circular 44037856, verify).
- Host in the Kingdom by default. A SAMA-regulated client needs SAMA approval before using a public or hybrid cloud service (private cloud is out of scope), and explicit approval for cloud outside Saudi Arabia (Cyber Security Framework 3.4.3, verify). Detail: `../compliance/data-protection.md`.
- Write Sharia-structured products in Sharia terms. Say ربح or هامش الربح and تكلفة الأجل rather than فائدة, and name the contract (مرابحة، تورق، إجارة). Show the APR anyway, as SAMA requires. The wording is de facto; the APR duty is regulatory.

## Decision guide

| Product | Regulator and route | Ask |
|---|---|---|
| Wallet, stored value, acquiring, transfers | SAMA licence under the Law of Payments and Payment Services: Micro or Major Payment Institution, Micro or Major E-Money Institution | Does the firm hold customer funds? What volumes does it expect? |
| Account information (AIS) or payment initiation (PIS) | SAMA licence for open banking, usually after the sandbox | Read data or move money? |
| BNPL with no cost to the consumer | SAMA BNPL licence under the Finance Companies Control Law | Is any fee or markup charged to the consumer? If so, it is consumer finance, not BNPL (inferred) |
| Consumer or SME lending with a cost | SAMA finance-company licence; APR rules; Shariah governance | Which activity type is it? Is there a Shariah committee? |
| Debt crowdfunding (lenders fund businesses) | SAMA licence (lending platforms; crowdfunding of CMA debt instruments and sukuk is a CMA arranging activity) | Borrowers must be Saudi-registered businesses, not consumers |
| Equity crowdfunding, robo-advice, investment app | CMA authorisation: arranging (crowdfunding, including debt instruments and sukuk since Sep 2025, CMA_N_3862, verify); Managing Investments or Managing Investments and Operating Funds (robo-advice, CMA announcement of 5 Mar 2026, verify); dealing (brokerage). FinTech Lab permit for models outside these. Stock trading and investing abroad: `capital-markets.md` | Arranging, advising or managing? |
| Unproven model | SAMA Regulatory Sandbox (on-tap) or CMA FinTech Lab | Which regulator owns the activity? |

Accepting checkout through a licensed PSP is not operating a payment service; confirm which activity the product performs before adding licensing requirements (PSP roles and payment states: `../business/sales-ecommerce.md`, Payment states).

**Ask the user when** the client's licence status is unclear (it changes the copy, onboarding and hosting) or the product is Islamic finance (the Shariah committee approves its terms and, for banks, its ads).

## Core knowledge

### Payments (SAMA)
- The Law of Payments and Payment Services is Royal Decree M/26, 1443H (verify). Its Implementing Regulations were issued 13 Jun 2023 and replaced the 2020 PSP regulations. Licence types: Micro PI, Major PI, Micro EMI, Major EMI, Payment Initiation Services, Payment Account Information Services.
- A Micro PI may be an LLC; Major PI, Major EMI and Micro EMI must be joint-stock companies. Issuance fee: SAR 20,000 for micro, PIS and AIS licences, SAR 50,000 for major. Licences run up to 5 years, and the company must be established within 180 days of in-principle approval (all verify; capital figures not read).
- Digital banks (STC Bank, D360, Vision Bank; EZ Bank is licensed but not yet operating) and the barq wallet: names and status in `../business/consumer-apps.md`.

### Open banking
- SAMA's Open Banking Framework released account information (release 1) in Nov 2022. Release 2, payment initiation, was announced 2 Sep 2024 (SAMA's official Arabic announcement was available in the search index on 25 Oct 2026; direct fetch timed out; **verify**).
- An Open Banking Lab offers conformance testing (openbanking.sama.gov.sa).
- SAMA announced account-information-service licences for Lean and Neotek on 26 Mar 2026 after sandbox testing (**verify**; official Arabic announcement available in the search index). Tatbiq Darahem/Drahim (May) and Malaa (Jul, AIS) remain secondary-only here. Live PIS was not confirmed (**unverified**). Don't promise "pay from your bank account" until the provider's licence covers PIS.

### BNPL (SAMA)
- Rules Regulating BNPL Companies (circular 17 Dec 2023, in force). BNPL means financing with no term cost to the consumer. The provider is a SAMA-licensed joint-stock company.
- Limits (all verify): capital SAR 5m, at most 12 instalments, no cash and electronic collection only. Outstanding financing per individual consumer is capped at SAR 10,000 under circular 472038475 of 24 Dec 2025, marked in force. The Arabic circular raises the prior SAR 5,000 cap; its English translation incorrectly gives the prior cap as SAR 10,000. Use the Arabic text. Company exposure may reach 20× capital and reserves.
- Duties: check the credit record with consent and report to a licensed credit bureau. Show consents in a pop-up the user accepts, and sign a clear contract first. Only delay penalties and collection fees are allowed, and certain administrative fees were suspended in 1446H (verify).
- Saudization: 50% Saudi at launch, rising 5 points a year to 75% (verify).
- Counter-Fraud Fundamental Requirements set BNPL controls effective 13 Apr 2026 (secondary-only, from a search of the Rulebook).
- Tabby Finance licensed 11 Oct 2025; Tamara licensed 2025 (secondary-only). Confirm any provider on SAMA's licensed-entities list.

### Finance advertising and disclosure (SAMA)
- Rules for Advertising Products and Services Provided by Financial Institutions (circular 44064343, 5 Mar 2023):
  - Arabic, unless the ad targets non-Arabic speakers.
  - APR and finance term shown, with no other rate; real-estate finance states fixed or variable.
  - "Free" is spelt out with its target group.
  - A foreign-exchange warning where FX affects the price.
  - A statement that the firm is supervised by SAMA.
  - Written approval from the compliance department before publication.
  - Withdrawal within 1 business day if SAMA asks.
  - The institution answers for third-party channels.
- Consumer Financing Regulations Art. 17 (2014): creditor name, logo and contact details on the ad; APR, not term cost; no false claims.
- APR calculation rules (2023) apply to banks and retail finance companies. Fees, insurance and VAT go into the APR, calculated with SAMA's APR calculator.
- Influencers also need Mawthooq (`../business/marketing.md`). Whether a creator promoting a finance product counts as the institution's "third party" is inferred.

### Crowdfunding and investment
- Debt crowdfunding (SAMA), rules of 1 Dec 2021 (verify): capital SAR 5m, lending up to 40× capital and reserves and SAR 7.5m per MSME, no consumer lending, investor money in a segregated collection account, no cash.
- Equity crowdfunding (CMA): a 2022 amendment to the Capital Market Institutions Regulations lets authorised "arranging" firms run platforms (secondary-only; the CMA announcement URL returned 404).
- Robo-advice (CMA announcement, 5 Mar 2026): providers need a Managing Investments or Managing Investments and Operating Funds licence; notify strategies and changes to CMA before making them available, test algorithms at least 10 days before client access and show performance net of actual expenses (**verify**).
- Crowdfunding of debt instruments and sukuk moved from the FinTech Lab into the CMA arranging licence in Sep 2025 (CMA_N_3862, verify).
- CMA FinTech Experimental Permit: the route for models outside the licences above. A permit holder must complete "commencement of business" requirements before going live (CMA announcements, 2025).

### Identity, AML and KYC
- Nafath biometric check for remote relationships: SAMA circular 44037856 (26 Nov 2022, in force). Its deadline was 31 Jan 2023, and a 2023 notice repeats the ban (verify). Integration claims follow `../core/sources.md`.
- Yaqeen (يقين) is Elm's electronic ID-verification service against National Information Center data. SAMA allowed it from 2015, with the customer's prior consent and no fee to the customer. The circular's current status is unstated (verify).
- Restrict new remote accounts (lower limits, for example) until the customer is validated. Verify identity before or during onboarding; deferral is a low-risk exception only (SAMA due-diligence rules, verify).
- The counter-fraud rules want phone-number ownership checked through a trusted party and multi-factor authentication beyond SMS OTP (secondary-only, from a search of the Rulebook).

### Sharia governance
- Banks: Shariah Governance Framework (2020). A committee of 3–5 members approves product contracts and the product manual, marketing ads and brochures (Art. 10(4), verify).
- Islamic windows of conventional banks: the same framework (Art. 17, enforced from 1 Jan 2023) requires Sharia-compliant assets and funding kept apart from the rest, with separate accounts, monthly separate financial statements and an annual internal audit. This is segregation, not blanket AAOIFI adoption.
- Finance companies: Shariah Governance Instructions (in force 1 Jan 2022). A committee of 2–5 approves product terms and contracts; marketing materials are not named. Apply this to the lending types the instructions list (verify).
- **Claim «متوافق مع أحكام الشريعة» only with the committee's approval behind it.** Using the claim without approval is inferred to be misleading under the advertising rules.

## Check before delivering

- [ ] Regulator and licence type named; "licensed by SAMA/CMA" appears only for entities on the official list.
- [ ] Finance ads: APR and term, in Arabic, with the supervision statement; no term-cost rate in place of the APR.
- [ ] BNPL copy shows no consumer fee beyond permitted late or collection charges; instalments ≤ 12; consent pop-ups present.
- [ ] Remote onboarding uses Nafath biometric; SMS OTP is not the only factor; Yaqeen or Nafath described as integrated only when it is live.
- [ ] Hosting plan noted; public or hybrid cloud use needs SAMA approval (`../compliance/data-protection.md`).
- [ ] Islamic-product names and claims cleared by the Shariah committee; profit wording, not interest.
- [ ] Every capital, cap, fee and date carries verify; open-banking PIS status rechecked.

## Sources

Verify on the SAMA Rulebook (rulebook.sama.gov.sa; it loads where sama.gov.sa failed TLS on 24 Oct 2026), SAMA's licensed-entities list, cma.gov.sa and openbanking.sama.gov.sa. Fintech Saudi (fintechsaudi.sa, the SAMA–CMA initiative launched 2018) publishes the Fintech Access Guide; its site failed TLS (unverified).

- Implementing Regulations, Law of Payments and Payment Services: https://rulebook.sama.gov.sa/en/node/1430
- BNPL rules: https://rulebook.sama.gov.sa/en/rules-regulating-buy-now-pay-later-bnpl-companies-0 ; cap circular, Arabic: https://rulebook.sama.gov.sa/ar/تعميم-بشأن-رفع-الحد-الأعلى-الوارد-في-الفقرة-1-من-المادة-الثانية-والعشرون-من-قواعد-تنظيم-شركات-الدفع ; English (prior-cap error): https://rulebook.sama.gov.sa/en/circular-re-increase-maximum-limit-stipulated-paragraph-1-article-twenty-second-rules-regulating
- Advertising rules: https://rulebook.sama.gov.sa/en/rules-advertising-products-and-services-provided-financial-institutions ; Consumer Financing Art. 17: https://rulebook.sama.gov.sa/en/article-17-advertising-consumer-financing-products
- Debt crowdfunding: https://rulebook.sama.gov.sa/en/rules-engaging-debt-based-crowdfunding
- Nafath biometric circular: https://rulebook.sama.gov.sa/en/biometric-authentication-remote-customer-relationship-initiationestablishment ; Yaqeen: https://rulebook.sama.gov.sa/en/node/6439
- Cyber Security Framework 3.4.3 Cloud: https://rulebook.sama.gov.sa/en/343-cloud-computing-0
- Shariah: https://rulebook.sama.gov.sa/en/article-10-responsibilities-shariah-committee ; Islamic windows, Art. 17: https://rulebook.sama.gov.sa/en/entiresection/2274 ; https://rulebook.sama.gov.sa/en/shariah-governance-instructions-finance-companies
- Lean and Neotek account-information-service licences, SAMA (26 Mar 2026): https://sama.gov.sa/ar-sa/MediaCenter/News/Pages/news-1136.aspx
- Open Banking: https://www.openbanking.sama.gov.sa/index-en.html ; release 2, SAMA (2 Sep 2024; indexed text, direct fetch timed out): https://www.sama.gov.sa/ar-sa/MediaCenter/News/Pages/news-1036.aspx
- CMA robo-advisory permit (2025): https://cma.gov.sa/en/MediaCenter/NEWS/pages/CMA_N_3732.aspx
- CMA debt crowdfunding (Sep 2025): https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3862.aspx ; robo framework (CMA, 5 Mar 2026): https://cma.gov.sa/MediaCenter/NEWS/Pages/CMA_N_3994.aspx
- Secondary-only: 2026 Drahim and Malaa open-banking licences (Zawya, Argaam, Sharikat Mubasher); Tabby and Tamara licence dates; the equity-crowdfunding framework (Lexis Middle East, 2022). Unreachable: sama.gov.sa news pages and the BNPL PDF (TLS), fintechsaudi.sa (TLS), CMA_N_3164 (404).
