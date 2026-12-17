# Sources: Product termbase and UI string localisation

Access notes date from 27 Nov 2026. If a link fails, try an indexed copy or another official source.

Open these sources only to verify or cite a claim in `references/language/termbase-and-ui-strings.md`.

After upgrading your runtime or CLDR, re-check the CLDR plural chart and your library's ICU support. formatjs, ICU4J and ICU4C differ in how they handle `#` and `=0`.

The termbase reflects **de facto** Saudi product usage. It has no official status. Invoice and VAT terms follow `references/compliance/tax-einvoicing.md`. Check the terms against the client's live product and ask a native speaker to review them.

- CLDR language plural rules (Arabic): https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html
- ICU User Guide, Formatting Messages: https://unicode-org.github.io/icu/userguide/format_parse/messages/
- FormatJS, ICU message syntax: https://formatjs.github.io/docs/core-concepts/icu-syntax/
- Microsoft Arabic (Saudi Arabia) Style Guide (terminology conventions): https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf (unsupported document type)

- For current downloads use the [Microsoft localization guide directory](https://learn.microsoft.com/ar-sa/globalization/reference/microsoft-style-guides). Its Arabic download was served as binary content and could not be read in the web checker. Keep the Saudi-specific edition above for the examples attributed to it.

The support handoff is an **inferred** workflow. [Payment states](../../localization/payment-ux-and-integration.md) govern what the agent may claim.
