# Fields: business and money

Formats for CR, Unified National Number, VAT and IBAN fields, plus bank labels and monetary precision. Invoice fields are in `../../compliance/tax-einvoicing.md`.

## Defaults

- **New forms ask for the Unified National Number** (الرقم الوطني الموحد): 10 digits starting with `7`. Forms that must accept pre-2025 documents also accept a legacy CR number.
- **VAT number:** 15 digits, first and last `3`, displayed ungrouped.
- **IBAN:** store 24 characters, upper case, no spaces; display in groups of four, LTR; derive and show the bank name; mask it outside the owner's own payout screen.
- **Money: precision per type.** Amounts (line and document totals, VAT, payments, salaries) are 2-decimal: store integer halalas (1 SAR = 100 halalas; `bigint` above 2^53) or a 2-scale decimal. Unit prices and quantities may need more decimals (ZATCA XML v1.2, 7.3: unit price `10000.1234`): store them as decimals with their own scale, never floats. Round half-up on final results only, at ZATCA's boundaries (`../../compliance/tax-einvoicing.md`). ISO 4217 `SAR`, minor unit 2.
- **Validate CR, UNN and VAT numbers by shape only:** no check digit is published for them.

## Decision guide

- Label by what it is: "الرقم الوطني الموحد" / "Unified National Number" for `7…` numbers; "رقم السجل التجاري" / "CR number" otherwise; "السجل التجاري أو الرقم الوطني الموحد" when both are accepted.
- Unknown bank code in a valid IBAN: accept it and show no bank name. A maintained display-name list alone does not justify rejection; apply an eligibility restriction only where the payment provider documents it.
- Salary fields: split basic, housing and other allowances, each in halalas. Read Saudization thresholds from configuration. HRSD confirms SAR 4,000 a month for a Saudi worker to count as one under Nitaqat (**verify**; decision announced 18 November 2020). This is a counting threshold, not a general minimum wage; profession-specific rules may differ (`../../business/operations.md`).

## Core knowledge

| Identifier | Shape | Check | Status |
|---|---|---|---|
| Unified National Number | `^7\d{9}$` | none published | Length 10 is **inferred** from secondary sources and samples; one Ministry of Commerce guide also shows a 9-digit sample. Keep a way to relax it. |
| Legacy CR number | `^\d{10}$` | none published | Old prefixes (1010 Riyadh, 4030 Jeddah) are folklore with no official source: treat them as opaque digits, not a location code. Whether old numbers stay valid as identifiers is **not publicly documented**. |
| VAT registration number | `^3\d{13}3$` | none beyond the shape | ZATCA rules BR-KSA-40 (seller) and BR-KSA-44 (buyer). An 11th digit `1` marks a VAT group (informational only). |
| TIN | `^\d{10}$` | none published | A different field from the VAT number. |
| Saudi IBAN | `SA` + 2 check digits + 2-digit bank code + 18 account characters = 24 (registry `18!c`; digits in practice; validate `^SA\d{4}[A-Z0-9]{18}$`) | Recalculate ISO 13616 check digits (02–98); mod-97 = 1 alone admits noncanonical 00/01/99 aliases | SAMA examples `SA0380000000608010167519` and `SA3915000999103143430001` pass. The layout is from the ISO/SWIFT registry (SWIFT itself unreachable; secondary). |

- The Commercial Register Law came into force on 3 April 2025: one register per establishment, no branch registers, CRs confirmed annually instead of renewed. SAMA Circular 106900951 adopts the UNN "beginning with (7)" as the sole identifier in place of the CR number.
- Bank codes: SAMA publishes no code-to-bank list (the same map as CSV: `../../../data/bank-codes.csv`). The table below is secondary, corroborated by SAMA's examples for codes 80 (Al Rajhi) and 15 (AlBilad). Legacy codes of merged banks (Samba 40 → SNB; Alawwal 50 → SAB) map to the current bank by public merger history. Codes for digital banks (STC Bank, D360, Vision Bank) are **not publicly documented**. SAMA's current Arabic licensed-banks register lists البنك الأهلي السعودي, البنك السعودي الأول and بنك الإمارات دبي الوطني (checked 25 October 2026; **verify**). This confirms the display names, not the IBAN-code mapping.

| Code | Bank (Arabic) | Bank (English) |
|---|---|---|
| `05` | مصرف الإنماء | Alinma Bank |
| `10` | البنك الأهلي السعودي | Saudi National Bank |
| `15` | بنك البلاد | Bank AlBilad |
| `20` | بنك الرياض | Riyad Bank |
| `30` | البنك العربي الوطني | Arab National Bank |
| `40` | البنك الأهلي السعودي (سابقًا سامبا) | Saudi National Bank (formerly Samba) |
| `45` | البنك السعودي الأول | Saudi Awwal Bank |
| `50` | البنك السعودي الأول (سابقًا البنك الأول) | Saudi Awwal Bank (formerly Alawwal Bank) |
| `55` | البنك السعودي الفرنسي | Banque Saudi Fransi |
| `60` | بنك الجزيرة | Bank AlJazira |
| `65` | البنك السعودي للاستثمار | Saudi Investment Bank |
| `80` | مصرف الراجحي | Al Rajhi Bank |
| `90` | بنك الخليج الدولي - السعودية | Gulf International Bank Saudi Arabia |
| `95` | بنك الإمارات دبي الوطني | Emirates NBD |

- An "official example" IBAN on one bank's FAQ fails mod-97: check every example before using it in tests.
- Amount input: accept `1234.5`, `1,234.50` and `١٬٢٣٤٫٥` (U+066C thousands, U+066B decimal); grouping only in valid positions (reject `1,5`); at most two decimals for amounts, the configured scale for unit prices and quantities. The Arabic comma `،` is punctuation, not a number separator.
- Display: format amounts as `1,234.50` (comma thousands, exactly two decimals unless the contract says otherwise) in both languages, with the riyal sign per `../arabic-ui.md`. Label refunds and discounts with words (`خصم`, `مسترد`) as well as any minus sign.
- IBAN entry: keep the `SA` prefix editable; error copy can point to the bank app: «رقم الآيبان غير صحيح. قارنه بتطبيق بنكك.» (example wording).

## Check before delivering

- [ ] CR, UNN and VAT numbers are checked by shape only; CR prefixes stay undecoded.
- [ ] The 10-digit UNN length is labelled inferred.
- [ ] The bank name is derived from the IBAN.
- [ ] Amounts are 2-decimal (integer halalas or 2-scale decimal); unit prices and quantities keep their own scale; no floats; `1,5` is rejected.
- [ ] VAT numbers are shown ungrouped; IBANs stay out of URLs and logs.

## Sources

Re-check the Ministry of Commerce (MoC) and SAMA for UNN details and any published bank-code list; confirm payment and KYC rules with SAMA and the payment provider.

- SAMA circular on the Commercial Register Law: https://rulebook.sama.gov.sa/en/node/10428 ; MoC: https://mc.gov.sa/en/mediacenter/News/Pages/06-07-25-03.aspx
- ZATCA XML Implementation Standard v1.2 (BR-KSA-40, BR-KSA-44; data types 7.3; rounding 10): https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_XML_Implementation_Standard_%20vF.pdf
- HRSD Nitaqat wage-counting decision, announced 18 November 2020: https://www.hrsd.gov.sa/media-center/news/777585 ; decision: https://www.hrsd.gov.sa/sites/default/files/2020-11/61706.pdf
- SAMA Arabic licensed-banks register (official indexed text checked 25 October 2026; direct fetch timed out): https://www.sama.gov.sa/ar-sa/Supervision/LicenseEntities/Pages/LicensedBanks.aspx
- SAMA IBAN checker; SWIFT IBAN registry mirror: https://raw.githubusercontent.com/globalcitizen/php-iban/master/registry.txt
- Inferred: the 10-digit UNN length. Secondary-only: the IBAN layout, the bank-code mapping. Full record: `research/sources-and-research.md`.
