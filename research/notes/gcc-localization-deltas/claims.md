# Claim register: gcc-localization-deltas

Guide: `skills/saudi-context/references/localization/gcc-localization-deltas.md`. Checked 27 Nov
2026.

| # | Claim | Source | Doc date | Status | Label |
|---|---|---|---|---|---|
| 1 | `KWD`, `BHD`, `OMR` resolve 3 fraction digits; `SAR`, `AED`, `QAR` resolve 2 | Node v22.23.1 / ICU 78.2 / CLDR 48.0 probe | 27 Nov 2026 | Probed | **verified** (runtime) |
| 2 | `ar-AE` resolves `nu=latn`; `ar-SA`, `ar-KW`, `ar-QA`, `ar-BH`, `ar-OM` resolve `nu=arab`; all resolve `gregory` | Node v22.23.1 probe | 27 Nov 2026 | Probed | **verified** (runtime) |
| 3 | GCC VAT rates: KSA 15%, BH 10%, AE 5%, OM 5%, KW 0%, QA 0% | search summary (tax/advisory sites) | – | Not read on tax-authority pages | **secondary-only** |
| 4 | Weekends: UAE Sat–Sun (Sharjah Fri–Sun); KSA, KW, QA, BH, OM Fri–Sat | search summary (citing `u.ae`, The National) | – | Not read on primary pages | **secondary-only** |
| 5 | ISO 13616 IBAN lengths: BH 22, AE 23, OM 23, SA 24, QA 29, KW 30 | search summary (IBAN registries) | – | SA 24 verified in repo; others not fetched | **secondary-only** |
| 6 | GCC payment rails: `mada`/`sarie`, `Jaywan`/`Aani`, `KNET`/`Fawran`, `BENEFIT`/`BenefitPay`, `NAPS`/`QPay`/`WAMD`, `OmanNet`, `AFAQ` | search summary (PSP/central-bank summaries) | – | `mada`/`sarie` in repo; others not fetched | **secondary-only** |
| 7 | GCC Arabic UI lexical shifts (mobile, ID, postal/P.O. Box, sub-region) | search summary (localization blogs) | – | Native GCC review needed | **secondary-only** / `[verify]` |
