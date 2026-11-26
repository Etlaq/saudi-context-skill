# Sources: Arabic UI

Direct-link access notes are from 27 Nov 2026. An indexed copy or alternate official source may still be readable.

Citations for `references/localization/arabic-ui.md`. Open only to verify or cite a claim.

Before a release, re-read SAMA's guidelines PDF and check the bundled SVG against SAMA's current file. Re-check U+20C1 support in the fonts users get, and re-probe the `Intl` table after runtime or CLDR upgrades. Accessed 2026-10-19 unless noted.

- SAMA, riyal symbol: https://www.sama.gov.sa/en-US/Currency/SRS/Pages/default.aspx ; guidelines PDF: https://www.sama.gov.sa/ar-sa/Currency/SRS/Documents/Guidelines.pdf (reader timed out) ; SVG: https://www.sama.gov.sa/ar-sa/Currency/Documents/Saudi_Riyal_Symbol-2.svg (reader returned no page)
- Unicode 17.0 UnicodeData (U+20C1, U+FDFC): https://www.unicode.org/Public/17.0.0/ucd/UnicodeData.txt ; riyal announcement: https://blog.unicode.org/2025/03/support-for-new-saudi-riyal-currency.html (reader returned no page) ; UAX #9: https://www.unicode.org/reports/tr9/
- CLDR: https://cldr.unicode.org/ ; W3C, direction in HTML: https://www.w3.org/International/techniques/authoring-html#direction ; Arabic layout requirements (ALReq): https://www.w3.org/TR/alreq/
- `Intl` probe: Bun 1.4.2 and Chromium, 2026-10-19.
- **Unverified**: how often Saudi apps use Western digits (an observation, not a survey); per-platform system-font support for U+20C1. Cross-source notes: [sources-and-research](https://github.com/Etlaq/saudi-context-skill/blob/main/research/sources-and-research.md) (reader returned no page).
