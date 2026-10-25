# Tax and e-invoicing (ZATCA)

Use this reference to choose invoice types, collect invoice fields and plan Phase 2 integration. VAT-number format: `../localization/fields/business-and-money.md`.

## Defaults

- The authority is ZATCA, the Zakat, Tax and Customs Authority (هيئة الزكاة والضريبة والجمارك). The e-invoicing program is Fatoora (الفوترة الإلكترونية).
- The standard VAT rate is 15% since 1 July 2020 (5% from 1 January 2018 to 30 June 2020). Read the rate from configuration with an effective date; components hold no hard-coded `0.15`.
- **Prices shown to consumers include VAT.** Invoices break out the VAT amount.
- Check applicability first. E-invoicing binds taxable persons resident in the Kingdom, and a customer or third party issuing tax invoices on their behalf; non-resident taxable persons need not issue e-invoices or e-notes (E-Invoicing Detailed Guideline, 3.1). A seller below the VAT threshold and unregistered issues no tax invoice at all. Everything below assumes a resident, VAT-registered seller.
- Invoices are generated electronically by a compliant system (Phase 1). Word, Excel, editable PDF and handwritten invoices fail this.
- **Arabic is mandatory** on tax invoices; bilingual Arabic/English is fine. The invoice may use Western or Arabic-Indic digits; the XML takes Western digits.
- For Phase 2, recommend a provider that can demonstrate compliance for the intended configuration. ZATCA's provider directory is indicative; listing does not approve every product or implementation. For an in-house integration, use the official SDK and sandbox to check signing and XML.
- Validate VAT numbers by their published shape only (`../localization/fields/business-and-money.md`); use real numbers and no invented check digit.
- Keep invoices for at least 6 years (longer for capital assets; **verify**).
- Money precision per type (XML Standard v1.2, 7.3 and 10): amounts take at most 2 decimals; unit prices and quantities may carry more. Round half-up on final results, document totals to 2 places, VAT per category at document level (BT-117), then sum those category amounts into BT-110. Do not sum rounded line VAT. Section 10 mislabels the category amount as BT-110; sections 8.5, BR-CO-14 and BR-CO-17 distinguish the two. Storage rule: `../localization/fields/business-and-money.md`.
- Signing, submission and the compliant Phase 2 QR belong to a backend or provider. The frontend collects data and displays the invoice a backend or provider returns; any total it computes is a display estimate.

## Decision guide

- Resident and VAT-registered? Ask before specifying invoices for freelancers, foreign or cross-border sellers. A non-resident registered for Saudi VAT has no e-invoicing duty (Guideline 3.1); its invoicing duties are a separate question (**verify** with ZATCA).
- B2B/B2G or B2C? This decides the invoice type, so ask if it's unclear:
  - B2B/B2G → standard tax invoice (فاتورة ضريبية). It needs the buyer's VAT number (when registered), and in Phase 2 it must be cleared by ZATCA before it goes to the buyer.
  - B2C → simplified tax invoice (فاتورة ضريبية مبسطة). In Phase 2 it is reported to ZATCA within 24 hours. A seller may also use it for B2B supplies under SAR 1,000 (**verify**).
- Is the business in a Phase 2 wave? ZATCA notifies each wave at least 6 months ahead, by revenue in reference years, and the thresholds keep falling. Ask whether they've been notified. If not, Phase 1 rules still apply, but design for Phase 2.
- Use a provider or ERP module unless the team can maintain onboarding, signing, the hash chain, API failure handling and specification updates. Test the actual implementation even when the provider appears in ZATCA's directory.
- Is VAT 15% for this supply? Some supplies are zero-rated (exports, international transport, certain medicines and medical equipment, qualifying precious metals) and some are exempt (certain financial services, residential rent). If the supply might fall into one of these, ask.
- Is the business VAT-registered? Registration is mandatory above a turnover threshold (SAR 375,000 a year; voluntary above SAR 187,500, per ZATCA's registration service page; **verify**). If unsure, flag it.

## Core knowledge

### E-invoicing phases

- Phase 1 (Generation), from 4 Dec 2021: invoices are generated and stored electronically, and simplified invoices carry a QR code.
- Phase 2 (Integration), from 1 Jan 2023, in waves: the solution integrates with the FATOORA platform via API. Wave 1 covered revenue above SAR 3bn; Wave 25 (announced 24 Jul 2026) covers VAT-taxable revenue above SAR 187,500 in any of 2022–2025, with integration from 1 Feb 2027 in the official Arabic announcement; its English version says "no later than" that date. Confirm the business's notified deadline with ZATCA (**verify**). The date is still future as of 25 Oct 2026. No Wave 26 announcement was found in ZATCA's news search on that date; do not guess its threshold from VAT registration rules or earlier waves. Check ZATCA's roll-out page for the business's wave.

### Phase 2 technical essentials

- Format is UBL 2.1 XML. A PDF/A-3 with the XML embedded is allowed for sharing, but the XML is the legal invoice.
- CSID (Cryptographic Stamp Identifier): each device or solution is onboarded through ZATCA's compliance and production APIs, with an OTP from the Fatoora portal, a CSR, compliance-check invoices and then a production CSID. Renew before expiry; keep private keys in secure storage.
- Cryptographic stamp: an ECDSA signature, a SHA-256 invoice hash, a previous-invoice-hash (PIH) chain, an invoice counter and a UUID.
- QR code: TLV (1-byte tag, 1-byte length, UTF-8 value), then Base64, up to 700 characters (an older guide said 500). Tags 1–5: seller name, VAT number, timestamp, total with VAT, VAT total. Phase 2 adds the hash (6), signature (7), public key (8) and, for simplified invoices, ZATCA's signature over the stamp certificate (9). The one-byte length means a very long Arabic seller name may not fit in tag 1 (inferred).
- Credit and debit notes reference the original invoice and give a reason. Correct mistakes with a note; an issued invoice stays unedited and undeleted.
- The solution must block deleting or editing issued invoices, resetting the counter, changing the system time, uncontrolled access and exporting the stamping keys.
- Check XML and QR output with ZATCA's SDK and validator before going live.

### Invoice content

VAT Implementing Regulations, Art. 53:

- Standard: issue date and sequential number; supplier VAT number, name and address; buyer name, address and VAT number where applicable; supply date if different; description and quantity; unit price excluding VAT; discounts; taxable amount, rate and VAT in SAR; the reason when the standard rate doesn't apply; the total including VAT.
- Simplified: issue date; supplier name, address and VAT number; description; total; VAT amount, or a statement that the total includes it. No buyer VAT number.
- Display: subtotal before VAT (`المجموع قبل الضريبة`), VAT at the rate (`ضريبة القيمة المضافة 15%`), total including VAT (`الإجمالي شامل الضريبة`); the QR scannable at print size. The titles فاتورة ضريبية / فاتورة ضريبية مبسطة are required.

### Fields to collect

XML Implementation Standard v1.2:

| Field | Rule | Constraint |
|---|---|---|
| Buyer VAT number | BR-KSA-44 | `^3\d{13}3$`; absent on export invoices (BR-KSA-46) |
| Buyer name | BR-KSA-42 | required on standard invoices |
| Other buyer ID when no VAT number | BR-KSA-14, BR-KSA-81 | scheme `TIN CRN MOM MLS 700 SAG NAT GCC IQA PAS OTH` |
| Seller ID scheme | BR-KSA-08 | `CRN MOM MLS 700 SAG OTH` |
| Buyer address (country SA) | BR-KSA-63, BR-KSA-67 | street, building number, postal code (5 digits), city, district, country |
| Seller building number / postal code | BR-KSA-37 / BR-KSA-66 | 4 digits / 5 digits |
| Dates | BR-KSA-F-01 | Gregorian `YYYY-MM-DD`, never Hijri |
| Amounts | BT-110, BT-112 | Western digits |

The 2023 standard lists `CRN` and `700` separately; it predates the 2025 Commercial Register Law. BR-KSA-14's inline list omits `PAS` while its bullets include it.

### Other taxes

- Zakat for Saudi/GCC-owned businesses: 2.5% of the zakat base for a Hijri year. A zakat year of another length is pro-rated by days (2.5% ÷ Hijri-year days × actual days; about 2.5777% for a 365-day Gregorian year). Take the period rule from the current Zakat Implementing Regulation (**verify** article and wording).
  - Individuals' zakat is voluntary; ZATCA's Zakaty app covers stocks and funds (ZATCA, Mar 2024, **verify**). Companies' foreign investments follow Zakat Bylaws Arts. 44–47 (2024, **secondary-only**). Trading vs investment methods for shares: `../sectors/capital-markets.md`.
- Corporate income tax (20%, **verify**) on the non-Saudi ownership share.
- Withholding tax on payments to non-residents: 5% on dividends, reducible by treaty with a DTT form and residence certificate (PwC, reviewed Jul 2026; **secondary-only**).
- Capital gains (non-residents): 20% on gains from Saudi shares, notified and paid within 60 days (**secondary-only**). Exchange-traded shares: the CMA FAQ says non-resident foreign investors' capital gains "are not subject to tax" (**verify**), but ZATCA administers the tax and its sources are narrower. Its capital-gains guide reportedly limits the exemption to securities traded on the Saudi Exchange that were not held from before 30 Jul 2004, and an archived ZATCA FAQ reportedly taxes a non-resident legal entity's gains (Implementing Regulations Art. 1(2)(b)); neither page loaded on 25 Oct 2026 (**unverified**). Leave the conflict open, never extend the exemption to private-company stakes, and confirm with ZATCA. Investor-facing detail: `../sectors/capital-markets.md`.
- Excise tax applies to tobacco, sweetened drinks and energy drinks. From the beginning of 2026, ZATCA's sweetened-drink tiers are SAR 0/L for artificial-sweetener-only drinks or sugar below 5 g/100 ml, SAR 0.79/L for 5–7.99 g/100 ml and SAR 1.09/L for 8 g/100 ml or more (**verify**). Its FAQ also retains an older 50%-of-retail-price entry. Use the dated tier entry and confirm classification with ZATCA before calculating tax.
- RETT (Real Estate Transaction Tax), 5% (**verify**), on property disposals (not VAT).

## Check before delivering

- [ ] The seller's residency and VAT registration were settled before e-invoice requirements were applied.
- [ ] Each supply has the applicable VAT treatment. Use 15% only for standard-rated supplies.
- [ ] "ZATCA-compliant" is said only of invoices from a compliant system.
- [ ] Every tax invoice has Arabic and the correct title (فاتورة ضريبية / فاتورة ضريبية مبسطة).
- [ ] Standard (B2B) invoices are cleared, with the buyer's VAT number where applicable; simplified (B2C) invoices are reported.
- [ ] The QR is TLV + Base64; QR and signing come from the SDK, a qualified provider or the backend.
- [ ] The XML uses Gregorian dates and Western digits.
- [ ] Amounts are 2-decimal (integer halalas fit); unit prices and quantities keep their precision; rounding is half-up at ZATCA's boundaries (document totals, BT-117 per category, then BT-110 as their sum).
- [ ] Phase 2 wave deadlines and thresholds were checked against ZATCA.
- [ ] Zakat, VAT and RETT are kept distinct; zakat for a non-Hijri year is pro-rated by days.

## Sources

Check rates, wave thresholds and technical specs every time against ZATCA's e-invoicing regulations, the XML and security standards, the roll-out page, the developer portal, the SDK and the sandbox.

- ZATCA e-invoicing (Fatoora): https://zatca.gov.sa/en/E-Invoicing/Pages/default.aspx ; roll-out phases: https://zatca.gov.sa/en/E-Invoicing/Introduction/Pages/Roll-out-phases.aspx ; Wave 25, Arabic (controlling wording): https://zatca.gov.sa/ar/MediaCenter/News/Pages/Wave25-E-invoicing.aspx ; English (deadline wording differs): https://zatca.gov.sa/en/MediaCenter/News/Pages/Wave25-E-invoicing.aspx
- E-Invoicing Detailed Guidelines: https://zatca.gov.sa/en/E-Invoicing/Introduction/Guidelines/Documents/E-Invoicing_Detailed__Guideline.pdf
- XML Implementation Standard v1.2: https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_XML_Implementation_Standard_%20vF.pdf ; Security Features Standards v1.2: https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf
- VAT Implementing Regulations (English, unofficial translation): https://zatca.gov.sa/en/RulesRegulations/Taxes/Documents/Implmenting%20Regulations%20of%20the%20VAT%20Law_EN.pdf ; ZATCA VAT: https://zatca.gov.sa/en/RulesRegulations/Taxes/Pages/default.aspx
- Developer portal and SDK: https://sandbox.zatca.gov.sa
- Capital gains: CMA FAQs https://cma.gov.sa/en/RulesRegulations/FAQ/Pages/FAQs.aspx ; ZATCA guide (404 on 25 Oct 2026) https://www.zatca.gov.sa/en/MediaCenter/Publications/Documents/Income%20tax%20on%20capital%20gains%20from%20restructuring%20events.pdf ; archived FAQ 54 (no content returned) https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx?page=Tax-FAQs-54
- Zakat: ZATCA FAQ archive (day-count rule): https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx ; ZATCA rules and regulations: https://zatca.gov.sa/en/RulesRegulations/Taxes/Pages/default.aspx
- ZATCA provider directory and its limitations: https://www.zatca.gov.sa/ar/E-Invoicing/SolutionProviders/Pages/SolutionProvidersDirectory.aspx
- ZATCA excise FAQ, including the 2026 sweetened-drink tiers: https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx?cat=4
- Second sources: PwC tax summaries (rate history); EY and KPMG (Wave 25).
- VAT registration thresholds: https://zatca.gov.sa/en/eServices/Pages/eServices-002.aspx
- Unverified or secondary-only: VAT rate history (secondary-only); waves 1–23 thresholds and dates (secondary-only or unverified); penalty amounts, reportedly SAR 5,000–50,000 per violation (secondary-only); the article number for record retention (unverified); QR tag 9's official wording is garbled in ZATCA's text.
