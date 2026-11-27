# Entertainment, seasons, cafes and dining places (2026-11-27)

Research note for `@verifier` and `@coordinator`. No skill files edited.

## Evidence and fetch status

Retrieved 27 Nov 2026. Labels follow [sources.md](../../skills/saudi-context/references/core/sources.md).

- **Primary fetched:** `https://gmedia.gov.sa/en/age-classification` (HTTP 200, read in full) — GAMR cinema age classifications (`G`, `PG`, `PG12`, `PG15`, `R15`, `R18`).
- **Reachable but JS/shell only:** `https://webook.com/en` (HTTP 200, Cloudflare/client-rendered shell, no event text).
- **Blocked / unreachable:** `https://www.gea.gov.sa` (HTTP 403); `https://www.gamr.gov.sa` (HTTP 000).
- **Carried from existing repo guides:** `sectors/food-and-beverage.md` (MOMAH/Balady licensing, Balady tobacco & 24-hour permits), `business/events.md` (seasons, weather-first scheduling, Maghrib/Isha breaks), `sectors/tourism-hospitality.md` (GEA/RCU/season calendar routing).
- **Search summaries only (**secondary-only**):** Webook scope, SevenRooms/TheChefz/TableCheck booking patterns, Ramadan set-menu/minimum-spend norms, indoor padel/karting/boulevard venues, Anti-Smoking Law M/56 indoor & <18 rules, and 100% tobacco excise tax.

---

## 1. Entertainment, ticketing and seasonal calendars

### Ticketing and seasons
- **Webook (`webook.com`):** Primary ticketing platform for major seasons (Riyadh Season, Jeddah Calendar/Season, Diriyah Season, AlUla events) and sports/concerts (**secondary-only**; JS shell confirmed live on `webook.com`).
- **GEA & Enjoy Saudi (`gea.gov.sa`):** General Entertainment Authority regulates public entertainment events and publishes seasonal calendars (**secondary-only**; `gea.gov.sa` returned HTTP 403 on 27 Nov 2026). Confirm announced dates per organiser before booking (`references/sectors/tourism-hospitality.md`, `references/business/events.md`).
- **Seasonal rhythm:** Outdoor mega-zones (e.g., Boulevard World, desert/heritage winter seasons in Riyadh, Diriyah, AlUla) cluster in cooler months (~Oct–Mar); indoor anchors (e.g., Boulevard City indoor zones, malls, museums such as teamLab Borderless in Historic Jeddah) run year-round (**secondary-only**).

### Cinema chains and GAMR age ratings
- **GAMR age classification (primary-verified, `gmedia.gov.sa/en/age-classification`, 27 Nov 2026):**
  - **G:** Suitable for all ages.
  - **PG:** Parental guidance recommended under 12.
  - **PG12:** Parental guidance required under 12.
  - **PG15:** Parental guidance required under 15 (under-15s allowed if accompanied by adults).
  - **R15:** Viewers under 15 not allowed.
  - **R18:** Viewers under 18 not allowed.
- **Note on `R12`:** Secondary blogs still mention `R12`, but GAMR's live classification page on 27 Nov 2026 lists only `G`, `PG`, `PG12`, `PG15`, `R15`, `R18` (do not cite `R12` as active without an official source).
- **ID enforcement:** Major cinema chains (VOX, AMC, Muvi) check National ID / Iqama / Passport for `R15` and `R18`; parental consent does not override `R15` or `R18` (**secondary-only**).

### Indoor family entertainment, padel, karting, malls and boulevards
- **Summer daytime default:** From May to September, daytime heat pushes social, family and sport activity indoors into air-conditioned malls, boulevards and entertainment complexes; outdoor activity shifts after Maghrib (`references/business/events.md`; **secondary-only**).
- **Formats:**
  - *Malls and boulevards:* Anchor dining, cinemas, arcades (e.g., Sala Hub at Boulevard City), adventure/trampoline parks (SuperPark, BOUNCE), bowling/simulators (**secondary-only**).
  - *Padel and karting:* Padel has widespread indoor air-conditioned courts for summer play alongside winter outdoor courts; AR/electric karting (e.g., BattleKart in Riyadh/Jeddah) operates indoors (**secondary-only**).

---

## 2. Dining, cafes and reservations

For F&B licensing, Balady health certificates, Arabic calorie/allergen menu rules, e-payment mandate and halal certification, see `references/sectors/food-and-beverage.md` (not duplicated here).

### Specialty coffee and drive-thru culture
- **Car-centric and drive-thru format:** Specialty coffee chains and local roasters operate extensive architectural drive-thrus alongside sit-down flagships; coffee runs function as afternoon and late-night social meetups (**secondary-only** / **general knowledge**).

### Daily and Ramadan rhythms
- **Late evening peak:** Heavy dine-in and cafe traffic typically runs **21:00–01:00+** (and later on weekends and in summer), with many specialty cafes operating past midnight (**secondary-only**; 24-hour operation requires a Balady permit per `sectors/food-and-beverage.md`).
- **Ramadan bookings:** Dining shifts to **Iftar** (~sunset / 18:00+) and **Suhoor** (late night until ~03:00). Upscale restaurants and hotel tents often switch Iftar to fixed-price sharing menus/buffets (e.g. ~SAR 200–450+ per person, **secondary-only**, indicative only) and set a per-person minimum spend for Suhoor or private majlis/gazebo seating (**secondary-only**). Book early for the first/last ten nights and Thu/Fri nights.

### Booking channels, deposits and dress codes
- **Booking channels (**secondary-only**):**
  - **TheChefz:** Luxury food/dessert delivery, specialty coffee and seasonal event/dining bookings.
  - **SevenRooms / TableCheck:** Widely used by upscale restaurants (e.g., Via Riyadh, Diriyah/Bujairi, Jeddah waterfront/Tahliya) for table reservations and guest management.
  - **WhatsApp / direct phone:** Common for large groups, private majlis seating and hotel Ramadan tents.
- **Deposits & cancellation:** High-demand venues frequently require a card guarantee or deposit, with strict no-show/late-cancellation fees (**secondary-only**).
- **Upscale dress codes:** Smart casual to formal; beachwear and athletic activewear are commonly refused at fine-dining venues (**secondary-only**). Local attire (thobe, abaya) or modest smart-casual Western wear is standard.

### Shisha and smoking rules in cafes
- **Municipal permit:** Serving shisha or tobacco requires a specific Balady tobacco permit (`sectors/food-and-beverage.md`) and compliance with MOMAH spatial/distance rules from residential areas, mosques and schools (**secondary-only**).
- **Indoor smoking & ventilation:** Under the Anti-Smoking Law (Royal Decree M/56) and executive regulations, indoor smoking is broadly banned in enclosed public places; permitted smoking/shisha areas require isolated mechanical ventilation separate from food-prep/non-smoking zones (**secondary-only**).
- **Age & tax:** Selling or serving tobacco/shisha to anyone under **18** (or admitting under-18s to shisha sections) is prohibited, with fines up to SAR 5,000 and closure (**secondary-only**). Tobacco and *mu'assel* carry a **100% excise tax** (**secondary-only**; see `references/compliance/tax-einvoicing.md` for excise rules).

---

## 3. Top findings and unverified items

### Top findings
1. **GAMR live ratings (`gmedia.gov.sa`, primary):** Active cinema ratings are `G`, `PG`, `PG12`, `PG15`, `R15`, `R18`; `R12` does not appear on GAMR's current classification page.
2. **Primary ticketing:** Webook (`webook.com`) is the main ticketing platform for seasons and major events (**secondary-only**).
3. **Booking split:** SevenRooms / TableCheck handle upscale table bookings; TheChefz covers luxury dining delivery and seasonal reservations; WhatsApp/phone handles large groups and hotel tents (**secondary-only**).
4. **Deposits & Ramadan pricing:** Upscale venues and Ramadan Iftar/Suhoor tents commonly use card guarantees, fixed Iftar menus or Suhoor minimum spends (**secondary-only**).
5. **Evening & summer rhythm:** Peak dining/cafe hours run 21:00–01:00+; May–Sep daytime leisure moves indoors (malls, Boulevard City, indoor padel/karting).
6. **Shisha/smoking rules:** Requires a Balady tobacco permit (`sectors/food-and-beverage.md`), isolated ventilation, <18 ban, and 100% excise tax (**secondary-only**).

### Unverified / needs primary fetch
- Exact MOMAH spatial distance numbers (metres from mosques/schools/housing) and current Balady shisha-permit fee/conditions (`momah.gov.sa` / Balady not fetched).
- Royal Decree M/56 exact article numbers and current fine schedule (`laws.boe.gov.sa` not fetched).
- GEA Enjoy Saudi live calendar structure (`gea.gov.sa` returned HTTP 403).
- Exact deposit amounts and cancellation cut-off windows per booking platform (varies by venue).
