# Prayer times, Ramadan and Friday scheduling

Prayer-time calculation, Friday Jumu'ah, Ramadan and Eid product scheduling, and prayer-break defaults. **Product default** values are configurable examples from one Saudi app specification. Core calendar/Hijri rules and public holidays: `references/core/calendar-time.md`. Labels: `references/core/sources.md`.

## Defaults

- Compute prayer times per city using the Umm al-Qura method from a pinned library version.
- Keep Friday midday (Jumu'ah) free of meetings, sessions and notifications.
- Fasting and prayer status are sensitive religious data (**inferred** from PDPL's sensitive class; `references/compliance/data-protection.md`). Keep fasting mode, personal iftar/suhoor times and prayer-break preferences on-device or behind separate opt-in, excluded from analytics, notification payloads, exports and staff views. Never infer fasting from date, locale or language; date-driven banners and store-hour overrides are fine.

## Fridays

- Style Friday and Saturday as weekend days; let each business set its own Friday hours.
- Block Friday midday for Jumu'ah: new schedules pre-fill 11:30–13:30 `Asia/Riyadh` (**product default**, editable and removable; not a published prayer time). For an actual Jumu’ah or khutbah time, check the local mosque’s announcement for that week. A city timetable lists Dhuhr and does not establish the mosque’s sermon or iqama time. Offer full-day Friday closure («الجمعة إجازة») as a separate setting.
- When Eid falls on a Friday, both the Eid closure and the Jumu'ah block apply.

## Ramadan and Eid

- **Evening demand:** Ramadan shifts traffic into the evening; review traffic and venue schedules before setting support hours or campaigns.
- **Cross-midnight windows:** a slot like 21:00–02:00 crosses dates. Group by start date, count each session once, and label after-midnight times with weekday and Gregorian date («الثلاثاء 16 فبراير، 00:30 بتوقيت الرياض»), not "tonight". An iftar meal logged at 01:00 belongs to the date it started on; suhoor belongs to the fast that follows (show "last night" as a display label only).
- **Quiet hours** (**product default**): editable quiet hours from local Fajr + 30 minutes until 12:00, and ±15 minutes around iftar (ask for start time if Fajr is unknown). Discard quiet-hour reminders without catch-up bursts; device quiet hours govern local reminders.
- **Service levels** (**product default**): define whether response clocks pause during nights, weekends or Eid; publish Ramadan support hours in Riyadh time. Distinguish ordering from eating (pre-iftar ordering fits; review eating/drinking imagery for audience/placement). State separate purchase and service windows in Riyadh time; moon-date corrections leave accepted orders unchanged.
- **Billing and greetings:** subscriptions and billing continue unchanged through Ramadan and Eid; offer a user-requested pause with no reason required. Greetings: "Ramadan Kareem" / «رمضان كريم» or «رمضان مبارك», "Eid Mubarak" / «عيد مبارك» (`references/language/copywriting.md`).
- **Eid:** show a neutral Eid notice; streaks, plans and billing continue (offer a pause or holiday schedule). Eid prayer comes from local announcements, not Fajr calculation. No fasting prompts or templates on Eid or Tashriq days (11–13 Dhu al-Hijjah).

## Prayer times

- Five daily prayers: Fajr, Dhuhr, Asr, Maghrib, Isha.
- **Umm al-Qura method:** Fajr at 18.5° below horizon; Isha 90 minutes after Maghrib, or 120 minutes in Ramadan (parameters in the Adhan JS implementation; **verify** against the official city timetable). Adhan JS `CalculationMethod.UmmAlQura()` uses 90 minutes and requires a +30-minute Ramadan adjustment per its upstream guide; check each language port separately.
- Compute per city and date; derive breaks from computed times, not national timetables or fixed gaps.
- Pin library version; before updating, cross-check several cities across all 12 months against an official timetable for each city (for example, King Fahd Complex’s Riyadh and Madinah calendars) and hold updates with >2-minute differences. If computation fails, show no times and ask users to check locally («تحقق من أوقات الصلاة المحلية قبل تأكيد جدولك.»), flagging stale data to operators («تحتاج أوقات الصلاة إلى مراجعة»).
- **Location:** use venue city for in-person bookings, user city for personal reminders. Makkah and Madinah keep Riyadh's date with their own prayer times; abroad, ask users to confirm local times.

## Prayer in daily life

| Prayer | Arabic | When | What it touches |
|---|---|---|---|
| Fajr | الفجر | At true dawn | Early gym sessions, deliveries, before-work calls |
| Sunrise (boundary) | الشروق | Ends Fajr window | Not a prayer; show as a time, not a reminder |
| Dhuhr | الظهر | Just after midday | Inside office/school hours; lunch-time meetings |
| Asr | العصر | Mid to late afternoon | Afternoon meetings, school pick-up, end of government hours |
| Maghrib | المغرب | At sunset | Evening retail/dining peak starts; shortest window |
| Isha | العشاء | ~90 min after Maghrib | Evening classes, events, late shopping |

- Dhuhr and often Asr fall in working hours; offices, malls, airports and petrol stations commonly have a prayer room (مصلى) (**general knowledge**). Avoid Dhuhr meetings or leave a gap.
- Since July 2021, shops may stay open during prayer with staff prayer arrangements (Federation of Saudi Chambers circular «اتحاد الغرف السعودية», press-reported, not law or MoC decree; **secondary-only**; no 2026 reconfirmation or repeal found). Some still close voluntarily; allow prayer pauses in store hours (**inferred**).
- Show five prayers plus sunrise in Arabic and English for the chosen city and date; highlight next prayer and label city and method (Umm al-Qura). Refer to prayer neutrally («وقت الصلاة», «استراحة الصلاة») and keep prayer features opt-in.

## Scheduling around prayer

| Prayer | Busy window | Notes |
|---|---|---|
| Fajr | adhan + iqama wait | Before most business hours; early sessions and Ramadan quiet hours |
| Dhuhr | adhan + iqama wait | Replaced by Jumu'ah on Friday |
| Asr | adhan + iqama wait | Prefer sessions ending by Maghrib − 30 min (**product default**) |
| Maghrib | adhan + short iqama wait | Shortest gap, busiest moment; iftar in Ramadan |
| Isha | adhan + iqama wait | The configured Umm al-Qura Ramadan interval is 120 minutes after Maghrib. Check locally for the mosque’s iqama. |

- **Iqama wait** (**product default**): 20 min after adhan for Fajr, Dhuhr, Asr, Isha; 10 min for Maghrib (keep configurable).
- **Session breaks** (**product default**): insert a 10-minute break (options 15 or 20) when prayer falls inside a booked class/call, keeping billed minutes and price unchanged; always break for Maghrib. Show: «متوقفة لاستراحة الصلاة». Warn on slot overlap without blocking the user; offer «تضمين استراحة صلاة في الجلسات» as opt-in.
- Let providers set their own prayer gaps distinct from computed times, disclosing when sunset is not computed: «هذه أوقاتك أنت، وليست جدول صلاة. المغرب يتغير خلال السنة، فعدّلها حين تختلف.» (a shipped default gap was 17:45–18:45).
- **Calls & notifications:** offer muting call audio at adhan («كتم المكالمة وقت الأذان»). For promotional and awareness SMS, observe CST quiet hours. The communication guide gives the windows and message categories. Adopting them for app push is a **product default** (`references/language/communication-defaults.md`). Product defaults: delay reminders within 20 min after adhan until the window ends; merge session, weather and prayer notices due within 10 min.
- **Ramadan sessions:** offer before-iftar (ending 30–90 min before Maghrib), after-iftar (1–2h after), or late (~21:30–00:30, after taraweeh); late-night waitlist offers expire in 15 min (**product default**).
- **Sensitive-preference consent:** store only the preference, not attendance, e.g. «نحفظ هذا الإعداد لتنظيم المواعيد، ولا نسجل حضورك للصلاة. يمكنك إيقافه في أي وقت.»

## Sources

[Sources for this guide](../citations/core/prayer-and-ramadan.md)