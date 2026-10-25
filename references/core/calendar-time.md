# Calendar and time

Saudi time zones, calendars, holidays and scheduling. **Product default** values come from one Saudi app specification. Treat them as configurable examples, not national scheduling rules. Claim labels are defined in `sources.md`.

## Defaults

- Time zone `Asia/Riyadh`: UTC+3 since 1947, no DST. Store instants in UTC and render them in `Asia/Riyadh` by zone name, not a fixed offset. The calendar day runs from 00:00 Asia/Riyadh.
- The week starts on Sunday. Government working days are Sunday to Thursday; the Friday–Saturday weekend took effect on 29 June 2013 under the 23 June Royal Order (SPA; **verify**). Private-sector schedules vary; do not infer a two-day statutory rest entitlement from the government order.
- For Hijri dates use the Umm al-Qura calendar and name it explicitly: `ar-SA-u-ca-islamic-umalqura`. Convert with a library or ICU's `islamic-umalqura`; `islamic-civil`, `islamic-tbla` and plain `islamic` are different calendars.
- Take Ramadan, Eid and Hajj dates from official announcements. Keep them in an admin-maintained record per Hijri year, labelled provisional until announced (moon sighting can move them by a day). Read Eid holiday lengths from configuration too; fixed holidays are in the table below.
- Store business dates as Gregorian keys: salaries, budgets, fiscal years, contracts, ZATCA invoices, permit deadlines and calendar exports. Compute periods and deadlines in the calendar that governs them: the contract's stated calendar, or the statute's (Civil Transactions Law Art. 2 counts its own periods and deadlines in Hijri; the Hijri majority age is one example). Hijri is otherwise for display, religious use and some official documents.
- Where users expect both calendars, show both, with `هـ` after the Hijri year and `م` after the Gregorian. Example: `8 جمادى الأولى 1448 هـ · 19 أكتوبر 2026 م`.
- Prayer times: compute them per city with the Umm al-Qura method from a pinned library version. Keep Friday midday (Jumu'ah) free of meetings, sessions and notifications.
- Treat whether a person fasts or prays as sensitive religious data (**inferred** from PDPL's sensitive class for religious belief; see `../compliance/data-protection.md`). Keep fasting mode and personal iftar/suhoor times on the device, out of analytics, notification payloads, exports and staff views. The user switches personal Ramadan features on; date, locale and language say nothing about an individual's fasting. Date-driven Ramadan banners and store-hour overrides are fine.

## Decision guide

- Gregorian, Hijri, or both? Ask, or infer from the audience: government and formal Arabic content usually shows both; consumer apps use Gregorian with Hijri optional. State the choice in the spec.
- Date-of-birth input: offer a هجري / ميلادي switch that matches the calendar on the user's document; the ID's first digit (1 → Hijri, 2 → Gregorian) can pre-select it as a guess only. Let the user change it, and show the converted date under the field; the user types the date once. (That citizens' documents carry Hijri dates and residents' Gregorian is widespread practice, not stated in an official source found.)
- Which age rule? Legal majority is 18 Hijri years. Sector rules (driving licence, employment, insurance, banking) may set their own, and Absher-specific age rules were not found; ask which applies and make the calendar explicit in code. The legal anniversary rule for a birth on day 30 when the anniversary month has 29 days was not verified. Resolve that boundary with the applicable authority before enforcing an age gate.
- Holiday schedule: the public and private sectors differ in Ramadan hours and Eid length. Ask which sector applies, or make it configurable.
- Ramadan behaviour: features touching scheduling, working hours, food, notifications or marketing account for Ramadan. Ask whether the business changes its hours; operators set them as a date-ranged override they save explicitly.
- Friday: ask whether the business closes all day or only around Jumu'ah, and make it a setting.
- Prayer-aware scheduling: ask whether bookings, calls or sessions should pause for prayer, and whose city sets the times (venue or user).
- Location-specific features (prayer times, Hajj logistics) need the user's city or coordinates. Makkah and Madinah are affected by the Hajj season (Dhu al-Hijjah).
- Past vs. future dates: past Umm al-Qura dates are fixed; future religious dates stay provisional until announced.
- Whose clock owns a deadline? Name it: Saudi operations, the venue, the provider, the buyer or the user. Show the zone when audiences cross zones.

## Core knowledge

### Storing dates

| Value | Stored |
|---|---|
| An instant (created at, appointment start) | ISO 8601 UTC; displayed in `Asia/Riyadh` |
| A calendar date (birth, expiry, invoice date) | Gregorian `YYYY-MM-DD` as the canonical key, plus `{ calendar: "hijri", hijri: {year, month, day} }` when the source document is Hijri |
| A duration or age | computed at read time |

Keeping the typed Hijri parts lets the app show the date exactly as the document does, even if a conversion table is revised. Compute "today" in `Asia/Riyadh`, not in the device's zone.

### Hijri implementation

- JS: `Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura-nu-latn', …)` or `en-SA-u-ca-islamic-umalqura`. Gregorian Arabic: `ar-SA-u-ca-gregory-nu-latn` (months `يناير … ديسمبر`).
- Gregorian → Hijri: format a date fixed at 12:00 UTC with an ICU/CLDR `islamic-umalqura` calendar in the UTC zone, to avoid off-by-one errors at midnight. Hijri → Gregorian: most formatters can't parse Hijri, so estimate the day count from 19 July 622 (12:00 UTC) as (year − 1) × 354.36667 + (month − 1) × 29.530588 + (day − 1), then test dates outward from the estimate, up to ±20 days, until the formatted Hijri parts match; if none match, the day doesn't exist (the 30th of a 29-day month) and the input is invalid.
- Pin one converter and table version for canonical dates. Shared year bounds alone do not make ICU and `hijridate` interchangeable. A local check on 24 October 2026 found 758 differences in 1,931 sampled dates between Node 26.7.0 / ICU 78.3 and `hijridate` 2.6.0 across their overlapping range. For example, 17 August 2029 maps to 6 Rabi al-Thani 1451 in ICU and 7 Rabi al-Thani 1451 in `hijridate`. Use one service or the same versioned table on both ends, and preserve the source document's original parts.
- Converter bounds differ. Share the chosen converter's bounds between frontend and backend validation. ICU's Umm al-Qura table covers 1300–1600 AH; outside it ICU silently falls back to the arithmetic calendar (older ICU builds covered 1318–1480). Python `hijridate` covers 1343-01-01 to 1500-12-30 AH (1924-08-01 to 2077-11-16). Reject years outside the narrowest converter in the pipeline.
- Java: `HijrahDate` (check its bundled range). Python: `hijridate` (the successor to `hijri-converter`). ICU: `islamic-umalqura`.
- Umm al-Qura is the civil calendar prepared by KACST. The Supreme Court sets Ramadan, Eid and Hajj dates from moon sighting, and they can differ from it by a day.
- A Hijri year has about 354–355 days, so Hijri and Gregorian ages drift apart by about a year every 33 years. A person reaches 18 Hijri years about 6–7 months before 18 Gregorian years (Civil Transactions Law, Art. 12(2)).
- Month grids start on Sunday (CLDR `ar-SA` first day), matching the work week.

### Religious dates as data

- One record per Hijri year: a provisional estimate seeded from the Umm al-Qura calendar (with source URL and date checked), then the official start and end announcements recorded separately. Confirming the start leaves the end provisional; the month has 29 or 30 days. Keep the original estimate, and log a reason for any correction beyond the normal one-day shift.
- A correction refreshes banners and labels only. Bookings, plans, orders, records and reminders keep their Gregorian instants and calendar-export IDs.
- Derive Arafah (9 Dhu al-Hijjah), Eid al-Adha, the first ten days of Dhu al-Hijjah and the Tashriq days from one Dhu al-Hijjah anchor; Ashura from its own Muharram anchor.
- Keep the observance date separate from the announced holiday span: Eid al-Fitr is 1 Shawwal; the leave runs longer.
- Authority deadlines (Hajj and Umrah permits, visas) keep the authority's exact Gregorian dates. Umrah notices list the visa, Kingdom-entry, Makkah-entry, permit and departure milestones separately.
- When no record exists yet, say so: «لم تُنشر تواريخ رمضان بعد». Mark a provisional count «تقديري» and an announcement-dependent range «التواريخ بانتظار التأكيد».
- Look up each year's dates rather than reusing an earlier year's: Hijri dates fall about 11 days earlier every Gregorian year, so Ramadan cycles through winter and summer over about 33 years, which changes fasting length, iftar time and Maghrib in every schedule. Format example only (Umm al-Qura advance table, **verify**): Ramadan 1448 ≈ 8 February – 8 March 2027, Eid al-Fitr ≈ 9 March 2027.

### Working hours

- Government offices run from about 7:30–8:00 to 14:30–15:00. Private-sector hours vary. Shop hours, meal times and summer behaviour: `everyday-life.md`.
- In Ramadan, the Labor Law (Art. 98) limits actual working hours for Muslim employees in the private sector to 6 a day and 36 a week. Civil-service Ramadan hours are 5 a day, normally 10:00–15:00 (civil-service regulations Arts. 11–12, as cited in secondary material; **verify**).
- Freelancers and contractors set their own hours; employee limits don't cap them.

### Public holidays

| Holiday | Basis | Notes |
|---|---|---|
| Founding Day (يوم التأسيس) | 22 February | Since 2022 |
| National Day (اليوم الوطني) | 23 September | |
| Eid al-Fitr | Hijri; private sector 4 days from the day after 29 Ramadan (**verify**) | Announced yearly. Civil service: 25 Ramadan – 5 Shawwal (Art. 127, **verify**) |
| Eid al-Adha | Hijri; private sector 4 days from Arafah (9 Dhu al-Hijjah) (**verify**) | Announced yearly. Civil service: 5–15 Dhu al-Hijjah (Art. 127, **verify**) |

Flag Day (11 March) is a commemoration, not a day off. A public holiday leaves provider schedules open and marks nothing as missed unless the operator closes it.

### Fridays

- Style Friday and Saturday as weekend days and let each business set its own Friday hours.
- Jumu'ah blocks Friday midday. The **product default** is a closure of 11:30–13:30 Asia/Riyadh, pre-filled on new schedules, editable and removable (it is not a published prayer time). Some businesses close all of Friday: offer that as a separate setting («الجمعة إجازة»).
- When Eid falls on a Friday, both the Eid closure and the Jumu'ah block apply.

### Ramadan

- Ramadan may shift demand into the evening. Check the product's traffic and venue schedules before choosing support hours or campaign times.
- Overnight hours: a provider's Ramadan window such as 21:00–02:00 spills into the next date. Group slots by their actual start date, count a session crossing midnight once, and caption after-midnight times with the weekday and Gregorian date («الثلاثاء 16 فبراير، 00:30 بتوقيت الرياض»), not "tonight".
- Day boundary: an iftar meal logged at 01:00 belongs to the date it started on; suhoor belongs to the fast that follows it. Show a "last night" group as a display label only.
- Notifications (**product default**): quiet from the user's local Fajr + 30 minutes until 12:00, and 15 minutes either side of iftar, both editable. If the local Fajr is unknown, ask the user to set the start. Discard reminders that fall in quiet hours, with no catch-up burst afterwards. Device quiet hours govern local reminders; for server pushes, point users to the phone's Focus or notification settings.
- Service levels (**product default**): define whether response clocks pause during nights, weekends or Eid holidays. Publish the agreed Ramadan support hours in Riyadh time.
- Food and marketing: distinguish ordering from eating. Pre-iftar ordering campaigns can be appropriate; review eating or drinking imagery for the audience and placement. Set lunch meetings, service hours and deadlines around the participants' schedules. State purchase and service windows separately in Riyadh time; a moon-date correction leaves accepted orders unchanged.
- Subscriptions and billing run through Ramadan and Eid unchanged; a pause is the user's choice, requested without giving a reason.
- Greetings: "Ramadan Kareem" / "رمضان كريم" or «رمضان مبارك», "Eid Mubarak" / "عيد مبارك". Ramadan product copy (describe the plan, not the person's observance; meal words): `../language/copywriting.md`.

### Eid

- Show a neutral Eid notice; streaks, plans and billing continue. Offer a pause or a holiday schedule as an option.
- Eid prayer is its own event per locality, taken from the announcement, not calculated from Fajr.
- No fasting prompts or fasting templates on Eid days and the Tashriq days.

### Prayer times

- Five daily prayers: Fajr, Dhuhr, Asr, Maghrib, Isha (table below).
- Umm al-Qura method: Fajr at 18.5° below the horizon; Isha 90 minutes after Maghrib, or 120 minutes in Ramadan (angles as published by praytimes.org and adhan-js; **secondary-only**). Older libraries use 18° or 19°, so check the version.
- Adhan JS `CalculationMethod.UmmAlQura()` uses a 90-minute Isha interval; its upstream guide requires a +30-minute adjustment during Ramadan. Check each language port's API and behavior separately before applying the same adjustment.
- Compute prayer times for each city and date. Seasonal change differs by prayer and location, so derive breaks from the calculated times rather than a national timetable or a fixed daily gap.
- Pin the library version. Verify an update by cross-checking several cities across all twelve months against a second source (for example Aladhan method 4); hold the update if any time differs by more than 2 minutes. When times can't be computed, show none and ask the user to check local times («تحقق من أوقات الصلاة المحلية قبل تأكيد جدولك.»), and flag stale data to the operator («تحتاج أوقات الصلاة إلى مراجعة»).
- Location: use the venue's city for in-person bookings and the user's city for personal reminders. Makkah and Madinah keep the Riyadh date with their own prayer times; abroad, ask the user to reconfirm local times.

### Prayer in daily life (all year)

Points marked **general knowledge** have no source in this skill; treat them as orientation.

| Prayer | Arabic | When | What it touches |
|---|---|---|---|
| Fajr | الفجر | Before dawn | Early gym sessions, deliveries, before-work calls |
| Sunrise (boundary) | الشروق | Ends the Fajr window | Not a prayer; show it as a time, not a reminder |
| Dhuhr | الظهر | Just after midday | Falls inside office and school hours; lunch-time meetings |
| Asr | العصر | Mid to late afternoon | Afternoon meetings, school pick-up, the end of government hours |
| Maghrib | المغرب | At sunset | Evening retail and dining peak starts around it; the shortest window |
| Isha | العشاء | About 90 minutes after Maghrib | Evening classes, events and late shopping |

- At work: Dhuhr, and often Asr, fall within working hours. People step away for a short prayer, and offices, malls, airports and petrol stations commonly have a prayer room (مصلى) (**general knowledge**). Book meetings around Dhuhr, or leave a gap for it.
- In shops and services: since July 2021 shops may stay open during prayer while arranging for staff to pray (a Federation of Saudi Chambers circular «اتحاد الغرف السعودية» as reported in the press, not a law or MoC decree; **secondary-only**; no 2026 reconfirmation or repeal found). It is a permission, not a duty to stay open: some shops still close briefly, so store-hours data should allow a prayer pause (**inferred**). Service apps keep running and expect short dips in staff responsiveness.
- In the UI: a prayer-times view shows the five prayers plus sunrise, in Arabic and English names, for the user's chosen city and date, with the next prayer highlighted. Label the calculation method (Umm al-Qura) and the city.
- In copy: refer to prayer neutrally («وقت الصلاة», «استراحة الصلاة») and make prayer-related features opt-in.

### Scheduling around prayer

Treat each prayer as a soft block: meetings, calls and sessions leave room for it.

| Prayer | Window to treat as busy | Notes |
|---|---|---|
| Fajr | adhan + iqama wait | Before most business hours; matters for early sessions and Ramadan quiet hours |
| Dhuhr | adhan + iqama wait | On Friday, replaced by Jumu'ah (see Fridays) |
| Asr | adhan + iqama wait | Prefer sessions that end by Maghrib − 30 minutes (**product default**) |
| Maghrib | adhan + short iqama wait | Shortest gap and the busiest moment; in Ramadan it is iftar |
| Isha | adhan + iqama wait | Window ends at Islamic midnight; in Ramadan Isha starts 120 minutes after Maghrib |

- Iqama wait (**product default**): 20 minutes after the adhan for Fajr, Dhuhr, Asr and Isha; 10 minutes for Maghrib. Mosques set their own, so keep it configurable.
- Breaks inside sessions (**product default**): when a prayer falls inside a booked class, call or session, insert a break (10 minutes by default; 15 or 20 as options) and keep the coached or billed minutes and the price unchanged. A Maghrib inside a session always gets a break. Show the state plainly: «متوقفة لاستراحة الصلاة».
- Booking: when a slot the user picks overlaps a prayer, warn and let them choose; keep the slot where they put it. Offer «تضمين استراحة صلاة في الجلسات» as an opt-in setting.
- Provider calendars: let providers block prayer gaps in their own schedule as their hours, not as computed prayer times. If the app doesn't compute sunset, say so: «هذه أوقاتك أنت، وليست جدول صلاة. المغرب يتغير خلال السنة، فعدّلها حين تختلف.» (a shipped default gap was 17:45–18:45).
- Calls: offer muting call audio at the adhan («كتم المكالمة وقت الأذان»).
- Notifications: marketing and awareness pushes stop at 22:00 and resume at 09:00 (01:00–12:00 in Ramadan), following CST's SMS rule (`../language/communication-defaults.md`); transactional notices can go at any time. Product defaults: delay reminders that fall within 20 minutes after an adhan to the end of that window; merge session, weather and prayer notices due within 10 minutes of each other into one.
- Ramadan sessions: offer timing options rather than prescribing one: before iftar (ending 30–90 minutes before Maghrib), after iftar (1–2 hours after), or late (about 21:30–00:30, after taraweeh). Late-night waitlist offers expire quickly (15 minutes, **product default**) because people are asleep or at prayer.
- Consent: a personal prayer-break preference can reveal religious practice (**inferred** from the PDPL religious-belief category). Collect it with its own opt-in, separate from other consents, store the preference only, not attendance, and say so in the consent text, e.g. «نحفظ هذا الإعداد لتنظيم المواعيد، ولا نسجل حضورك للصلاة. يمكنك إيقافه في أي وقت.»

## Check before delivering

- [ ] Canonical Hijri conversion uses one pinned converter/table on frontend and backend, or one conversion service. Bounds match that converter; matching bounds alone do not guarantee matching dates. ICU covers 1300–1600 AH; `hijridate` covers 1343–1500 AH.
- [ ] Periods and deadlines use the governing contract or statutory calendar; Gregorian is only the storage key.
- [ ] Ramadan and Eid dates and Eid holiday lengths come from configuration and are labelled provisional until announced; corrections leave bookings and orders unchanged.
- [ ] Legal majority is counted in Hijri years.
- [ ] Isha includes the Ramadan +30 minutes.
- [ ] Prayer times are computed per city and date with a pinned Umm al-Qura library; prayer gaps, iqama waits and session breaks are settings, and breaks keep billed minutes and price.
- [ ] Friday midday and Eid are clear of meetings, launches, sessions and notifications; Ramadan quiet hours apply.
- [ ] After-midnight Ramadan times carry the weekday and Gregorian date.
- [ ] Fasting and prayer preferences stay on the device or behind their own consent, and nothing infers them.
- [ ] Payroll, fiscal years, invoices and permit deadlines are stored as Gregorian keys.

## Sources

Holiday dates and lengths, Ramadan hours and work-hour rules are set every year: confirm them against Ministry of Human Resources and Social Development (HRSD) and Saudi Press Agency announcements and the Umm al-Qura calendar before hard-coding them.

- HRSD, Labor Law Art. 98 and Ramadan hours: https://hrsd.gov.sa/en/knowledge-centre/articles/312
- Royal Order on the government working week, 23 June 2013, effective 29 June 2013 (SPA): https://www.spa.gov.sa/7e453de27d ; private-sector scope clarification: https://www.spa.gov.sa/1123097
- HRSD private-sector Eid leave, four days each: https://www.hrsd.gov.sa/sites/default/files/2021-01/4012021.pdf
- Saudi Press Agency (holiday announcements): https://www.spa.gov.sa/
- Umm al-Qura calendar: https://www.ummulqura.org.sa/
- Civil Transactions Law, Arts. 2 and 12(2): https://www.uqn.gov.sa/details?p=23125
- ICU `islamcal.cpp` (Umm al-Qura range): https://github.com/unicode-org/icu ; `hijridate` API (range): https://hijridate.readthedocs.io/en/stable/api.html ; IANA tz database: https://www.iana.org/time-zones
- Product defaults (quiet hours, Friday closure window, iqama waits, session breaks, Ramadan session timing, religious-date records): a Saudi fitness app's nutrition and scheduling specification (2026), not an official source.
- Shop opening at prayer times (July 2021, secondary-only): Sabq https://sabq.org/saudia/bpzc4v ; CNN Arabic https://arabic.cnn.com/middle-east/article/2021/07/16/a-decision-to-allow-shops-to-open-during-prayer-times-in-saudi-arabia
- Secondary-only: Gregorian adoption for civil-service pay (2016) and official dealings (2023); the Umm al-Qura prayer angles (praytimes.org, adhan-js); civil-service Ramadan hours and Eid leave (Arts. 11–12, 127) as cited in that specification. Disagreements are recorded in `research/sources-and-research.md`.
