# Sources: Tax and e-invoicing (ZATCA)

Citations for `references/compliance/tax-einvoicing.md`. Open only to verify or cite a claim.

Check rates, wave thresholds and technical specs each time against ZATCA's e-invoicing regulations, XML and security standards, roll-out page, developer portal, SDK and sandbox.

- ZATCA e-invoicing (Fatoora): https://zatca.gov.sa/en/E-Invoicing/Pages/default.aspx ; roll-out phases: https://zatca.gov.sa/en/E-Invoicing/Introduction/Pages/Roll-out-phases.aspx ; Wave 25, Arabic (controlling wording): https://zatca.gov.sa/ar/MediaCenter/News/Pages/Wave25-E-invoicing.aspx ; English (deadline wording differs): https://zatca.gov.sa/en/MediaCenter/News/Pages/Wave25-E-invoicing.aspx
- E-Invoicing Detailed Guidelines: https://zatca.gov.sa/en/E-Invoicing/Introduction/Guidelines/Documents/E-Invoicing_Detailed__Guideline.pdf
- XML Implementation Standard v1.2: https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_XML_Implementation_Standard_%20vF.pdf ; Security Features Standards v1.2: https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_Security_Features_Implementation_Standards_vF.pdf
- VAT Implementing Regulations (English, unofficial translation): https://zatca.gov.sa/en/RulesRegulations/Taxes/Documents/Implmenting%20Regulations%20of%20the%20VAT%20Law_EN.pdf ; ZATCA VAT: https://zatca.gov.sa/en/RulesRegulations/Taxes/Pages/default.aspx
- Developer portal and SDK: https://sandbox.zatca.gov.sa
- Capital gains: CMA FAQs https://cma.gov.sa/en/RulesRegulations/FAQ/Pages/FAQs.aspx ; ZATCA guide https://zatca.gov.sa/en/MediaCenter/Publications/Documents/Income%20tax%20on%20capital%20gains%20from%20restructuring%20events.pdf ; archived FAQ 54 https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx?page=Tax-FAQs-54
- Zakat: ZATCA FAQ archive (day-count rule): https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx ; ZATCA rules and regulations: https://zatca.gov.sa/en/RulesRegulations/Taxes/Pages/default.aspx
- ZATCA provider directory and its limitations: https://www.zatca.gov.sa/ar/E-Invoicing/SolutionProviders/Pages/SolutionProvidersDirectory.aspx
- ZATCA excise FAQ, including the 2026 sweetened-drink tiers: https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx?cat=4
- Second sources: EY and KPMG (Wave 25). See [ZATCA’s VAT rate history](https://zatca.gov.sa/ar/RulesRegulations/VAT/Pages/About-Vat.aspx) for both commencement dates.
- VAT registration thresholds: https://zatca.gov.sa/en/eServices/Pages/eServices-002.aspx
- **Unverified** or **secondary-only**: waves 1–23 thresholds and dates (**secondary-only** or **unverified**); QR tag 9's official wording is garbled in ZATCA's text.

- ZATCA Waves 24 and 25, checked 13 Nov 2026: https://zatca.gov.sa/en/Pages/news-1426.aspx ; https://zatca.gov.sa/en/MediaCenter/News/Pages/Wave25-E-invoicing.aspx

ZATCA’s [VAT Implementing Regulations, Arabic, Art. 66](https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT%20Implementing%20Regulations_AR_6.pdf) govern record retention. [Excise Tax Implementing Regulations, Arts. 2–3](https://zatca.gov.sa/en/RulesRegulations/Taxes/Documents/Regulations-of-Excise-Tax.pdf) set the four sweetened-drink tiers. Consult the current regulation before pricing a product.

The ZATCA sandbox returned HTTP 403 for unauthenticated retrieval. The VAT regulation PDFs timed out on direct retrieval but their indexed official text was readable. Recheck the authenticated sandbox and current release before deployment.

E-invoicing sanctions depend on the violation and date. Compare [ZATCA’s original Phase 1 notice](https://zatca.gov.sa/en/MediaCenter/News/Pages/E-invoicing-Violations-Fines.aspx) and [current VAT penalties](https://zatca.gov.sa/en/RulesRegulations/VAT/Pages/Penalties.aspx) before quoting a fine.

[ZATCA implementation resolution](https://zatca.gov.sa/en/E-Invoicing/Introduction/LawsAndRegulations/Documents/E-Invoicing%20Implementation%20Resolution_EN.pdf#page=7) covers notification for incidents hindering generation or integration. [Technical guideline, p. 77](https://www.zatca.gov.sa/en/E-Invoicing/Introduction/Guidelines/Documents/E-invoicing-Detailed-Technical-Guideline.pdf#page=77) addresses outage recovery and rejection. Checked 14 Dec 2026. Provider reconciliation is **inferred**.

[ZATCA Zakaty service](https://zatca.gov.sa/en/MediaCenter/News/Pages/ZAKATY2026.aspx) describes payment options. [RETT guide](https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Simplified%20guide%20to%20the%20real%20estate%20transaction%20tax.pdf#page=19) illustrates conditional exceptions (**verify** current law). XML v1.2 BR-KSA-63 requires the Saudi buyer building field, BR-KSA-37 sets the seller length. See the [address guide](../../localization/fields/contact-and-address.md) for SPL format. Keep numeric VAT for electronic reporting and QR, even when prices are inclusive. Checked 14 Dec 2026.
