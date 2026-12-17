# Sources: GCC localization deltas

Open these sources only to verify or cite a claim in `references/localization/gcc-localization-deltas.md`. Checked 27 Nov 2026. Claim register: (repository only, `research/notes/gcc-localization-deltas/claims.md`).

## Runtime probe (verified fact for that runtime only)

- Node v22.23.1 (ICU 78.2, CLDR 48.0, Unicode 17.0), 27 Nov 2026: `Intl.NumberFormat`
  `resolvedOptions()` (`minimumFractionDigits`, `maximumFractionDigits`, `numberingSystem`) and
  `Intl.DateTimeFormat` (`calendar`) for `ar-SA`/`SAR`, `ar-AE`/`AED`, `ar-KW`/`KWD`,
  `ar-QA`/`QAR`, `ar-BH`/`BHD`, `ar-OM`/`OMR`.

## secondary-only (web search summaries, 27 Nov 2026)

Redirect URLs from search summaries could not be resolved to stable primary pages; verify against
each country's central bank, tax authority or e-government portal before shipping:

- GCC standard VAT rates (KSA 15%, BH 10%, AE 5%, OM 5%).
- GCC weekend schedules (UAE Sat–Sun / Sharjah Fri–Sun; KSA, KW, QA, BH, OM Fri–Sat).
- ISO 13616 IBAN lengths and structures (`BH` 22, `AE` 23, `OM` 23, `SA` 24, `QA` 29, `KW` 30).
- Local GCC payment rails (`mada`/`sarie`, `Jaywan`/`Aani`, `KNET`,
  `BENEFIT`/`BenefitPay`, `NAPS`/`QPay`, `OmanNet`, `AFAQ`).
- GCC Arabic UI lexical shifts (mobile, national/civil ID, postal/P.O. Box, sub-region labels).

## Targeted checks, 14 Dec 2026

- [Central Bank of Kuwait](https://www.cbk.gov.kw/en/payment-systems/development-of-payment-systems) records KNET's launch of Wamd. [Qatar Central Bank payment statistics](https://www.qcb.gov.qa/Documents/PaymentSystem/Payment%20system%20-%20February-V2-Eng.pdf#page=2) identify Fawran. These establish the systems' markets, without implying merchant access.
- [Qatar GTA](https://www.gta.gov.qa/en/investors-guide) reports VAT has not been applied. For Kuwait see [PwC, July 2026](https://taxsummaries.pwc.com/kuwait/corporate/other-taxes) (**secondary-only**, verify implementation before deployment). Separating tax regime and rate is **inferred** product guidance.
