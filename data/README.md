# data/: machine-readable reference datasets

Small, stable lookup tables for agents. Conventions: UTF-8, LF line endings, `#` header comments carrying source / as-of / refresh notes, quoted fields only where needed. Each file lists its sources inline; full context lives in the owner reference file named below. Facts are as of October 2026 unless a row says otherwise.

## regions.csv

The 13 administrative regions with Arabic name, ISO English rendering, common English name, capital, and ISO 3166-2:SA code.

- Owner reference: `../references/localization/fields/lists.md` (region lists, address forms).
- Source: ISO 3166-2:SA via the ISO 3166/MA entry. Note the gap: ISO assigns SA-01..SA-14 and skips SA-13 (Asir is SA-14).
- As-of: 2026-10-26. Refresh: stable; re-check only on an ISO 3166/MA newsletter or a Saudi administrative-division change.

## bank-codes.csv

The two-digit bank identifier embedded in Saudi IBANs (IBAN characters 5-6), with Arabic and English bank names.

- Owner reference: `../references/localization/fields/business-and-money.md` (IBAN format and validation); parser in `../scripts/saudi_fields.py` (`iban()`).
- Source: secondary only. SAMA publishes no official code-to-bank list; entries match `scripts/saudi_fields.py` and community/payment-vendor lists, with codes 80 and 15 corroborated by SAMA's published IBAN examples. Rows carry per-code caveats (legacy merged-bank codes, unverified Arabic names). Never add a code without a named source; unknown codes are absent by design.
- As-of: 2026-10-26. Refresh: on a bank merger/rebrand or new digital-bank licence announced by SAMA; keep the file in sync with `scripts/saudi_fields.py` (the script treats the map as optional; unknown codes must still validate).

## holidays.csv

Official public holidays 2026-2028: Founding Day (22 February), National Day (23 September), Eid al-Fitr and Eid al-Adha. One row per observance date (Gregorian + Umm al-Qura Hijri), a `status` column (`announced` / `provisional`), basis and source tag.

- Owner reference: `../references/core/calendar-time.md` (Asia/Riyadh, Umm al-Qura rules, provisional religious dates, configurable holiday lengths).
- Sources: Royal Order A/371 (SPA, 27 Jan 2022, https://www.spa.gov.sa/2324647) for Founding Day; HRSD Labor Law Implementing Regulation Art. 24 for National Day and private-sector Eid spans; SPA Supreme Court announcements for the 2026 Eids (Eid al-Fitr https://www.spa.gov.sa/en/N2541040 , Eid al-Adha https://www.spa.gov.sa/en/N2587986); ICU `islamic-umalqura` computation for 2027-2028 Eids and for Hijri conversions of fixed dates.
- As-of: 2026-10-26. Refresh: before each Ramadan-end and Dhu al-Hijjah 9-10, check the Supreme Court call (carried by SPA) and flip `provisional` rows to `announced` or correct the date; regenerate Hijri conversions when ICU's Umm al-Qura table is revised; keep historical rows.

### Holiday leave lengths (not in the CSV, since they differ by sector)

- Private sector (Labor Law Implementing Regulation Art. 24): Eid al-Fitr 4 days starting the day after 29 Ramadan per Umm al-Qura; Eid al-Adha 4 days starting on Arafah day (9 Dhu al-Hijjah); National Day 1 day; Founding Day 1 day (22 February). A holiday overlapping the weekly rest day is compensated before or after; overlap with annual leave extends it; no compensation when National Day or Founding Day falls inside an Eid leave. Source: HRSD implementing regulations and https://www.hrsd.gov.sa/en/knowledge-centre/articles/322 .
- Government entities staffed under the Labor Law (authorities, programs and similar): each Eid holiday is 4-5 working days minimum/maximum per the royal order gazetted at https://uqn.gov.sa/details?p=24401 . Civil-service employees follow annually announced spans, which typically run longer than the private-sector four days; check each year's announcement (**verify** per occasion).
- Banks and financial-market holidays may follow the SAMA-published holiday schedule; there is no official public holiday API or machine-readable dataset as of October 2026 (`../references/core/tools.md`).

## Refresh checklist

1. `regions.csv`: only on an ISO 3166/MA change notice.
2. `bank-codes.csv`: on SAMA banking-structure news; diff against `scripts/saudi_fields.py` and update both together.
3. `holidays.csv`: twice a year at minimum (pre-Shawwal and pre-Dhu al-Hijjah 10) plus whenever a fixed holiday is legislated.
