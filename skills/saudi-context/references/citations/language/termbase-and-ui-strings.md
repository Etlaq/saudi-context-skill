# Sources: Product termbase and UI string localisation

Direct-link access notes are from 27 Nov 2026. An indexed copy or alternate official source may still be readable.

Citations for `references/language/termbase-and-ui-strings.md`. Open only to verify or cite a claim.

Re-check the CLDR plural chart after runtime or CLDR upgrades and your i18n library's ICU support (formatjs, ICU4J, ICU4C differ on `#` formatting and `=0`). Termbase rows are **de facto** Saudi product usage (except invoice and VAT rows, which follow `references/compliance/tax-einvoicing.md`), not an official glossary; confirm against the client's live product and a native reviewer.

- CLDR language plural rules (Arabic): https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html
- ICU User Guide, Formatting Messages: https://unicode-org.github.io/icu/userguide/format_parse/messages/
- FormatJS, ICU message syntax: https://formatjs.github.io/docs/core-concepts/icu-syntax/
- Microsoft Arabic (Saudi Arabia) Style Guide (terminology conventions): https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf (unsupported document type)

- For current downloads use the [Microsoft localization guide directory](https://learn.microsoft.com/ar-sa/globalization/reference/microsoft-style-guides). Its Arabic download was served as binary content and could not be read in the web checker. Keep the Saudi-specific edition above for the examples attributed to it.

The support handoff is an **inferred** workflow. [Payment states](../../localization/payment-ux-and-integration.md) govern what the agent may claim.
