# Calendar and time

**Product default** values are configurable examples from one Saudi app specification. Prayer times, Ramadan scheduling and Friday rules: `references/core/prayer-and-ramadan.md`. Labels: `references/core/sources.md`.

## Defaults

- Time zone `Asia/Riyadh`: UTC+3 since 1947, no DST. Store UTC instants; render in `Asia/Riyadh` by zone name, not fixed offset. Days start at 00:00 `Asia/Riyadh`.
- Week starts Sunday. Government working days are Sunday–Thursday; Friday–Saturday weekend took effect 29 June 2013 under the 23 June Royal Order (SPA; **verify**). Private schedules vary; the order gives no private-sector two-day statutory rest entitlement.
- Name the Hijri calendar explicitly as Umm al-Qura: `ar-SA-u-ca-islamic-umalqura`. Convert with a library or ICU's `islamic-umalqura`; `islamic-civil`, `islamic-tbla` and plain `islamic` differ.
- Have administrators maintain Ramadan, Eid and Hajj records for each Hijri year. Label dates provisional until the official announcement because moon sighting can shift them a day. Configure Eid holiday lengths.
- Store business dates as Gregorian keys (salaries, budgets, fiscal years, contracts, ZATCA invoices, permit deadlines, calendar exports). Compute periods/deadlines in the governing calendar (Civil Transactions Law Art. 2 uses Hijri, incl. majority age). Elsewhere Hijri is for display, religious use and some official documents.
- Where both calendars are expected, show both with `هـ` and `م`, e.g. `8 جمادى الأولى 1448 هـ · 19 أكتوبر 2026 م`.
- Prayer and Ramadan scheduling, Friday Jumu'ah and fasting/prayer data privacy: `references/core/prayer-and-ramadan.md`.

## Decision guide

- **Display calendar:** ask, or use defaults: both for government and formal Arabic; Gregorian with optional Hijri for consumer apps.
- **Birth date:** offer a هجري / ميلادي switch matching the document. ID first digit (1 → Hijri, 2 → Gregorian) is only a pre-selection guess; allow changes and show the conversion. Citizens' Hijri and residents' Gregorian document dates are widespread practice (no official source found).
- **Legal majority:** 18 Hijri years (Civil Transactions Law, Art. 12(2); **verify**). Driving, employment, insurance and banking may differ; Absher-specific rules not found. Name the calendar in code. For day-30 births in 29-day anniversary months, the legal rule is **unverified**.
- **Public vs private:** Ramadan hours and Eid length differ; ask or make configurable.
- **Deadlines:** say whose clock sets the deadline (operations, venue, provider, buyer or user). Show the time zone when the parties are in different zones. Past Umm al-Qura dates are fixed. Future religious dates stay provisional until announced.

## Core knowledge

### Storing dates

| Value | Stored |
|---|---|
| Instant (created at, appointment start) | ISO 8601 UTC; displayed in `Asia/Riyadh` |
| Calendar date (birth, expiry, invoice) | Gregorian `YYYY-MM-DD` key, plus `{ calendar: "hijri", hijri: {year, month, day} }` if source is Hijri |
| Duration or age | Computed at read time |

Preserve typed Hijri parts across conversion-table revisions. Compute "today" in `Asia/Riyadh`, not the device zone.

### Hijri implementation

- JS: `Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura-nu-latn', …)` or `en-SA-u-ca-islamic-umalqura`. Gregorian Arabic: `ar-SA-u-ca-gregory-nu-latn` (`يناير … ديسمبر`). Java: `HijrahDate` (check bundled range). Python: `hijridate`. ICU: `islamic-umalqura`.
- Gregorian → Hijri: format at 12:00 UTC using ICU `islamic-umalqura` in UTC. Hijri → Gregorian: estimate days since 19 July 622 (12:00 UTC): `(year − 1) × 354.36667 + (month − 1) × 29.530588 + (day − 1)`, then search ±20 days for matching Hijri parts (no match = invalid, e.g. 30th of a 29-day month).
- **Pin one converter and table version.** ICU and `hijridate` disagree on dates in their overlap: e.g. 17 Aug 2029 is 6 Rabi al-Thani 1451 in ICU vs 7 in `hijridate`. Use the narrowest shared range on both frontend and backend. Current ICU builds cover `1300–1600` AH (older builds `1318–1480`). Outside its range, ICU falls back to arithmetic. Even within the range, builds can disagree on boundary days. For example, `1924-08-01` maps to `1342-12-29` on ICU 78.2. With that runtime the shared 1343 AH lower bound starts on 1924-08-02, one day after the Python table begins. Matching ranges do not guarantee matching Hijri days. Python `hijridate` covers `1343–1500` AH (`1343-01-01` to `1500-12-30` AH, `1924-08-01` to `2077-11-16`). When interoperating, compute day-level endpoints for your pinned runtime and enforce `1343–1500` AH on current ICU builds + `hijridate` (or `1343–1480` AH on older ICU builds).
- **Validation contract** (`{ ok, error_key, hijri }`): `date.invalid` (wrong type, out-of-range tuple, non-existent date, malformed string); `date.converter_missing` (`hijridate` missing or JS `resolvedOptions().calendar !== "islamic-umalqura"`); `date.hijri_out_of_range`.
- **Input & string rules:** accept finite integers (`year` 1..9999, `month` 1..12, `day` 1..31; reject booleans, non-integral floats `2026.5`, `NaN`, `Infinity`, `null`, strings; Python accepts integral floats like `2026.0`). Run type/range/calendar checks **before** converter check. For strings, convert Arabic-Indic (`U+0660–0669`) and Persian (`U+06F0–06F9`) digits to ASCII `0–9`, strip bidi marks `U+200E`, `U+200F`, `U+061C`, `U+2066–2069`, trim outer whitespace (`WHITESPACE` in `references/localization/forms-validation-and-ux.md`, leaving `U+202A–202E` alone), then require `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`. In JS, use `Date.UTC(year, month - 1, day, 12)` + `d.setUTCFullYear(year)` (0–99 quirk) and verify `!Number.isNaN(d.getTime()) && d.getUTCMonth() === month - 1 && d.getUTCDate() === day`.

| Test vector | Result |
|---|---|
| `(2026, 10, 19)` / `(2026, 10, 24)` | `{ year: 1448, month: 5, day: 8 }` / `{ year: 1448, month: 5, day: 13 }` |
| `(2026.5, 10, 24)`, `(true, 1, 1)`, `("2026", 10, 24)`, `(2026, 2, 30)`, `(2025, 2, 29)`, `(2026, 4, 31)` | `date.invalid` |
| `(1850, 1, 1)`, `(2200, 1, 1)` under `1300–1600`; `(1900, 1, 1)`, `(2100, 1, 1)` under `1343–1500` | `date.hijri_out_of_range` |

- Umm al-Qura is prepared by KACST; the Supreme Court sets Ramadan, Eid and Hajj by moon sighting (can differ by a day). A Hijri year is ~354–355 days, drifting ~1 year every 33 years; 18 Hijri years arrives ~6–7 months before 18 Gregorian years (CTL Art. 12(2)). Month grids start on Sunday (CLDR `ar-SA`).

### Religious dates as data

- Per Hijri year, store an Umm al-Qura estimate (with source URL and check date) plus separate official start and end announcements (end stays provisional after start confirmation; months have 29 or 30 days). Log reasons for >1-day corrections. Corrections update banners/labels only; bookings, orders and IDs keep Gregorian instants.
- Derive Arafah (9 Dhu al-Hijjah), Eid al-Adha, first 10 days of Dhu al-Hijjah and Tashriq days from one Dhu al-Hijjah anchor; Ashura from its Muharram anchor. Separate observance from announced leave. Keep exact authority Gregorian deadlines for Hajj/Umrah visas and permits separately.
- Missing record copy: «لم تُنشر تواريخ رمضان بعد»; provisional count: «تقديري»; range awaiting confirmation: «التواريخ بانتظار التأكيد». Hijri shifts ~11 days earlier per Gregorian year (example only, Umm al-Qura, **provisional**, **verify**: Ramadan 1448 ≈ 8 Feb–8 Mar 2027, Eid al-Fitr ≈ 9 Mar 2027).

### Working hours

- Government offices: ~7:30–8:00 to 14:30–15:00. Private sector varies (`references/core/everyday-life.md`).
- Ramadan: private-sector Muslim employees capped at 6h/day, 36h/week (Labor Law Art. 98, **verify**). Civil-service Ramadan hours: 5h/day, normally 10:00–15:00 (HRSD civil-service regulations, Arts. 11–12, **verify** the entity’s timetable). Freelancers/contractors set their own hours.

### Public holidays

| Holiday | Basis | Notes |
|---|---|---|
| Founding Day (يوم التأسيس) | 22 Feb | 1 day. Since 2022 |
| National Day (اليوم الوطني) | 23 Sep | 1 day |
| Eid al-Fitr | Hijri; private sector 4 days from day after 29 Ramadan (**verify**) | Announced yearly. Civil service: 25 Ramadan–5 Shawwal (HRSD Art. 127, **verify**) |
| Eid al-Adha | Hijri; private sector 4 days from Arafah (9 Dhu al-Hijjah) (**verify**) | Announced yearly. Civil service: 5–15 Dhu al-Hijjah (HRSD Art. 127, **verify**) |

- Private-sector leave (Labor Law Implementing Reg. Art. 24, **verify**): Eid al-Fitr 4 days after 29 Ramadan (Umm al-Qura), Eid al-Adha 4 days from 9 Dhu al-Hijjah, National Day and Founding Day 1 day each. Overlap with weekly rest/annual leave: `references/business/hr-and-workforce.md`.
- Government entities under the Labor Law (authorities, programs): 4–5 working days per Eid (`https://uqn.gov.sa/details?p=24401`). Check annual civil-service notices. Banks and payment systems use SAMA’s schedules. Trading closures follow Saudi Exchange notices. No official holiday API was identified (`references/core/tools.md`). Flag Day (11 Mar) is not a day off. Keep provider schedules open on holidays unless the operator closes them.

2026–2028 observances (as of 26 Oct 2026; fixed Gregorian dates converted via Umm al-Qura; 2026 Eids announced by Supreme Court via SPA; 2027–2028 Eids **provisional**):

| Holiday | 2026 | 2027 | 2028 |
|---|---|---|---|
| Founding Day (يوم التأسيس) | 22 Feb (1447-09-05) | 22 Feb (1448-09-15) | 22 Feb (1449-09-26) |
| Eid al-Fitr (عيد الفطر) | 20 Mar (1447-10-01), announced | 9 Mar (1448-10-01), **provisional** | 26 Feb (1449-10-01), **provisional** |
| Eid al-Adha (عيد الأضحى) | 27 May (1447-12-10), announced | 16 May (1448-12-10), **provisional** | 5 May (1449-12-10), **provisional** |
| National Day (اليوم الوطني السعودي) | 23 Sep (1448-04-12) | 23 Sep (1449-04-22) | 23 Sep (1450-05-04) |

## Sources

[Sources for this guide](../citations/core/calendar-time.md)
