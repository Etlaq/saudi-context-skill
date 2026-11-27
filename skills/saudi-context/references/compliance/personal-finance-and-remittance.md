# Personal finance, debt enforcement and remittances

Consumer banking, Iqama-expiry account freezes, SIMAH credit disputes, Najiz debt enforcement and travel bans, licensed remittances, and individual Zakat and charitable donations (as of 27 November 2026). For lender/PSP licensing, see `references/sectors/fintech.md`; for business Zakat and tax, see `references/compliance/tax-einvoicing.md`; for fraud/phishing, see `references/compliance/scams-and-fraud.md`.

## Quick answer

1. **Iqama expired and bank account frozen?** Renew Iqama in Absher first (`references/core/government-services.md`), then update ID details in your bank app or branch. Outgoing transfers and remittances are blocked while expired; incoming salary deposits typically still post (**secondary-only**).
2. **Credit report error?** File an electronic dispute on SIMAH (`simah.com`) or the MOLIM app with clearance/settlement proof; SIMAH and the lender have up to 30 business days to review (**secondary-only**).
3. **Unpaid debt or Najiz enforcement notice?** Check active execution files in Najiz (`najiz.sa`) and travel restrictions in Absher. Settle, agree an instalment plan via Najiz, or file an enforcement grievance with a licensed Saudi lawyer (`SKILL.md` default 8).
4. **Sending money abroad?** Use a SAMA-licensed bank or licensed remittance/exchange channel (e.g., Enjaz, Tahweel, STC Bank, urpay, barq). Never use informal hawala brokers.
5. **Donating or collecting charity?** Donate only through state-backed or NCNP-licensed channels (e.g., Ehsan, `ehsan.sa`). Never run or share personal WhatsApp or social-media fundraising drives.

## Defaults

- Never give personal investment, debt-restructuring or legal advice (`SKILL.md` default 8); explain the platform workflow and refer active enforcement or disputed debt to a licensed Saudi lawyer.
- Never quote SIMAH thresholds, grace periods or fine ceilings as absolute without noting **secondary-only** or **verify** where primary portal text could not be fetched.
- Always distinguish **licensed** remittance/donation channels from informal transfers or personal collection drives, which carry severe legal penalties.

## Core knowledge

### Bank accounts and Iqama-expiry freezes
- Residents open bank accounts with a valid Iqama and National Address (`references/localization/fields/contact-and-address.md`); Digital banks (STC Bank, D360, Vision Bank) and wallets (urpay, barq) operate under SAMA rules (`references/business/consumer-apps.md`).
- **Iqama expiry:** under SAMA account rules, banks must keep valid ID records (**secondary-only**). When an Iqama expires, banks restrict outgoing transfers, remittances, new beneficiaries, ATM withdrawals and new cards, with full restrictions reported around 90 days post-expiry and closure procedures after 180 days of inactivity (**secondary-only**). Incoming salary deposits usually still post (**secondary-only**).
- **New arrivals:** temporary remittance using a passport is reported for a short initial window (e.g., first 3 months before Iqama issuance) under strict limits; after that, a valid Iqama-linked account is required (**secondary-only**).
- **Unfreezing:** renew the Iqama in Absher, then trigger an ID update in the bank's app or visit a branch with the renewed Iqama.

### SIMAH credit reports and disputes
- **SIMAH (Saudi Credit Bureau)** records loans, credit cards, BNPL reporting (`references/sectors/fintech.md`) and defaults.
- **Disputes:** consumers can dispute inaccurate, outdated or fraudulent entries via SIMAH's portal or the **MOLIM** app with supporting documents (bank clearance letter, settlement receipt, court dismissal), with a reported review window of up to 30 business days (**secondary-only**; `simah.com` returned HTTP 403 on 27 Nov 2026).
- Accurate defaults cannot be erased by request; settling updates the status to settled (**secondary-only**).

### Personal debt enforcement and travel bans (Najiz)
- Unpaid bank loans, credit cards or enforceable instruments (e.g., promissory notes / `سند لأمر`) go to the Enforcement Court via **Najiz** (`najiz.sa`; `references/compliance/contracts-and-arbitration.md`).
- **Grace period:** after Najiz notifies an enforcement order, a statutory notice window (historically 5 working days) applies before coercive measures start (**secondary-only**; **verify** current Enforcement Law transition).
- **Coercive measures:** enforcement judges can order bank-account freezes and travel bans (**secondary-only**). Check active orders in Najiz and travel bans in Absher (*Inquiries > Travel Restrictions*).
- **Lifting a travel ban:** pay in full, record a court-approved settlement/instalment plan with the creditor in Najiz, or file an enforcement grievance (`منازعة تنفيذ`) in Najiz if the debt is paid or defective; closing the file lifts restrictions (**secondary-only**). Under updated enforcement rules, travel bans carry statutory duration caps (reported as 3 years initial, extendable under conditions; **secondary-only**).

### Remittances vs hawala
- Outbound transfers run through SAMA-licensed banks (including Enjaz, Tahweel) and licensed wallets/digital banks via SARIE/SWIFT corridors (`references/business/consumer-apps.md`).
- Licensed providers require active Iqama/Nafath verification. Informal money-transfer networks (hawala) bypass AML/KYC controls and expose users to fund loss and AML/fraud liability (**inferred** from AML controls).

### Individual Zakat, Ehsan and fundraising bans
- **No personal income tax** applies to wages in Saudi Arabia (`references/business/company-ownership.md`, **secondary-only**); business Zakat rules live in `references/compliance/tax-einvoicing.md`.
- **Individual Zakat and charity:** individuals can calculate and pay Zakat or Sadaqah through **Ehsan** (`ehsan.sa`, HTTP 200 verified 27 Nov 2026), the state-backed national charity platform, or charities licensed by the **National Center for Non-Profit Sector (NCNP)** (`ncnp.gov.sa`, HTTP 200 verified 27 Nov 2026).
- **Unlicensed fundraising is illegal:** under the Fundraising Law, only NCNP-licensed entities may collect public donations (**secondary-only**). Running or promoting informal collection drives on WhatsApp, social media or unlicensed sites carries reported penalties up to **SAR 500,000** and/or **2 years' imprisonment**, confiscation of funds, and **deportation** for non-Saudis (**secondary-only**).

## Sources

[Sources for this guide](../citations/compliance/personal-finance-and-remittance.md)
