# Tax and e-invoicing (ZATCA)

Invoice types, invoice fields, Phase 2 planning. VAT-number format: `../localization/fields/business-and-money.md`.

## Defaults

- ZATCA is the Zakat, Tax and Customs Authority (هيئة الزكاة والضريبة والجمارك). The e-invoicing program is Fatoora (الفوترة الإلكترونية).
- The standard VAT rate is 15% since 1 July 2020 (5% from 1 January 2018 to 30 June 2020). Configure the rate with an effective date; never hard-code `0.15` in components.
- **Prices shown to consumers include VAT.** Invoices break out the VAT amount.
- E-invoicing binds resident taxable persons and customers or third parties issuing tax invoices for them. Non-resident taxable persons need not issue e-invoices or e-notes (E-Invoicing Detailed Guideline, 3.1). Below-threshold, unregistered sellers issue no tax invoice. The rules below assume a resident, VAT-registered seller.
- Generate invoices in a compliant electronic system (Phase 1). Word, Excel, editable PDF and handwritten invoices fail.
- **Arabic is mandatory** on tax invoices; bilingual Arabic/English is fine. The invoice may use Western or Arabic-Indic digits; the XML takes Western digits.
- For Phase 2, choose a provider that demonstrates compliance for the intended configuration. ZATCA directory listing does not approve every product or implementation. Check in-house signing and XML with the official SDK and sandbox.
- Validate VAT numbers by their published shape only (`../localization/fields/business-and-money.md`); use real numbers and no invented check digit.
- Keep invoices for at least 6 years (longer for capital assets; **verify**).
- Money precision (XML Standard v1.2, 7.3 and 10): amounts take at most 2 decimals; unit prices and quantities may take more. Round final results half-up: document totals to 2 places; document-level category VAT (BT-117), then sum into BT-110. Never sum rounded line VAT. Section 10 mislabels category VAT as BT-110; sections 8.5, BR-CO-14 and BR-CO-17 distinguish them. Storage: `../localization/fields/business-and-money.md`.
- The backend or provider handles signing, submission and the compliant Phase 2 QR. The frontend collects data and displays the returned invoice. Frontend totals are estimates.

## Decision guide

- Confirm residency and VAT registration for freelancers, foreign or cross-border sellers. Saudi-VAT-registered non-residents have no e-invoicing duty (Guideline 3.1); check their other invoicing duties (**verify** with ZATCA).
- Ask whether sales are B2B/B2G or B2C to choose the invoice type:
  - B2B/B2G → standard tax invoice (فاتورة ضريبية). Include registered buyers' VAT numbers; in Phase 2, get ZATCA clearance before delivery.
  - B2C → simplified tax invoice (فاتورة ضريبية مبسطة). Report to ZATCA within 24 hours in Phase 2. Also permitted for B2B supplies under SAR 1,000 (**verify**).
- Ask whether ZATCA has notified the business of its Phase 2 wave. Notification comes at least 6 months ahead, based on revenue in reference years; thresholds keep falling. Until notified, apply Phase 1 and design for Phase 2.
- Use a provider or ERP module unless the team can maintain onboarding, signing, the hash chain, API failure handling and specification updates. Test the implementation even for a ZATCA-listed provider.
- Is VAT 15% for this supply? Some supplies are zero-rated (exports, international transport, certain medicines and medical equipment, qualifying precious metals) and some are exempt (certain financial services, residential rent). Ask if either may apply.
- Flag uncertain VAT registration. ZATCA's registration service page makes it mandatory above SAR 375,000 annual turnover, voluntary above SAR 187,500 (**verify**).

## Core knowledge

### E-invoicing phases

- Phase 1 (Generation), from 4 Dec 2021: invoices are generated and stored electronically, and simplified invoices carry a QR code.
- Phase 2 (Integration), from 1 Jan 2023, in waves: the solution integrates with the FATOORA platform via API. Wave 1 covered revenue above SAR 3bn; Wave 25 (announced 24 Jul 2026) covers VAT-taxable revenue above SAR 187,500 in any of 2022–2025, with integration from 1 Feb 2027 in the official Arabic announcement; its English version says "no later than" that date. Confirm the business's notified deadline with ZATCA (**verify**). The date is future as of 25 Oct 2026. ZATCA's news search showed no Wave 26 announcement then. Do not infer its threshold from VAT registration or earlier waves. Check the roll-out page.

### Phase 2 technical essentials

- Use UBL 2.1 XML, the legal invoice. Share it in a PDF/A-3 with embedded XML if needed.
- CSID (Cryptographic Stamp Identifier): onboard each device or solution through ZATCA compliance and production APIs: Fatoora-portal OTP, CSR, compliance-check invoices, then production CSID. Renew before expiry; secure private keys.
- Cryptographic stamp: an ECDSA signature, a SHA-256 invoice hash, a previous-invoice-hash (PIH) chain, an invoice counter and a UUID.
- QR code: TLV (1-byte tag, 1-byte length, UTF-8 value), then Base64, up to 700 characters (an older guide said 500). Tags 1–5: seller name, VAT number, timestamp, total with VAT, VAT total. Phase 2 adds the hash (6), signature (7), public key (8) and, for simplified invoices, ZATCA's signature over the stamp certificate (9). A very long Arabic seller name may exceed tag 1's one-byte length (inferred).
- Correct mistakes with credit or debit notes referencing the original invoice and a reason. Never edit or delete issued invoices.
- Block issued-invoice deletion or editing, counter resets, system-time changes, uncontrolled access and stamping-key exports.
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

- Saudi/GCC-owned businesses pay zakat at 2.5% of the zakat base per Hijri year. Pro-rate other year lengths by days (2.5% ÷ Hijri-year days × actual days; about 2.5777% for a 365-day Gregorian year). Use the current Zakat Implementing Regulation's period rule (**verify** article and wording).
  - Individuals' zakat is voluntary; ZATCA's Zakaty app covers stocks and funds (ZATCA, Mar 2024, **verify**). Companies' foreign investments follow Zakat Bylaws Arts. 44–47 (2024, **secondary-only**). Trading vs investment methods for shares: `../sectors/capital-markets.md`.
- Corporate income tax (20%, **verify**) on the non-Saudi ownership share.
- Withholding tax on payments to non-residents: 5% on dividends, reducible by treaty with a DTT form and residence certificate (PwC, reviewed Jul 2026; **secondary-only**).
- Capital gains (non-residents): 20% on gains from Saudi shares, notified and paid within 60 days (**secondary-only**). For exchange-traded shares, CMA's FAQ says non-resident foreign investors' gains "are not subject to tax" (**verify**). ZATCA administers tax; its sources are narrower. Its capital-gains guide reportedly limits the exemption to securities traded on the Saudi Exchange that were not held from before 30 Jul 2004, and an archived ZATCA FAQ reportedly taxes a non-resident legal entity's gains (Implementing Regulations Art. 1(2)(b)); neither page loaded on 25 Oct 2026 (**unverified**). Keep the conflict open and confirm with ZATCA. Never extend the exemption to private-company stakes. Investor-facing detail: `../sectors/capital-markets.md`.
- Excise tax applies to tobacco, sweetened drinks and energy drinks. From the beginning of 2026, ZATCA's sweetened-drink tiers are SAR 0/L for artificial-sweetener-only drinks or sugar below 5 g/100 ml, SAR 0.79/L for 5–7.99 g/100 ml and SAR 1.09/L for 8 g/100 ml or more (**verify**). Its FAQ also retains an older 50%-of-retail-price entry. Use the dated tiers; confirm classification with ZATCA before calculating.
- RETT (Real Estate Transaction Tax), 5% (**verify**), on property disposals (not VAT).

## Check before delivering

- [ ] Seller residency and VAT registration confirmed before applying e-invoice rules.
- [ ] VAT treatment assigned per supply; 15% only for standard-rated supplies.
- [ ] "ZATCA-compliant" invoices come from a compliant system.
- [ ] Every tax invoice has Arabic and the correct title (فاتورة ضريبية / فاتورة ضريبية مبسطة).
- [ ] Standard (B2B) invoices cleared, buyer VAT number included where applicable; simplified (B2C) invoices reported.
- [ ] QR (TLV + Base64) and signing come from the SDK, a qualified provider or the backend; XML uses Gregorian dates and Western digits.
- [ ] Amounts use 2-decimal precision (integer halalas fit); unit prices and quantities retain precision. Half-up rounding follows ZATCA boundaries: document totals, BT-117 per category, then their BT-110 sum.
- [ ] Phase 2 wave deadlines and thresholds checked against ZATCA; zakat, VAT and RETT kept distinct; zakat for a non-Hijri year pro-rated by days.

## Sources

Check rates, wave thresholds and technical specs each time against ZATCA's e-invoicing regulations, XML and security standards, roll-out page, developer portal, SDK and sandbox.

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
