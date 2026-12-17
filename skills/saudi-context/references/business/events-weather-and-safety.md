# Events: weather, heat and safety

Use forecasts and NCM warnings to plan for heat, humidity, dust, rain and cold nights. Confirm medical cover separately. For permits, approvals, calendar clashes and conduct, see [Events and outdoor activations](events.md).

## Defaults

- **Humid heat is worse than dry heat at the same reading.** Judge heat stress from temperature **and** humidity (heat index or WBGT), not air temperature alone. A summer night in Jeddah or on the Gulf coast can be more dangerous than Riyadh at a higher temperature.
- **Every outdoor plan needs a weather trigger.** Name the decision-maker, specify the NCM alert or reading and state what happens next (delay, shelter, move indoors, cancel).
- Take forecasts and warnings from NCM (`ncm.gov.sa` / Anwaa app), not generic weather apps alone.

## Decision guide

| Situation | Do this |
|---|---|
| Choosing a month | Outdoors: Oct–Apr for most cities. Summer: indoors, late night, or Abha, Al-Bahah or Taif. Check Ramadan, Eid, Hajj and big-event clashes ([events](events.md)) |
| Choosing an hour | Hot months: after Maghrib; no open-air start before Maghrib; avoid 10:00–16:00 even for setup in sun. Winter desert, north and highlands: early evening with heating for late hours |
| Coastal summer (Jeddah, Dammam, Khobar, Jubail) | Indoors, or night event with shade, misting, cooling zones and heat-illness medical cover; use heat index, not temperature |
| Desert or north in winter (AlUla, Tabuk, Hail, NEOM area) | Plan for cold nights near freezing (Tabuk mean Jan low ~3°C, **secondary-only**); heaters, blankets, warm drinks, staff kit |
| Nov–Apr anywhere (Asir/Abha also Jul–Aug), esp. Jeddah, Makkah, wadis | Flash-flood plan: no venue in a wadi bed or low-lying lot; check drainage and access; watch NCM orange and red alerts |
| Spring to early summer | Dust plan: wind limits for stages, tents, screens and drones; visibility stop rule; masks and eye wash at first aid |

## Core knowledge

### Weather and climate by season

NCM national ranges for maximum temperature: Dec–Feb 20–30°C, Mar–May 30–40°C, Jun–Aug 35–45°C, Sep–Nov 25–35°C. Climate overview: `references/core/country-primer.md`.

Typical summer conditions (monthly means, **secondary-only**: NOAA/WMO 1991–2020 via public climate tables; NCM sells official station normals):

| City | Summer mean max | Summer humidity | Notes for events |
|---|---|---|---|
| Riyadh | ~43°C (Jul–Aug) | ~10% in July | Dry heat; nights stay hot; winter nights ~9–11°C |
| Jeddah | ~38–39°C | 53–67% (Jul–Sep) | Humid heat; November is wettest month; flash floods |
| Dammam / Khobar | ~45°C | inland 23–34%; coast higher (**inferred**) | Hottest summer afternoons; humid coast |
| Abha | ~31°C | — | Summer escape; rain peaks Mar–Apr and Jul–Aug |
| Tabuk | ~38°C | — | Winter lows ~3°C, record −7°C |
| AlUla | — | — | Published monthly figures inconsistent; get NCM data before planning |

- **Dust:** spring/summer, peaking May–June with NW winds >50–60 km/h; visibility <1 km (**secondary-only**, NCM via press). Years vary widely.
- **Rain and floods:** mostly Nov–Apr in north/centre; summer rain in SW (Asir ~300 mm/yr). Short storms flood wadis and poorly drained streets.

### NCM warnings and data

- **Early-warning levels** (`ncm.gov.sa/en/early-warning`), by governorate: **Yellow** (area may be affected), **Orange** (area is affected; take care), **Red** (severe weather or floods; follow Civil Defence instructions, tell attendees in Arabic and English on every channel).
- Warnings include heavy rain, high winds and raised dust. The press reports heat alerts, but whether high temperature is a standard EWS category is **unverified**.
- The public can get forecasts and alerts via NCM's Anwaa app («أنواء»).
- **There is no open API.** NCM Direct API Integration, MeteoKSA (10-day forecasts, warning dashboard, 1.6 km model), historical data and climatic studies are paid services for entities with a CR (`ncm.gov.sa`). Public climate data is limited to seasonal ranges and annual station means (1985–2019).

### Heat stress

- **No Saudi authority publishes a heat-index or WBGT threshold for events or the public** (searched Nov 2026). Saudi sources give:
  - **HRSD:** midday outdoor work ban (15 Jun–15 Sep, 12:00–15:00), with drinking water, shade, rest areas and monitoring, but no index threshold.
  - **MOH SALEM risk tool:** expected weather >32°C or <10°C raises an event's risk score.
  - **Public Health Authority (Weqaya) crowd heat guide (Hajj 1447):** heatstroke means core temperature >40°C; advises shade, rotation, cool rest areas and ~1 cup fluid every 15–20 minutes during activity (**secondary-only**).
  - **EXPRO heat-stress procedure** (government projects only): heart-rate monitoring, removing a worker whose core temperature >38.5°C, 500 ml water before shift.
- For a numeric trigger, borrow a named foreign standard and label it: US NWS heat index bands (caution 27–32°C, extreme caution 32–41°C, danger 41–54°C, extreme danger >54°C) or WBGT per ISO 7243 (**general knowledge**, not Saudi rules). State which one you used.
- Plan for heat illness: shade over queues/standing areas, cooling zones, free water points, misting where humidity is low (adds little on a humid coast, **inferred**), first-aid staff trained for heat illness, announcements in Arabic and English.

### Medical cover, water and crowd

- **Private health institutions** (MOH licensing annex 65, sections 5–7, **verify**). Ask who will provide cover. A private institution must apply for each event separately and submit its SALEM form to the regional Health Affairs Directorate for final assessment. Confirm approved numbers of medical points, ambulance teams, mobile teams and personnel. The event's technical supervisor must be an emergency medicine senior registrar below 10,000 attendees or an emergency medicine consultant at **10,000 or more**.
- **MOH planning estimates** (policy 032, 10-hour event, expected casualties ~1–2% of attendance). Confirm current requirements with the Directorate. Whether the 2024 SALEM material supersedes policy 032 remains **unverified**. Use the final assessment for staffing.

  | Attendance | Ambulances | First-aid posts | Medical staff |
  |---|---|---|---|
  | 500 | 0 | 1 | 2 |
  | 1,000 | 0 | 1 | 4 |
  | 5,000 | 1–2 | 2 | 10 |
  | 10,000 | 2–4 | 3 | 16 |
  | 20,000 | 4–8 | 4 | 22 |
  | 50,000 | 10–20 | 4 | 40 |

  Policy 032 calls for ≥2 first-aiders and 1 triage person per first-aid post. Check annex 65 section 4 separately for licensed private medical points. Use the top of the ambulance range for very-high-risk or VIP events. Confirm cover with Saudi Red Crescent, a private provider or the health cluster. Plan at the top of each range for heat-exposed outdoor events (**inferred**).
- **Drinking water:** no official Saudi ratio found. Set one in the plan, state its basis, keep water free and reachable without leaving shade.
- **Toilets.** Check the [site rules and existing-facilities exception](events.md#conduct-and-audience).

### Building an event-planning tool

- **Inputs:** city/coordinates; indoor/outdoor/mixed; shade cover; expected/peak attendance; audience (families, children, older people); duration/hours; crew setup hours.
- **Date-window ranking:** score dates/hours on NCM climate normals (paid; label any other source), Umm al-Qura calendar/Ramadan/Eid/Hajj, sunset/prayer times, big-event calendar and school holidays. Return reasons with score, never a bare number.
- **Forecast monitoring (10 days out):** use NCM Direct API or MeteoKSA (commercial API is fallback; label it); map NCM yellow/orange/red to organiser triggers (watch, prepare, act); compute hourly heat index or WBGT and name standard used.
- **Outputs:** recommended start time; shade, cooling and water quantities; MOH medical cover; crew schedule respecting midday ban; permit checklist with lead times; Arabic/English attendee notices; forecast uncertainty, non-Saudi labels on foreign heat thresholds, and current-season permit, midday-ban and event-calendar dates.

## Sources

[Sources for this guide](../citations/business/events-weather-and-safety.md)
