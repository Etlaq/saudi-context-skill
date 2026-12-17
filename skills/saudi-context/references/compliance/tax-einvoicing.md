# Tax and e-invoicing (ZATCA)

Choose the invoice type, collect the required fields and plan for Phase 2. For the VAT-number format, see `references/localization/fields/business-and-money.md`.

## Defaults

- ZATCA is the Zakat, Tax and Customs Authority (هيئة الزكاة والضريبة والجمارك). The e-invoicing program is Fatoora (الفوترة الإلكترونية).
- The standard VAT rate has been 15% since 1 July 2020 (5% from 1 January 2018 to 30 June 2020). Configure the rate with an effective date; never hard-code `0.15` in components.
- **Prices shown to consumers include VAT.** Invoices break out the VAT amount.
- E-invoicing binds resident taxable persons and customers or third parties issuing tax invoices for them. Non-resident taxable persons need not issue e-invoices or e-notes (E-Invoicing Detailed Guideline, 3.1). Below-threshold, unregistered sellers issue no tax invoice. The rules below assume a resident, VAT-registered seller.
- Generate invoices in a compliant electronic system (Phase 1). Word, Excel, editable PDF and handwritten invoices don't qualify.
- **Arabic is mandatory** on tax invoices; bilingual Arabic/English is fine. The invoice may use Western or Arabic-Indic digits; the XML takes Western digits.
- For Phase 2, pick a provider that can demonstrate compliance for your configuration; a ZATCA directory listing does not approve every product or implementation. Test every implementation, in-house or through a ZATCA-listed provider, against the official SDK and sandbox.
- Validate VAT numbers by published shape only (`references/localization/fields/business-and-money.md`). Use real numbers and invent no check digit.
- Keep VAT invoices and records for at least six years from the end of the relevant tax period (VAT Implementing Regulations, Art. 66). Capital assets have longer retention periods.
- Money precision (XML Standard v1.2, 7.3 and 10): amounts take at most 2 decimals; unit prices and quantities may take more. Round final results half-up: document totals to 2 places; document-level category VAT (BT-117), then sum into BT-110. Never sum rounded line VAT. Section 10 mislabels category VAT as BT-110; sections 8.5, BR-CO-14 and BR-CO-17 distinguish them. Storage: `references/localization/fields/business-and-money.md`.
- The backend or provider handles signing, submission and the compliant Phase 2 QR. The frontend collects data and displays the returned invoice. Frontend totals are estimates.

## Decision guide

- Confirm residency and VAT registration for freelancers, foreign or cross-border sellers; Saudi-VAT-registered non-residents have no e-invoicing duty (Guideline 3.1); check their other invoicing duties (**verify** with ZATCA).
- Ask whether sales are B2B/B2G or B2C to choose the invoice type:
  - B2B/B2G → standard tax invoice (فاتورة ضريبية). Include registered buyers' VAT numbers; in Phase 2, get ZATCA clearance before delivery.
  - B2C → simplified tax invoice (فاتورة ضريبية مبسطة). Report to ZATCA within 24 hours in Phase 2. Also permitted for B2B supplies under SAR 1,000 (**verify**).
- Ask whether ZATCA has notified the business of its Phase 2 wave. Notification comes at least 6 months ahead (**verify**), based on revenue in reference years; thresholds keep falling. Until notified, apply Phase 1 and design for Phase 2.
- Use a provider or ERP module unless the team can maintain onboarding, signing, the hash chain, API failure handling and specification updates.
- Is VAT 15% for this supply? Some supplies are zero-rated (exports, international transport, certain medicines and medical equipment, qualifying precious metals) and some are exempt (certain financial services, residential rent); ask whether either applies.
- Flag uncertain VAT registration. ZATCA's registration service page makes it mandatory above SAR 375,000 annual turnover, voluntary above SAR 187,500 (**verify**).

## Core knowledge

### E-invoicing phases

- Phase 1 (Generation), from 4 Dec 2021 (**verify**): invoices are generated and stored electronically, and simplified invoices carry a QR code.
- Phase 2 (Integration), from 1 Jan 2023, in waves: the solution integrates with the FATOORA platform via API. Wave 1 covered revenue above SAR 3bn, and each later wave lowered the threshold. Wave 24 (announced 26 Sep 2025) covered revenue above SAR 375,000 in any of 2022–2024, integrating by 30 Jun 2026. Wave 25 (announced 24 Jul 2026) covers VAT-taxable revenue above SAR 187,500 in any of 2022–2025, with integration from 1 Feb 2027 in the official Arabic announcement; its English version says "no later than" that date. Confirm the business's notified deadline with ZATCA (**verify**). The latest announcement located by 27 Nov 2026 was Wave 25. Waves 2–23 are on ZATCA's roll-out page; revenue above SAR 375,000 in any of 2022–2024 means Wave 24 or earlier, whose deadlines have passed; ZATCA's notification to the business decides. Do not infer a Wave 26 threshold from VAT registration or earlier waves. Check the roll-out page.

### Phase 2 technical essentials

- The legal invoice is UBL 2.1 XML. When you need a shareable copy, use a PDF/A-3 with embedded XML.
- CSID (Cryptographic Stamp Identifier): onboard each device or solution through ZATCA compliance and production APIs: Fatoora-portal OTP, CSR, compliance-check invoices, then production CSID. Renew before expiry; secure private keys.
- Cryptographic stamp: an ECDSA signature, a SHA-256 invoice hash, a previous-invoice-hash (PIH) chain, an invoice counter and a UUID.
- QR code: TLV (1-byte tag, 1-byte length, UTF-8 value), then Base64, up to 700 characters (an older guide said 500). Tags 1–5: seller name, VAT number, timestamp, total with VAT, VAT total. Phase 2 adds the hash (6), signature (7), public key (8) and, for simplified invoices, ZATCA's signature over the stamp certificate (9). A very long Arabic seller name may exceed tag 1's one-byte length (**inferred**).
- Correct mistakes with credit or debit notes referencing the original invoice and a reason. Never edit or delete issued invoices.
- Block issued-invoice deletion or editing, counter resets, system-time changes, uncontrolled access and stamping-key exports.
- Check XML and QR output with ZATCA's SDK and validator before going live.

### Payment succeeded but the invoice response is missing

- Separate payment from clearance or reporting. On timeout check the provider record and submission ID before retrying. Preserve the original transaction and audit trail. Never charge again to regenerate an invoice (**inferred**).
- For a failure preventing generation or integration, notify ZATCA via its prescribed channel (**verify** current incident procedure). After recovery, reconcile the affected transactions. Use compliant XML to clear standard invoices or report simplified ones, as applicable. A rejected submission needs diagnosis and correction. Never mark a timeout as clearance.

### Invoice content

VAT Implementing Regulations, Art. 53:

- Standard: issue date and sequential number; supplier VAT number, name and address; buyer name, address and VAT number where applicable; supply date if different; description and quantity; unit price excluding VAT; discounts; taxable amount, rate and VAT in SAR; the reason when the standard rate doesn't apply; the total including VAT.
- Simplified: issue date; supplier name, address and VAT number; description; total; show VAT amount. A VAT-inclusive label cannot replace the required numeric VAT data in the QR or XML. No buyer VAT number.
- Display: subtotal before VAT (`المجموع قبل الضريبة`), VAT at the rate (`ضريبة القيمة المضافة 15%`), total including VAT (`الإجمالي شامل الضريبة`); the QR scannable at print size. The titles فاتورة ضريبية / فاتورة ضريبية مبسطة are required.

### Fields to collect

XML Implementation Standard v1.2:

| Field | Rule | Constraint |
|---|---|---|
| Buyer VAT number | BR-KSA-44 | `^3\d{13}3$`; absent on export invoices (BR-KSA-46) |
| Buyer name | BR-KSA-42 | required on standard invoices |
| Other buyer ID when no VAT number | BR-KSA-14, BR-KSA-81 | scheme `TIN CRN MOM MLS 700 SAG NAT GCC IQA PAS OTH` |
| Seller ID scheme | BR-KSA-08 | `CRN MOM MLS 700 SAG OTH` |
| Buyer address (country SA) | BR-KSA-63, BR-KSA-67 | street, building number (4 digits under SPL format), postal code (5 digits), city, district, country |
| Seller building number / postal code | BR-KSA-37 / BR-KSA-66 | 4 digits / 5 digits |
| Dates | BR-KSA-F-01 | Gregorian `YYYY-MM-DD`, never Hijri |
| Amounts | BT-110, BT-112 | Western digits |

The 2023 standard lists `CRN` and `700` separately; it predates the 2025 Commercial Register Law. BR-KSA-14's inline list omits `PAS` while its bullets include it.

### Other taxes

- Saudi/GCC-owned businesses pay zakat at 2.5% of the zakat base per Hijri year. Pro-rate other year lengths by days (2.5% ÷ Hijri-year days × actual days; about 2.5777% for a 365-day Gregorian year). Use the current Zakat Implementing Regulation's period rule (**verify** article and wording).
  - Individuals may use Zakaty to pay zakat on stocks and funds. The payment channel is optional (ZATCA, Mar 2024, **verify**). Companies' foreign investments follow Zakat Bylaws Arts. 44–47 (2024, **secondary-only**). Trading vs investment methods for shares: `references/sectors/capital-markets.md`.
- Corporate income tax (20%, **verify**) on the non-Saudi ownership share.
- Withholding tax on payments to non-residents: 5% on dividends, reducible by treaty with a DTT form and residence certificate (PwC, reviewed Jul 2026; **secondary-only**).
- Capital gains (non-residents): 20% on gains from Saudi shares, notified and paid within 60 days (**secondary-only**). For exchange-traded shares, CMA's FAQ says non-resident foreign investors' gains "are not subject to tax" (**verify**). ZATCA administers tax; its sources are narrower. Its capital-gains guide reportedly limits the exemption to securities traded on the Saudi Exchange that were not held from before 30 Jul 2004, and an archived ZATCA FAQ reportedly taxes a non-resident legal entity's gains (Implementing Regulations Art. 1(2)(b)) (**unverified**). Keep the conflict open and confirm with ZATCA. Never extend the exemption to private-company stakes. Investor-facing detail: `references/sectors/capital-markets.md`.
- Excise tax applies to tobacco, sweetened drinks and energy drinks. From the beginning of 2026, ZATCA's sweetened-drink tiers are SAR 0/L for artificial-sweetener-only drinks or sugar below 5 g/100 ml, SAR 0.79/L for 5–7.99 g/100 ml and SAR 1.09/L for 8 g/100 ml or more (**verify**). Use Arts. 2–3 of the current Excise Tax Implementing Regulations. The FAQ retains a historical ad-valorem entry. Confirm classification with ZATCA before calculating.
- RETT (Real Estate Transaction Tax), 5% (**verify**), on covered property disposals. Check statutory exceptions before calculating tax.

## Check before delivering

- [ ] Confirm seller residency, VAT registration and notified Phase 2 wave deadline with ZATCA, and assign VAT treatment per supply (15% only for standard-rated supplies).
- [ ] Validate XML, QR (TLV + Base64) and signing against ZATCA's SDK with Gregorian dates (`YYYY-MM-DD`), Western digits, Arabic labels and required invoice titles (فاتورة ضريبية / فاتورة ضريبية مبسطة).
- [ ] Enforce 2-decimal document precision (integer halalas fit), keeping unit-price/quantity precision and rounding half-up across document totals, BT-117 per category and BT-110.
- [ ] Keep zakat (pro-rated by days for non-Hijri years), VAT and RETT distinct, and flag the open ZATCA/CMA capital-gains conflict for non-resident investors.

## Sources

[Sources for this guide](../citations/compliance/tax-einvoicing.md)
