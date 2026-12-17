# Sector: Fintech (KSA)

Regulators and licences for payments, BNPL, consumer and SME finance, open banking, investment and crowdfunding. Payment UX and PSP roles: `references/business/sales-ecommerce.md`. Ad licensing: `references/business/marketing-channels-and-compliance.md`. Hosting: `references/compliance/data-protection.md`. Nafath: `references/localization/digital-product-launch.md`. Consumer wallets, banks and BNPL brands: `references/business/consumer-apps.md`.

## Defaults

- SAMA covers payments, banking, finance companies (consumer, BNPL, SME, debt crowdfunding through lending platforms) and open banking. The CMA covers securities: investment, robo-advice and equity crowdfunding. Both regulators may cover the same product.
- Check distinct SAMA permissions for holding funds, lending, wallets, payment initiation and account information. User consent to bank-data access or a licensed PSP integration grants no regulated-service permission (`references/business/sales-ecommerce.md`). Say "licensed by SAMA" only for entities on its licensed-entities list.
- Finance ads show the APR (معدل النسبة السنوي) and finance term where required, never a term-cost rate instead. Use Arabic unless targeting non-Arabic speakers. The ad states that the firm is supervised by SAMA (rules below, **verify**).
- Remote onboarding for any SAMA-supervised institution uses Nafath biometric verification at high assurance or above. SMS OTP alone is not enough (SAMA circular 44037856, **verify**).
- Host in the Kingdom by default. SAMA-regulated clients need SAMA approval for public or hybrid cloud (private cloud is out of scope), and explicit approval for cloud outside Saudi Arabia (Cyber Security Framework 3.4.3, **verify**). Detail: `references/compliance/data-protection.md`. Region status and CST classes: `references/localization/cloud-and-ai-providers.md`.
- Write Sharia-structured products in Sharia terms. Say ربح or هامش الربح and تكلفة الأجل rather than فائدة, and name the contract (مرابحة، تورق، إجارة). Show the APR anyway, as SAMA requires. The wording is **de facto**; the APR duty is regulatory.

## Decision guide

| Product | Regulator and route | Ask |
|---|---|---|
| Wallet, stored value, acquiring, transfers | SAMA licence under the Law of Payments and Payment Services: Micro or Major Payment Institution, Micro or Major E-Money Institution | Does the firm hold customer funds? What volumes does it expect? |
| Account information (AIS) or payment initiation (PIS) | SAMA licence for open banking, usually after the sandbox | Read data or move money? |
| BNPL with no cost to the consumer | SAMA BNPL licence under the Finance Companies Control Law | Is any fee or markup charged to the consumer? If so, it is consumer finance, not BNPL (**inferred**) |
| Consumer or SME lending with a cost | SAMA finance-company licence; APR rules; Shariah governance | Which activity type is it? Is there a Shariah committee? |
| Debt crowdfunding (lenders fund businesses) | SAMA licence (lending platforms; crowdfunding of CMA debt instruments and sukuk is a CMA arranging activity) | Borrowers must be Saudi-registered businesses, not consumers |
| Equity crowdfunding, robo-advice, investment app | CMA authorisation: arranging (crowdfunding, including debt instruments and sukuk since Sep 2025, CMA_N_3862, **verify**); Managing Investments or Managing Investments and Operating Funds (robo-advice, CMA announcement of 5 Mar 2026, **verify**); dealing (brokerage). FinTech Lab permit for models outside these. Stock trading and investing abroad: `references/sectors/capital-markets.md` | Arranging, advising or managing? |
| Unproven model | SAMA Regulatory Sandbox (on-tap) or CMA FinTech Lab | Which regulator owns the activity? |

Check whether the product operates a payment service or uses a licensed PSP at checkout. See Payment states in `references/business/sales-ecommerce.md` for PSP roles and payment states.

Ask the client's licence status before writing copy or designing onboarding and hosting; confirm the entity on SAMA's or the CMA's official register. For Islamic finance, the Shariah committee approves terms and, for banks, ads.

## Core knowledge

### Payments (SAMA)
- The Law of Payments and Payment Services is Royal Decree M/26, 1443H (**verify**). Its Implementing Regulations were issued 13 Jun 2023 and replaced the 2020 PSP regulations. Licence types: Micro PI, Major PI, Micro EMI, Major EMI, Payment Initiation Services, Payment Account Information Services.
- A Micro PI may be an LLC; Major PI, Major EMI and Micro EMI must be joint-stock companies. Issuance fee: SAR 20,000 for micro, PIS and AIS licences, SAR 50,000 for major. Licences run up to 5 years, and the company must be established within 180 days of in-principle approval (all **verify**; capital figures not read).
- Digital banks (STC Bank, D360, Vision Bank; EZ Bank is licensed but not yet operating) and the barq wallet: names and status in `references/business/consumer-apps.md`.

### Open banking
- SAMA's Open Banking Framework released account information (release 1) in Nov 2022. Release 2, payment initiation, was announced 2 Sep 2024 (**verify**).
- An Open Banking Lab offers conformance testing (openbanking.sama.gov.sa).
- SAMA announced account-information-service licences for Lean and Neotek on 26 Mar 2026 after sandbox testing (**verify**). SAMA announced AIS licences for Tatbiq Darahem on 10 May and Malaa on 22 July 2026. Live PIS was not confirmed (**unverified**). Don't promise "pay from your bank account" until the provider's licence covers PIS.

### BNPL (SAMA)
- Rules Regulating BNPL Companies (circular 17 Dec 2023, in force). BNPL means financing with no term cost to the consumer. The provider is a SAMA-licensed joint-stock company.
- Limits (all **verify**): capital SAR 5m, at most 12 instalments, no cash and electronic collection only. Outstanding financing per individual consumer is capped at SAR 10,000 under circular 472038475 of 24 Dec 2025, marked in force. Use the Arabic circular: it raises the prior SAR 5,000 cap. English incorrectly calls the prior cap SAR 10,000. Company exposure may reach 20× capital and reserves.
- Check credit with consent and report to a licensed credit bureau. Get pop-up consents and a clear signed contract first. Only delay penalties and collection fees are allowed, and certain administrative fees were suspended in 1446H (**verify**).
- Saudization: 50% Saudi at launch, rising 5 points a year to 75% (**verify**).
- Counter-Fraud Fundamental Requirements set BNPL controls effective 13 Apr 2026 (**secondary-only**, from a search of the Rulebook).
- SAMA lists Tabby Finance and Tamara Finance. Check the activity authorised for the named legal entity in the live finance register (**verify**).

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
- Influencers also need Mawthooq (`references/business/marketing-channels-and-compliance.md`). Whether a creator promoting a finance product counts as the institution's "third party" is **inferred**.

### Crowdfunding and investment
- Debt crowdfunding (SAMA), rules of 1 Dec 2021 (**verify**): capital SAR 5m, outstanding finance up to 40× capital and reserves unless SAMA gives written non-objection. Exceptions to the SAR 7.5m per-MSME limit apply to licensed real-estate developers or with written SAMA non-objection. Keep investor money in a segregated collection account. No consumer lending and no cash.
- Equity crowdfunding (CMA): a 2022 amendment to the Capital Market Institutions Regulations lets authorised "arranging" firms run platforms (**secondary-only**).
- Robo-advice (CMA announcement, 5 Mar 2026): providers need a Managing Investments or Managing Investments and Operating Funds licence; notify strategies and changes to CMA before making them available, test algorithms at least 10 days before client access and show performance net of actual expenses (**verify**).
- Crowdfunding of debt instruments and sukuk moved from the FinTech Lab into the CMA arranging licence in Sep 2025 (CMA_N_3862, **verify**).
- CMA FinTech Experimental Permit: the route for models outside the licences above. A permit holder must complete "commencement of business" requirements before going live (CMA announcements, 2025).

### Identity, AML and KYC
- Nafath biometric check for remote relationships: SAMA circular 44037856 (26 Nov 2022, in force). Its deadline was 31 Jan 2023, and a 2023 notice repeats the ban (**verify**). Describe Nafath or Yaqeen as integrated only when live (`references/core/sources.md`).
- Yaqeen (يقين) is Elm's electronic ID-verification service against National Information Center data. SAMA allowed it from 2015, with the customer's prior consent and no fee to the customer. The circular's current status is unstated (**verify**).
- Restrict new remote accounts (lower limits, for example) until the customer is validated. Verify identity before or during onboarding; deferral is a low-risk exception only (SAMA due-diligence rules, **verify**).
- Counter-fraud rules require trusted-party phone-ownership checks and multi-factor authentication beyond SMS OTP (**secondary-only**, from a search of the Rulebook).

### Sharia governance
- Banks: Shariah Governance Framework (2020). A 3–5-member committee approves product contracts, product manuals, ads and brochures (Art. 10(4), **verify**).
- Islamic windows of conventional banks: the same framework (Art. 17, enforced from 1 Jan 2023) requires Sharia-compliant assets and funding kept apart from the rest, with separate accounts, monthly separate financial statements and an annual internal audit. This is segregation, not blanket AAOIFI adoption.
- Finance companies: Shariah Governance Instructions (in force 1 Jan 2022). A 2–5-member committee approves product terms and contracts; marketing materials are not named. Applies to the listed lending types (**verify**).
- Use «متوافق مع أحكام الشريعة» only with committee approval; an unsupported claim is inferred to mislead under advertising rules.

## Sources

[Sources for this guide](../citations/sectors/fintech.md)
