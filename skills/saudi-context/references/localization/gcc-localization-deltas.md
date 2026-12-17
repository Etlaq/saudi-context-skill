# GCC localization deltas

Cross-border differences when expanding a Saudi product to the UAE, Kuwait, Qatar, Bahrain and
Oman: currencies, weekends, VAT, IBANs, payment rails, `Intl` digits and UI terms. Base review 27 Nov 2026. VAT and instant payment corrections 14 Dec 2026. Sources in
[the companion](../citations/localization/gcc-localization-deltas.md).

`Intl` defaults come from a Node 22 / ICU 78.2 / CLDR 48.0 runtime probe on 27 Nov 2026. VAT,
IBAN, weekend, payment-rail and lexical-shift rows come from search summaries and are
**secondary-only** unless noted; verify against each country's central bank or tax authority
before shipping.

## Defaults

1. **Never assume 2-decimal money across the GCC.** `KWD`, `BHD` and `OMR` use 3 decimal places
   (1,000 fils/baisa per unit); `SAR`, `AED` and `QAR` use 2. Storing integer halalas/fils at a
   hard-coded `10^2` scale breaks Kuwait, Bahrain and Oman.
2. **Pin `-u-nu-` per market.** `ar-AE` defaults to Western digits (`latn`) in ICU 78.2 while
   `ar-SA`, `ar-KW`, `ar-QA`, `ar-BH` and `ar-OM` default to Arabic-Indic (`arab`).
3. **Read weekend and workweek per country (and emirate).** UAE shifted to Sat–Sun (Sharjah
   Fri–Sun); the other five GCC states use Fri–Sat (**secondary-only**).
4. **Do not hard-code Saudi IBAN length (`24`) or 15% VAT.** Configure length, VAT applicability and rate separately. Check each market before launch.
5. **Adapt domestic payment rails and ID/phone labels per market.** `mada` alone misses most local
   debit traffic outside Saudi Arabia (**secondary-only**).

## Decision guide

| Expanding to | Check first |
|---|---|
| Kuwait (`ar-KW`), Bahrain (`ar-BH`), Oman (`ar-OM`) | 3-decimal currency scale (`1000`), `الرقم المدني` / `الرقم الشخصي`, `رقم النقال`, local debit rail (`KNET`, `BENEFIT`/`BenefitPay`, `OmanNet`) |
| UAE (`ar-AE`) | Sat–Sun weekend (Sharjah Fri–Sun), 5% VAT, 23-char IBAN, `Aani`/`Jaywan`, `رقم المتحرك`, P.O. Box fallback |
| Qatar (`ar-QA`) | VAT not applied (GTA), 29-char IBAN, `NAPS`/`QPay`, `الرقم الشخصي` / QID, P.O. Box fallback |
| Multi-GCC checkout / forms | Store currency minor unit (`2` or `3`) and tax rate per country; vary ID, phone and address labels by country |

Check which GCC countries launch first, whether settlement uses local currency or SAR/AED
and which local payment networks the provider supports. Ask about any gaps that affect the build.

## Core knowledge

### Country comparison

| Country | Locale & `Intl` digits (Node 22) | Currency & minor unit (Node 22) | Weekend (**secondary-only**) | VAT (**secondary-only**) | IBAN len (**secondary-only**) |
|---|---|---|---|---|---|
| Saudi Arabia | `ar-SA` (`arab`) | `SAR` (2) | Fri–Sat | 15% | 24 (`SA`) |
| UAE | `ar-AE` (`latn`) | `AED` (2) | Sat–Sun (Sharjah Fri–Sun) | 5% | 23 (`AE`) |
| Kuwait | `ar-KW` (`arab`) | `KWD` (3) | Fri–Sat | Not implemented (**secondary-only**, verify) | 30 (`KW`) |
| Qatar | `ar-QA` (`arab`) | `QAR` (2) | Fri–Sat | Not applied (GTA) | 29 (`QA`) |
| Bahrain | `ar-BH` (`arab`) | `BHD` (3) | Fri–Sat | 10% | 22 (`BH`) |
| Oman | `ar-OM` (`arab`) | `OMR` (3) | Fri–Sat | 5% | 23 (`OM`) |

### Currency, VAT and `Intl` quirks

- **3-decimal currencies:** `Intl.NumberFormat` resolved `minimumFractionDigits: 3` and
  `maximumFractionDigits: 3` for `KWD`, `BHD` and `OMR` (`SAR`, `AED`, `QAR` resolved `2`).
  Store `minor_units` alongside every amount or use decimal strings; `parse_amount` in
  `references/localization/fields/business-and-money.md` caps at 2 decimals for SAR only.
- **Digits & calendar:** all six locales resolved `calendar: gregory` in Node 22. Only `ar-AE`
  resolved `numberingSystem: latn`; the other five resolved `arab`. Pin `-u-nu-latn` or
  `-u-nu-arab` explicitly (`references/localization/rtl-frameworks-and-testing.md`).
- **VAT:** Recheck the country table at launch. Qatar's GTA reports no VAT applied. Kuwait's status is **secondary-only** (PwC, July 2026). A zero-rated supply belongs to an active VAT regime. Keep applicability, rate, invoice rules and effective date separate (**inferred**).

### IBANs and payment rails

- **IBAN lengths (ISO 13616, **secondary-only**):** `BH` 22, `AE` 23, `OM` 23, `SA` 24, `QA` 29,
  `KW` 30 (recalculate mod-97 per `references/localization/fields/business-and-money.md`;
  country-specific bank-code offsets differ).
- **Local payment rails** (**secondary-only** unless a central bank is named, provider availability **verify**):
  - Saudi Arabia: `mada` (debit), `sarie` (instant).
  - UAE: `Jaywan` (domestic card scheme), `Aani` (instant/QR).
  - Kuwait: `KNET` (debit, 3-decimal KWD), `Wamd` (instant, Central Bank of Kuwait).
  - Bahrain: `BENEFIT` (debit), `BenefitPay` / `Fawri+` (wallet/instant).
  - Qatar: `NAPS` / `QPay` (debit/online), `Fawran` (instant, Qatar Central Bank).
  - Oman: `OmanNet` (debit), Oman Mobile Payment Switch.
  - Cross-border wholesale clearing: `AFAQ` (Gulf Payments Company).

### Lexical shifts in UI copy and forms

All term preferences below are **secondary-only** (keep one consistent term per country UI; Arabic
terms marked `[verify]` for native GCC review):

| Concept | Saudi (`ar-SA`) | UAE (`ar-AE`) | Kuwait / Oman | Bahrain / Qatar |
|---|---|---|---|---|
| Mobile | رقم الجوال | رقم المتحرك | رقم النقال | رقم الجوال / النقال |
| Civil ID | رقم الهوية الوطنية / الإقامة | رقم الهوية | الرقم المدني | الرقم الشخصي (CPR / QID) |
| Postal / address | الرمز البريدي + الرقم الإضافي | الرمز البريدي / صندوق البريد | الرمز البريدي / صندوق البريد (المنطقة، قطعة) | الرمز البريدي (BH block / QA optional) |
| Sub-region | المنطقة | الإمارة | المحافظة | المحافظة / البلدية |

ID shapes (15-digit Emirates ID, 12-digit Kuwait Civil ID, 9-digit Bahrain CPR, 11-digit Qatar
QID, Oman undocumented) live in `references/localization/fields/identity.md`.

## Sources

[Sources for this guide](../citations/localization/gcc-localization-deltas.md)
