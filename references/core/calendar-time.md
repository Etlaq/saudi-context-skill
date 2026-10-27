# Calendar and time

Time zones, calendars, holidays and scheduling. **Product default** values are configurable examples from one Saudi app specification. Labels: `sources.md`.

## Defaults

- Time zone `Asia/Riyadh`: UTC+3 since 1947, no DST. Store UTC instants; render in `Asia/Riyadh` by zone name, not fixed offset. Days start at 00:00 Asia/Riyadh.
- The week starts on Sunday. Government working days are Sunday to Thursday; the Friday–Saturday weekend took effect on 29 June 2013 under the 23 June Royal Order (SPA; **verify**). Private schedules vary; the order gives no private-sector two-day statutory rest entitlement.
- Name the Hijri calendar explicitly as Umm al-Qura: `ar-SA-u-ca-islamic-umalqura`. Convert with a library or ICU's `islamic-umalqura`; `islamic-civil`, `islamic-tbla` and plain `islamic` are different calendars.
- Keep admin-maintained Ramadan, Eid and Hajj records per Hijri year. Use official announcements; until then label dates provisional, since moon sighting can shift them a day. Configure Eid holiday lengths too; fixed holidays are below.
- Store business dates as Gregorian keys: salaries, budgets, fiscal years, contracts, ZATCA invoices, permit deadlines and calendar exports. Compute periods and deadlines in the contract's or statute's calendar (Civil Transactions Law Art. 2 counts its own periods and deadlines in Hijri; the Hijri majority age is one example). Hijri is otherwise for display, religious use and some official documents.
- Where users expect both calendars, show both, with `هـ` after the Hijri year and `م` after the Gregorian. Example: `8 جمادى الأولى 1448 هـ · 19 أكتوبر 2026 م`.
- Prayer times: compute them per city with the Umm al-Qura method from a pinned library version. Keep Friday midday (Jumu'ah) free of meetings, sessions and notifications.
- Treat whether a person fasts or prays as sensitive religious data (**inferred** from PDPL's sensitive class for religious belief; see `../compliance/data-protection.md`). Keep fasting mode and personal iftar/suhoor times on-device, excluded from analytics, notification payloads, exports and staff views. Personal Ramadan features require opt-in; never infer fasting from date, locale or language. Date-driven banners and store-hour overrides are fine.

## Decision guide

- Choose Gregorian, Hijri or both in the spec. Ask or use audience defaults: both for government and formal Arabic; Gregorian with optional Hijri for consumer apps.
- Birth date: offer a هجري / ميلادي switch matching the document. The ID's first digit (1 → Hijri, 2 → Gregorian) is only a pre-selection guess; allow changes. Show the conversion below so users enter the date once. Citizens' Hijri and residents' Gregorian document dates are widespread practice; no official source was found.
- Legal majority is 18 Hijri years (Civil Transactions Law, Art. 12(2); **verify**). Driving, employment, insurance and banking may set different ages; Absher-specific rules were not found. Ask which applies and name the calendar in code. For day 30 births whose anniversary month has 29 days, the legal anniversary rule is **unverified**. Resolve it with the authority before enforcing an age gate.
- Ramadan hours and Eid length differ by public or private sector. Ask which, or make them configurable.
- Account for Ramadan in scheduling, working hours, food, notifications and marketing. Ask about business-hour changes; operators must save date-ranged overrides explicitly.
- Friday: ask whether the business closes all day or only around Jumu'ah, and make it a setting.
- Prayer-aware scheduling: ask whether bookings, calls or sessions should pause for prayer, and whose city sets the times (venue or user).
- Prayer times and Hajj logistics need the user's city or coordinates. Hajj season (Dhu al-Hijjah) affects Makkah and Madinah.
- Past vs. future dates: past Umm al-Qura dates are fixed; future religious dates stay provisional until announced.
- Whose clock owns a deadline? Name it: Saudi operations, the venue, the provider, the buyer or the user. Show the zone when audiences cross zones.

## Core knowledge

### Storing dates

| Value | Stored |
|---|---|
| An instant (created at, appointment start) | ISO 8601 UTC; displayed in `Asia/Riyadh` |
| A calendar date (birth, expiry, invoice date) | Gregorian `YYYY-MM-DD` as the canonical key, plus `{ calendar: "hijri", hijri: {year, month, day} }` when the source document is Hijri |
| A duration or age | computed at read time |

Preserve typed Hijri parts to match the document after conversion-table revisions. Compute "today" in `Asia/Riyadh`, not the device zone.

### Hijri implementation

- JS: `Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura-nu-latn', …)` or `en-SA-u-ca-islamic-umalqura`. Gregorian Arabic: `ar-SA-u-ca-gregory-nu-latn` (months `يناير … ديسمبر`).
- Gregorian → Hijri: format at 12:00 UTC using ICU/CLDR `islamic-umalqura` in UTC to avoid midnight errors. Hijri → Gregorian: most formatters cannot parse Hijri. Estimate days since 19 July 622 (12:00 UTC): (year − 1) × 354.36667 + (month − 1) × 29.530588 + (day − 1). Search outward up to ±20 days for matching Hijri parts. No match means invalid input, such as the 30th of a 29-day month.
- Pin one canonical converter and table version. Matching year bounds do not make ICU and `hijridate` interchangeable: they disagree on many dates in their overlapping range (test record: `research/reports/source-access-log-D.md`). For example, 17 August 2029 maps to 6 Rabi al-Thani 1451 in ICU and 7 Rabi al-Thani 1451 in `hijridate`. Use one service or identical versioned tables at both ends; preserve original document parts.
- Share the chosen converter's bounds across frontend and backend validation. ICU's Umm al-Qura table covers 1300–1600 AH; outside it ICU silently falls back to the arithmetic calendar (older ICU builds covered 1318–1480). Python `hijridate` covers 1343-01-01 to 1500-12-30 AH (1924-08-01 to 2077-11-16). Reject years outside the narrowest converter in the pipeline.
- Java: `HijrahDate` (check its bundled range). Python: `hijridate` (the successor to `hijri-converter`). ICU: `islamic-umalqura`.
- Umm al-Qura is the civil calendar prepared by KACST. The Supreme Court sets Ramadan, Eid and Hajj dates from moon sighting, and they can differ from it by a day.
- A Hijri year has about 354–355 days, so Hijri and Gregorian ages drift apart by about a year every 33 years. A person reaches 18 Hijri years about 6–7 months before 18 Gregorian years (Civil Transactions Law, Art. 12(2)).
- Month grids start on Sunday (CLDR `ar-SA` first day), matching the work week.

### Religious dates as data

- Per Hijri year, store an Umm al-Qura estimate with source URL and check date, then separate official start and end announcements. The end stays provisional after start confirmation; months have 29 or 30 days. Preserve the estimate and log reasons for corrections beyond one day.
- Corrections update banners and labels only. Bookings, plans, orders, records and reminders retain Gregorian instants and calendar-export IDs.
- Derive Arafah (9 Dhu al-Hijjah), Eid al-Adha, the first ten days of Dhu al-Hijjah and the Tashriq days from one Dhu al-Hijjah anchor; Ashura from its own Muharram anchor.
- Separate observance from announced leave: Eid al-Fitr is 1 Shawwal; leave lasts longer.
- Keep exact authority-issued Gregorian deadlines for Hajj and Umrah permits and visas. List Umrah visa, Kingdom-entry, Makkah-entry, permit and departure milestones separately.
- When no record exists yet, say so: «لم تُنشر تواريخ رمضان بعد». Mark a provisional count «تقديري» and an announcement-dependent range «التواريخ بانتظار التأكيد».
- Look up dates yearly. Hijri dates shift about 11 days earlier each Gregorian year; Ramadan cycles through winter and summer over about 33 years. Adjust fasting length, iftar and Maghrib schedules. Format example only (Umm al-Qura advance table, **verify**): Ramadan 1448 ≈ 8 February – 8 March 2027, Eid al-Fitr ≈ 9 March 2027.

### Working hours

- Government offices run from about 7:30–8:00 to 14:30–15:00. Private-sector hours vary. Shop hours, meal times and summer behaviour: `everyday-life.md`.
- In Ramadan, the Labor Law (Art. 98, **verify**) limits actual working hours for Muslim employees in the private sector to 6 a day and 36 a week. Civil-service Ramadan hours are 5 a day, normally 10:00–15:00 (civil-service regulations Arts. 11–12, as cited in secondary material; **verify**).
- Freelancers and contractors set their own hours; employee limits don't cap them.

### Public holidays

| Holiday | Basis | Notes |
|---|---|---|
| Founding Day (يوم التأسيس) | 22 February | 1 day. Since 2022 |
| National Day (اليوم الوطني) | 23 September | 1 day |
| Eid al-Fitr | Hijri; private sector 4 days from the day after 29 Ramadan (**verify**) | Announced yearly. Civil service: 25 Ramadan – 5 Shawwal (Art. 127, **secondary-only**) |
| Eid al-Adha | Hijri; private sector 4 days from Arafah (9 Dhu al-Hijjah) (**verify**) | Announced yearly. Civil service: 5–15 Dhu al-Hijjah (Art. 127, **secondary-only**) |

- Private-sector leave (Labor Law Implementing Regulation Art. 24, **verify**): Eid al-Fitr 4 days starting the day after 29 Ramadan by Umm al-Qura, Eid al-Adha 4 days from Arafah day (9 Dhu al-Hijjah), National Day and Founding Day 1 day each.
- Government entities staffed under the Labor Law (authorities, programs and similar): each Eid holiday is 4 to 5 working days, minimum and maximum, per the royal order gazetted at https://uqn.gov.sa/details?p=24401.
- Civil-service spans are announced each year and run longer than the private-sector four days. The spans in the table are a **secondary-only** reference, not the year's announcement; check each year's announcement (**verify** per occasion).
- What happens when a holiday overlaps the weekly rest day or annual leave: `../business/operations.md`.
- Banks and financial-market holidays may follow the SAMA-published schedule; there is no official public holiday API or machine-readable dataset (`tools.md`).

Observance dates for 2026 to 2028, as of 26 October 2026. Fixed holidays are statutory Gregorian dates; their Hijri equivalents are Umm al-Qura conversions, not official designations. Eid dates are moon-sighting: 2026 was announced by the Supreme Court (carried by SPA), 2027 and 2028 are computed and stay **provisional** until announced, and can move by a day either way.

| Holiday | 2026 | 2027 | 2028 |
|---|---|---|---|
| Founding Day (يوم التأسيس) | 22 Feb (1447-09-05) | 22 Feb (1448-09-15) | 22 Feb (1449-09-26) |
| Eid al-Fitr (عيد الفطر) | 20 Mar (1447-10-01), announced | 9 Mar (1448-10-01), **provisional** | 26 Feb (1449-10-01), **provisional** |
| Eid al-Adha (عيد الأضحى) | 27 May (1447-12-10), announced | 16 May (1448-12-10), **provisional** | 5 May (1449-12-10), **provisional** |
| National Day (اليوم الوطني السعودي) | 23 Sep (1448-04-12) | 23 Sep (1449-04-22) | 23 Sep (1450-05-04) |

Re-check each year before use: the Supreme Court call for Eid al-Fitr (before 29 Ramadan) and for Eid al-Adha (before 10 Dhu al-Hijjah), and the annual civil-service announcement.

Flag Day (11 March) is a commemoration, not a day off. Keep provider schedules open on public holidays; mark nothing missed unless the operator closes them.

### Fridays

- Style Friday and Saturday as weekend days and let each business set its own Friday hours.
- Block Friday midday for Jumu'ah. New schedules pre-fill 11:30–13:30 Asia/Riyadh (**product default**), editable and removable; this is not a published prayer time. Some businesses close all of Friday: offer that as a separate setting («الجمعة إجازة»).
- When Eid falls on a Friday, both the Eid closure and the Jumu'ah block apply.

### Ramadan

- Ramadan may shift demand into the evening. Check the product's traffic and venue schedules before choosing support hours or campaign times.
- A Ramadan window such as 21:00–02:00 crosses dates. Group slots by start date and count each session once. Label after-midnight times with weekday and Gregorian date («الثلاثاء 16 فبراير، 00:30 بتوقيت الرياض»), not "tonight".
- Day boundary: an iftar meal logged at 01:00 belongs to the date it started on; suhoor belongs to the fast that follows it. Show a "last night" group as a display label only.
- Notifications (**product default**): editable quiet hours from local Fajr + 30 minutes until 12:00, and 15 minutes either side of iftar. If Fajr is unknown, ask for a start time. Discard quiet-hour reminders without catch-up bursts. Device quiet hours govern local reminders; for server pushes, point to phone Focus or notification settings.
- Service levels (**product default**): define whether response clocks pause during nights, weekends or Eid holidays. Publish the agreed Ramadan support hours in Riyadh time.
- Distinguish ordering from eating. Pre-iftar ordering campaigns can fit; review eating and drinking imagery for audience and placement. Fit lunch meetings, service hours and deadlines to participants' schedules. State separate purchase and service windows in Riyadh time; moon-date corrections leave accepted orders unchanged.
- Subscriptions and billing run through Ramadan and Eid unchanged; a pause is the user's choice, requested without giving a reason.
- Greetings: "Ramadan Kareem" / "رمضان كريم" or «رمضان مبارك», "Eid Mubarak" / "عيد مبارك". Ramadan product copy (describe the plan, not the person's observance; meal words): `../language/copywriting.md`.

### Eid

- Show a neutral Eid notice; streaks, plans and billing continue. Offer a pause or a holiday schedule as an option.
- Eid prayer is its own event per locality, taken from the announcement, not calculated from Fajr.
- No fasting prompts or fasting templates on Eid days and the Tashriq days.

### Prayer times

- Five daily prayers: Fajr, Dhuhr, Asr, Maghrib, Isha.
- Umm al-Qura method: Fajr at 18.5° below the horizon; Isha 90 minutes after Maghrib, or 120 minutes in Ramadan (angles as published by praytimes.org and adhan-js; **secondary-only**). Older libraries use 18° or 19°, so check the version.
- Adhan JS `CalculationMethod.UmmAlQura()` uses a 90-minute Isha interval; its upstream guide requires a +30-minute adjustment during Ramadan. Check each language port's API and behavior separately before applying the same adjustment.
- Compute times per city and date; seasonal shifts differ by prayer and location. Derive breaks from those times, not national timetables or fixed gaps.
- Pin the library version. Before updating, cross-check several cities across all twelve months against a second source, such as Aladhan method 4. Hold updates with any difference over 2 minutes. If computation fails, show no times and ask users to check locally («تحقق من أوقات الصلاة المحلية قبل تأكيد جدولك.»), and flag stale data to the operator («تحتاج أوقات الصلاة إلى مراجعة»).
- Location: use the venue's city for in-person bookings and the user's city for personal reminders. Makkah and Madinah keep the Riyadh date with their own prayer times; abroad, ask the user to reconfirm local times.

### Prayer in daily life (all year)

**general knowledge** points have no source in this skill; orientation only.

| Prayer | Arabic | When | What it touches |
|---|---|---|---|
| Fajr | الفجر | Before dawn | Early gym sessions, deliveries, before-work calls |
| Sunrise (boundary) | الشروق | Ends the Fajr window | Not a prayer; show it as a time, not a reminder |
| Dhuhr | الظهر | Just after midday | Falls inside office and school hours; lunch-time meetings |
| Asr | العصر | Mid to late afternoon | Afternoon meetings, school pick-up, the end of government hours |
| Maghrib | المغرب | At sunset | Evening retail and dining peak starts around it; the shortest window |
| Isha | العشاء | About 90 minutes after Maghrib | Evening classes, events and late shopping |

- Dhuhr and often Asr fall in working hours. Allow short prayer breaks; offices, malls, airports and petrol stations commonly have a prayer room (مصلى) (**general knowledge**). Avoid Dhuhr meetings or leave a gap.
- Since July 2021, shops may stay open during prayer with staff prayer arrangements (Federation of Saudi Chambers circular «اتحاد الغرف السعودية», press-reported, not law or MoC decree; **secondary-only**; no 2026 reconfirmation or repeal found). Some still close voluntarily; allow prayer pauses in store hours (**inferred**). Service apps keep running with brief dips in staff responsiveness.
- Show five prayers plus sunrise with Arabic and English names for the chosen city and date. Highlight the next prayer; label city and calculation method (Umm al-Qura).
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
- Session breaks (**product default**): when prayer falls inside a booked class, call or session, insert a break (10 minutes; options 15 or 20). Keep coached/billed minutes and price unchanged. Always break for Maghrib inside a session. Show: «متوقفة لاستراحة الصلاة».
- Warn when a chosen slot overlaps prayer; leave the slot in place and let the user choose. Offer «تضمين استراحة صلاة في الجلسات» as an opt-in setting.
- Let providers block prayer gaps as their own hours, distinct from computed prayer times. Disclose when sunset is not computed: «هذه أوقاتك أنت، وليست جدول صلاة. المغرب يتغير خلال السنة، فعدّلها حين تختلف.» (a shipped default gap was 17:45–18:45).
- Calls: offer muting call audio at the adhan («كتم المكالمة وقت الأذان»).
- Notifications: marketing and awareness pushes stop at 22:00 and resume at 09:00 (01:00–12:00 in Ramadan), following CST's SMS rule (`../language/communication-defaults.md`); transactional notices can go at any time. Product defaults: delay reminders that fall within 20 minutes after an adhan to the end of that window; merge session, weather and prayer notices due within 10 minutes of each other into one.
- Ramadan sessions: offer timing options rather than prescribing one: before iftar (ending 30–90 minutes before Maghrib), after iftar (1–2 hours after), or late (about 21:30–00:30, after taraweeh). Late-night waitlist offers expire quickly (15 minutes, **product default**) because people are asleep or at prayer.
- A prayer-break preference is sensitive like fasting data (**inferred**, Defaults). Get separate opt-in. Store only the preference, not attendance, and say so in the consent text, e.g. «نحفظ هذا الإعداد لتنظيم المواعيد، ولا نسجل حضورك للصلاة. يمكنك إيقافه في أي وقت.»

## Check before delivering

- [ ] One pinned Hijri converter/table or service spans frontend and backend; bounds match it.
- [ ] Ramadan/Eid dates and Eid leave are configured, provisional until announced; corrections preserve bookings and orders.
- [ ] Isha includes the Ramadan +30 minutes.
- [ ] Prayer times use a pinned Umm al-Qura library per city/date; gaps, iqama waits and breaks are configurable, preserving billed minutes and price.
- [ ] Friday midday and Eid are clear of meetings, launches, sessions and notifications; Ramadan quiet hours apply.
- [ ] After-midnight Ramadan times carry the weekday and Gregorian date.
- [ ] Fasting and prayer preferences stay on the device or behind their own consent, and nothing infers them.
- [ ] Business dates are Gregorian keys; periods and deadlines use the governing calendar; legal majority is counted in Hijri years.

## Sources

Holiday dates and lengths, Ramadan hours and work-hour rules are set yearly: confirm against Ministry of Human Resources and Social Development (HRSD) and Saudi Press Agency announcements and the Umm al-Qura calendar before hard-coding.

- HRSD, Labor Law Art. 98 and Ramadan hours: https://hrsd.gov.sa/en/knowledge-centre/articles/312
- Royal Order on the government working week, 23 June 2013, effective 29 June 2013 (SPA): https://www.spa.gov.sa/7e453de27d ; private-sector scope clarification: https://www.spa.gov.sa/1123097
- HRSD private-sector Eid leave, four days each: https://www.hrsd.gov.sa/sites/default/files/2021-01/4012021.pdf
- HRSD, public-holiday leave and the rule for a holiday that overlaps the weekly rest day: https://www.hrsd.gov.sa/en/knowledge-centre/articles/322
- Royal order, government-entity Eid leave, 4 to 5 working days per Eid: https://uqn.gov.sa/details?p=24401
- Saudi Press Agency (holiday announcements): https://www.spa.gov.sa/
- Royal Order A/371 (24/6/1443H), Founding Day: https://www.spa.gov.sa/2324647 ; National Day, Labor Law Implementing Regulation Art. 24: https://www.hrsd.gov.sa/en/knowledge-centre/articles/322
- SPA, Supreme Court calls for the 2026 Eids: Eid al-Fitr https://www.spa.gov.sa/en/N2541040 ; Eid al-Adha https://www.spa.gov.sa/en/N2587986
- ICU `islamic-umalqura` for the 2027 and 2028 Eid dates and the Umm al-Qura conversion of the fixed holidays: https://github.com/unicode-org/icu
- Umm al-Qura calendar: https://www.ummulqura.org.sa/
- Civil Transactions Law, Arts. 2 and 12(2): https://www.uqn.gov.sa/details?p=23125
- ICU `islamcal.cpp` (Umm al-Qura range): https://github.com/unicode-org/icu ; `hijridate` API (range): https://hijridate.readthedocs.io/en/stable/api.html ; IANA tz database: https://www.iana.org/time-zones
- Product defaults (quiet hours, Friday closure window, iqama waits, session breaks, Ramadan session timing, religious-date records): a Saudi fitness app's nutrition and scheduling specification (2026), not an official source.
- Shop opening at prayer times (July 2021, **secondary-only**): Sabq https://sabq.org/saudia/bpzc4v ; CNN Arabic https://arabic.cnn.com/middle-east/article/2021/07/16/a-decision-to-allow-shops-to-open-during-prayer-times-in-saudi-arabia
- **Secondary-only**: Gregorian adoption for civil-service pay (2016) and official dealings (2023); the Umm al-Qura prayer angles (praytimes.org, adhan-js); civil-service Ramadan hours and Eid leave (Arts. 11–12, 127) as cited in that specification. Disagreements are recorded in `research/sources-and-research.md`.
