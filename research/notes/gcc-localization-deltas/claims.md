# Claim register: gcc-localization-deltas

Guide: `skills/saudi-context/references/localization/gcc-localization-deltas.md`. Checked 27 Nov
2026.

| # | Claim | Source | Doc date | Status | Label |
|---|---|---|---|---|---|
| 1 | `KWD`, `BHD`, `OMR` resolve 3 fraction digits; `SAR`, `AED`, `QAR` resolve 2 | Node v22.23.1 / ICU 78.2 / CLDR 48.0 probe | 27 Nov 2026 | Probed | **verified** (runtime) |
| 2 | `ar-AE` resolves `nu=latn`; `ar-SA`, `ar-KW`, `ar-QA`, `ar-BH`, `ar-OM` resolve `nu=arab`; all resolve `gregory` | Node v22.23.1 probe | 27 Nov 2026 | Probed | **verified** (runtime) |
| 3 | VAT KSA 15%, BH 10%, AE 5%, OM 5%. KW and QA have no implemented VAT in cited material | [Companion](../../../skills/saudi-context/references/citations/localization/gcc-localization-deltas.md) | 14 Dec 2026 check | QA GTA, KW PwC | QA official, others **secondary-only** here |
| 4 | Weekends: UAE Sat–Sun (Sharjah Fri–Sun); KSA, KW, QA, BH, OM Fri–Sat | search summary (citing `u.ae`, The National) | – | Not read on primary pages | **secondary-only** |
| 5 | ISO 13616 IBAN lengths: BH 22, AE 23, OM 23, SA 24, QA 29, KW 30 | search summary (IBAN registries) | – | SA 24 verified in repo; others not fetched | **secondary-only** |
| 6 | KW Wamd, QA Fawran | [Central banks](../../../skills/saudi-context/references/citations/localization/gcc-localization-deltas.md) | 14 Dec 2026 check | Country mapping confirmed | Official for these two, other rail summaries **secondary-only** |
| 7 | GCC Arabic UI lexical shifts (mobile, ID, postal/P.O. Box, sub-region) | search summary (localization blogs) | – | Native GCC review needed | **secondary-only** / `[verify]` |
