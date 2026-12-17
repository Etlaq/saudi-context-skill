# Fields: business and money

CR, Unified National Number, VAT and IBAN formats, bank labels and monetary precision. Invoice
fields: `references/compliance/tax-einvoicing.md`.

## Defaults

- **New forms ask for the Unified National Number** (`الرقم الوطني الموحد`): 10 digits starting
  with `7` (**inferred**). Accept legacy CR numbers where pre-2025 documents must be supported.
- **VAT number:** 15 digits, first and last `3`, displayed ungrouped.
- **IBAN:** store 24 chars, uppercase, no spaces; display in groups of four, LTR; derive bank name;
  mask outside owner payout screens and keep out of URLs/logs
  (`references/localization/forms-and-fields.md`).
- **Totals, VAT, payments and salaries** use two decimal places. Store integer halalas
  (1 SAR = 100 halalas, `bigint` above `2^53`) or a decimal with scale 2. Unit prices and quantities
  may need more places (ZATCA XML v1.2, 7.3, `10000.1234`). Keep their own scale and never use floats.
  Round half-up at ZATCA boundaries only. ISO 4217 `SAR`, minor unit 2.
- **Validate CR, UNN and VAT by shape only:** no check digit is published for them.

## Decision guide

- **Labels:** "الرقم الوطني الموحد" / "Unified National Number" for `7…`; "رقم السجل التجاري" /
  "CR number" otherwise; "السجل التجاري أو الرقم الوطني الموحد" when both are accepted.
- **Unknown bank code in a valid IBAN:** accept with no bank name; reject only if the payment
  provider documents an eligibility restriction.
- **Salaries:** split basic, housing and other allowances in halalas. Read Saudization thresholds
  from config; HRSD confirms SAR 4,000/month for one Saudi worker to count under Nitaqat
  (**verify**, 18 Nov 2020 decision): counting threshold, not general minimum wage
  (`references/business/hr-and-workforce.md`).

## Core knowledge

| Identifier | Shape | Check | Status |
|---|---|---|---|
| UNN | `^7[0-9]{9}$` | none | Length 10 **inferred**; one MoC guide shows 9 digits: keep a relax option. |
| Legacy CR | `^[0-9]{10}$` | none | Prefix folklore (1010 Riyadh, 4030 Jeddah) unsourced: opaque digits only. Legacy validity **not publicly documented**. |
| VAT | `^3[0-9]{13}3$` | shape only | ZATCA BR-KSA-40 (seller), BR-KSA-44 (buyer). 11th digit `1` = VAT group. |
| TIN | `^[0-9]{10}$` | none | Separate from VAT number. |
| Saudi IBAN | `SA` + 2 check + 2 bank + 18 account = 24 (`^SA[0-9]{4}[A-Z0-9]{18}$`) | Recalculate ISO 13616 check digits (`02–98`) | SAMA examples `SA0380000000608010167519` and `SA3915000999103143430001` pass. `mod97=1` alone admits `00`/`01`/`99` aliases. |

- **Commercial Register Law (3 Apr 2025):** one register per establishment, no branch registers,
  annual confirmation instead of renewal. SAMA Circular 106900951 adopts `7…` UNN as sole ID.
- **Bank codes:** SAMA publishes no code-to-bank list. Table below is secondary, corroborated by
  SAMA examples (`80` Al Rajhi, `15` AlBilad) and merger history (`40` Samba → SNB; `50` Alawwal →
  SAB). Digital-bank codes (STC Bank, D360, Vision Bank) are **not publicly documented**. SAMA's
  licensed-banks register confirms Arabic display names (`البنك الأهلي السعودي`,
  `البنك السعودي الأول`, `بنك الإمارات دبي الوطني`, **verify**), not the code mapping. One bank
  FAQ's example IBAN fails mod-97: verify every test example.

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

- **Amounts & IBAN UX:** accept `1234.5`, `1,234.50` and `١٬٢٣٤٫٥` (`U+066C` thousands, `U+066B`
  decimal); valid grouping only (reject `1,5`); Arabic comma `،` is punctuation, not a separator.
  Display `1,234.50` in both languages with riyal sign (`references/localization/arabic-ui.md`);
  label refunds/discounts in words (`خصم`, `مسترد`). Keep IBAN `SA` editable; example error:
  «رقم الآيبان غير صحيح. قارنه بتطبيق بنكك.»

### Identifier validation rules and vectors

Apply the shared contract in `references/localization/forms-validation-and-ux.md` first (raw
`U+202A–U+202E`, presentation bidi, 26-codepoint whitespace, permitted dashes, digit map,
code-point length, `[0-9]` full match). First failing check wins.

- **VAT (`vat_number`):** `{ ok, error_key, value, vat_group }` (`vat_group` true if index 10 is
  `1`, null on fail). (1) raw `U+202A–U+202E` -> `vat.format`; (2) empty -> `vat.required`; (3)
  fails `^3[0-9]{13}3$` -> `vat.format`. Vectors: `"300000000000003"` -> `ok, vat_group: false`;
  `"300000000010003"` -> `ok, vat_group: true`; `"300000000000004"`, `"30000000000003"`,
  `"\u202a300000000000003"` -> `vat.format`.
- **UNN (`unified_number`):** `relax_length` admits `^7[0-9]{8,9}$`; `accept_legacy_cr` admits
  `^[0-9]{10}$`. (1) raw `U+202A–U+202E` -> `unn.format`; (2) empty -> `unn.required`; (3) UNN
  match -> `ok, kind: "unn"`; (4) `accept_legacy_cr` + 10 digits -> `ok, kind: "cr"`; (5) else ->
  `unn.format`. Vectors: `"7001234567"` -> `ok ("unn")`; `"700123456"` -> `unn.format` (with
  `relax_length`: `ok`); `"1010123456"` -> `unn.format` (with `accept_legacy_cr`: `ok ("cr")`);
  `"\u202c7001234567"` -> `unn.format`.
- **IBAN (`iban`):** strip presentation bidi, shared whitespace, dashes, map digits -> `normalized`
  (keep case); uppercase -> `s`. `{ ok, error_key, value, bank_code, bank_ar, bank_en }`: (1) raw
  `U+202A–U+202E` -> `iban.format`; (2) empty -> `iban.required`; (3) not `"SA"` prefix ->
  `iban.country`; (4) code-point length != 24 -> `iban.length`; (5) fails
  `^SA[0-9]{4}[A-Z0-9]{18}$` -> `iban.format`; (6) `normalized` has non-ASCII (e.g. `ſ` `U+017F`)
  -> `iban.format`; (7) checksum != `pad2(98 - mod97(s[4:] + "SA00"))` (move first 4 chars to end;
  `A=10..Z=35`; use chunked mod-97 or `BigInt`, 38+ digits exceed `2^53`) -> `iban.checksum`.
  Lookup `s[4:6]` (unknown -> `null`).

| IBAN input | Result |
|---|---|
| `"SA0380000000608010167519"` / `"SA3915000999103143430001"` | `ok: true` (`"80"` Al Rajhi / `"15"` AlBilad) |
| `"SA03 8000 0000 6080 1016 7519"`, `"sa٠٣80000000608010167519"` | `ok: true` |
| `"SA9780000000000000000044"`, `"SA9880000000000000000026"`, `"SA0280000000000000000008"` | `ok: true`; aliases `00`, `01`, `99` -> `iban.checksum` |
| `"SA0380000000608010167518"` / `"SA038000000060801016751"` / `"GB0380000000608010167519"` | `iban.checksum` / `iban.length` / `iban.country` |
| `"SA03X0000000608010167519"`, `"ſA0380000000608010167519"`, `"SA038000000060801016751\U0001d7cf"`, `"\u202eSA0380000000608010167519"` | `iban.format` |

### Amount parsing (`parse_amount`)

Returns `{ ok, error_key, halalas }`: (1) raw `U+202A–U+202E` -> `amount.format`; (2) map digits,
strip presentation bidi, trim outer shared whitespace, `U+066C`→`,`, `U+066B`→`.`; (3) empty ->
`amount.required`; (4) match `^([0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.([0-9]+))?$`, else if
`^[0-9,]+(?:\.[0-9]*)?$` with `,` -> `amount.grouping`, else `amount.format` (rejects `-5`, `.5`,
`1.`, space grouping, Arabic `،`); (5) >2 fractional digits -> `amount.decimals`; (6) >15 integer
digits -> `amount.too_long` (keeps `< 10^17`, signed 64-bit; JS needs `BigInt` + JSON string); (7)
`whole * 100 + padEnd(frac, 2, "0")`. Vectors: `"1234.5"`, `"1,234.50"`, `"١٬٢٣٤٫٥"` -> `123450`;
`"\ufeff12\u0085"` -> `1200`; `"90,071,992,547,409.93"` -> `9007199254740993`; `"9"*15` ->
`99999999999999900`; `"1"+"0"*15`, `"0"*16` -> `amount.too_long`; `"1,5"`, `"12,34,567"` ->
`amount.grouping`; `"1.234"` -> `amount.decimals`; `"1،5"`, `"-5"`, `"\u202e12"` -> `amount.format`.

## Sources

[Sources for this guide](../../citations/localization/fields/business-and-money.md)
