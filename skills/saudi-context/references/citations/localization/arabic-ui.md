# Sources: Arabic UI

Access notes date from 27 Nov 2026. If a link fails, try an indexed copy or another official source.

Open these sources only to verify or cite a claim in `references/localization/arabic-ui.md`.

Before a release, re-read SAMA's guidelines PDF and check the bundled SVG against SAMA's current file. Re-check U+20C1 support in the fonts users get, and re-probe the `Intl` table after runtime or CLDR upgrades. Accessed 2026-10-19 unless noted.

- SAMA, riyal symbol: https://www.sama.gov.sa/en-US/Currency/SRS/Pages/default.aspx ; guidelines PDF: https://www.sama.gov.sa/ar-sa/Currency/SRS/Documents/Guidelines.pdf (reader timed out) ; SVG: https://www.sama.gov.sa/ar-sa/Currency/Documents/Saudi_Riyal_Symbol-2.svg (reader returned no page)
- Unicode 17.0 UnicodeData (U+20C1, U+FDFC): https://www.unicode.org/Public/17.0.0/ucd/UnicodeData.txt ; riyal announcement: https://blog.unicode.org/2025/03/support-for-new-saudi-riyal-currency.html (reader returned no page) ; UAX #9: https://www.unicode.org/reports/tr9/
- CLDR: https://cldr.unicode.org/ ; W3C, direction in HTML: https://www.w3.org/International/techniques/authoring-html#direction ; Arabic layout requirements (ALReq): https://www.w3.org/TR/alreq/
- `Intl` probe: Bun 1.4.2 and Chromium, 2026-10-19.
- **Unverified**: how often Saudi apps use Western digits (an observation, not a survey); per-platform system-font support for U+20C1. Cross-source notes: [sources-and-research](https://github.com/Etlaq/saudi-context-skill/blob/main/research/sources-and-research.md) (reader returned no page).

- 17 Dec 2026. Prose size and heading ranges are **inferred** starting points. [Observed pages](interface-design.md) show why measure and display treatment vary. W3C ALReq gives no universal Arabic size scale.
- **Verified** isolate direction and scope against [W3C Unicode controls](https://www.w3.org/International/questions/qa-bidi-unicode-controls) on 17 Dec 2026. The percentage example keeps the observed Bun output. Replacing a single sign is an **inferred** presentation choice.
- **Inferred** retry wording **[verify]**. For the distinction between pending and confirmed results see [payment retries](../../localization/payment-ux-and-integration.md#payment-retries-and-refunds).
- 17 Dec 2026. Describing the known outcome when the cause is unclear is **inferred**. See [error wording](../../language/copywriting-formulas.md#errors-payment-status-and-prompts).

17 Dec 2026. **Inferred** implementation choices. Test the sign and number as one isolated unit and listen for a single currency name. The signed percentage example uses Western digits and an ASCII percent sign.
