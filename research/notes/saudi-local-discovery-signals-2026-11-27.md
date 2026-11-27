# Local discovery signals and Google Maps limits

Research note for `unslop-research` (#177), 27 November 2026. Extends `references/localization/search-and-discovery.md`, `references/business/marketing-channels-and-compliance.md` and `references/business/imagery-and-taboos.md`.

## Method and trust level

- **Primary-verified** (fetched 2026-11-27): Google Maps Prohibited & Restricted Content policy (`support.google.com/contributionpolicy/answer/7400114?hl=en`), TheChefz (`thechefz.co`), Webook (`webook.com/en` HTTP 200 JS shell).
- **Secondary-only** (from `search_web` summaries; portals returned JS shells, 403 or 000): CST Saudi Internet Report figures (`cst.gov.sa` SPA), Snap/Horizon Media/eye square map-discovery study, Google Maps Help Community threads, Okaz reporting on review defamation disputes, `mc.gov.sa` (HTTP 000), `hungerstation.com` / `jahez.net` (HTTP 403).
- **Unverified**: quantitative prevalence of incentivised 5-star reviews (no audit or survey found measuring the share of Riyadh/Jeddah venues offering free items), exact Google Maps pin-error rates in new districts, and exact seasonal-venue coverage gaps.

## 1. Why Google Maps ratings and listings are weak

| Weakness | Mechanism and evidence | Label |
|---|---|---|
| **Incentivised 5-star reviews** | Cafes and restaurants offer a free coffee, dessert or discount at checkout for showing a 5-star Google Maps review, or push staff-name mentions. Google Maps policy explicitly bans offering payment, discounts, free goods or services in exchange for reviews or removing negative reviews ("Fake engagement" / "Rating Manipulation", fetched 2026-11-27). Practice prevalence is anecdotal / press-reported, not measured. | Policy: **verified fact**; local practice: **secondary-only** / prevalence **unverified** |
| **Chilling effect on negative reviews** | Okaz reports disputes where venues threatened or sued customers over 1-star reviews; under the Anti-Cyber Crime Law (Art. 3(5)), factual negative reviews are lawful while false accusations or insults risk defamation liability (`references/business/imagery-and-taboos.md`). Fear of complaints suppresses honest 1–2 star reviews, skewing averages upward. | **secondary-only** |
| **High venue churn and stale hours** | Rapid F&B openings/closures and temporary pop-ups leave closed venues marked open. During Ramadan and Eid, venues shift to post-sunset/suhoor schedules (often until 02:00–04:00) and update Instagram or delivery apps without updating Google Business Profile special hours. | **secondary-only** |
| **Missing seasonal and pop-up venues** | Winter desert camps (*kashtas*), pop-up coffee trucks and temporary Season zones are absent or unpinned on Google Maps. | **secondary-only** (seasonal camp behaviour; no coverage audit) |
| **Wrong pins and unmapped new districts / desert / coast** | Vector tiles lag behind new Riyadh/Jeddah subdivisions; Google Maps restricts direct user road edits in the region ("cannot fix map issues in this region yet", Google Maps Help Community). Remote desert (*Thumamah*, *Rawdat Khuraim*) and coastal tracks lack off-road/topographical detail, risking soft sand or *sabkha* (salt flats). | **secondary-only** |
| **Missing crowd, family and vibe context** | Star averages do not show whether a venue suits families with children vs groups of friends, whether seating is indoor/outdoor, current queue wait times, or dress-code / minimum-spend rules. | **inferred** from venue/discovery behaviour |

## 2. Stronger discovery signals and workflows

Platform reach context (CST Saudi Internet Report, **secondary-only**; `cst.gov.sa` SPA not directly parsed): internet penetration ~99%, WhatsApp ~92.7%, Snapchat ~83.6%, TikTok ~77.0%, YouTube ~75.8%, Instagram ~40.8%, X ~34.9%.

| Channel | What it is reliable for | Limits / cautions | Label |
|---|---|---|---|
| **TikTok Arabic search** | Visual dish/interior/vibe discovery, new openings and hidden spots via Arabic queries (`أفضل مطاعم...`, `كافيهات...`, `كشتة`). | Paid creator ads are common; check disclosure / Mawthooq context (`references/business/marketing-channels-and-compliance.md`). | **secondary-only** |
| **Snapchat / Snap Map** | Real-time crowd, queue and vibe check from nearby public stories; spontaneous "where tonight" discovery. | Ephemeral; skewed toward younger and urban users. | **secondary-only** |
| **Instagram (official venue account)** | Current opening hours (especially Ramadan/Eid), pinned menus, temporary closures, dress code, minimum spend and booking link. | Curated aesthetic hides service/wait issues; pair with delivery apps or recent tags. | **secondary-only** |
| **X (formerly Twitter)** | Real-time crowd/traffic alerts, service complaints, event schedule changes and municipal/weather notices. | Lower general-population reach (~35–37%) than Snapchat/TikTok; noisy. | **secondary-only** |
| **Webook (`webook.com`)** | Official ticketing, schedules and availability for Riyadh Season, Boulevard World/City, concerts, sports (SPL) and cultural events. | JS SPA (HTTP 200, 2026-11-27); scope from **secondary-only** summaries. | **secondary-only** |
| **TheChefz / HungerStation / Jahez** | Live open/closed status, active menu/stock availability, price tier and high-volume order-verified review counts (e.g. `thechefz.co` fetched 2026-11-27 shows +3,000 restaurants, live open status and thousands of reviews per venue). | Delivery apps exclude dine-in-only spots and some reservation-only venues. | TheChefz: **verified fact**; cross-app use: **secondary-only** |
| **WhatsApp & word-of-mouth** | Group-decision coordination (links from TikTok/Snap + pin) and live location sharing for desert *kashtas* and unmapped spots. | Private; agents cannot query it, only advise the user to ask/share live location. | **secondary-only** |
| **Plus Codes, Satellite view, Gaia GPS / Wikiloc / Apple Maps** | Navigating new districts (Plus Codes or decimal GPS + Satellite layer) and established off-road *kashta* tracks (topographic overlays). | Never rely on static dropped pins in dunes; mark highway exit/asphalt point first. | **secondary-only** |

## 3. Agent recommendation rules

1. **Never rank or recommend purely by Google Maps stars.** Treat a high rating with generic/blank 5-star bursts or identical staff-name praise as a **red flag** for incentivised reviews; read 1–3 star reviews for recurring operational complaints (wait times, cleanliness, billing).
2. **Cross-check live status before sending a user there.** Verify opening hours, Ramadan/holiday shifts, seasonal closures and booking requirements on the venue's **Instagram**, **Webook** (for Season/ticketed events) or **TheChefz / HungerStation / Jahez** (active open status and menu) rather than trusting Google Maps hours alone.
3. **Qualify before recommending.** Ask:
   - **City and district** (traffic and parking vary sharply across Riyadh/Jeddah);
   - **Budget / price tier** (or minimum-spend tolerance);
   - **Group type** (family with kids, couples, friends) and **seating** (indoor AC vs outdoor, quiet vs lively);
   - **Timing** (daytime vs late-night/post-Maghrib, weekday vs Thursday–Saturday peak, Ramadan).
4. **Navigation handoff for unmapped or off-road spots.** For new suburbs, request a **Plus Code** or decimal coordinates and verify on Satellite view. For desert *kashtas* or remote beaches, advise live-location sharing and saving the asphalt/highway exit point; point to topographic/off-road apps rather than standard car routing.

## 4. Top findings & guide placement

### Top findings
1. Google Maps explicitly prohibits incentivised reviews (free goods/discounts/services for reviews or edits, `support.google.com/contributionpolicy/answer/7400114`, fetched 2026-11-27), yet "5 stars for free coffee/dessert" is a widely reported F&B tactic (**secondary-only**; prevalence **unverified**).
2. Fear of cybercrime/defamation complaints over 1-star reviews (reported by Okaz; Anti-Cyber Crime Law Art. 3(5) in `imagery-and-taboos.md`) further suppresses honest low ratings (**secondary-only**).
3. Google Maps hours frequently break during Ramadan/Eid shifts and high F&B venue churn, while seasonal *kashtas* and pop-ups are often missing (**secondary-only**).
4. In new Riyadh/Jeddah districts and desert/coastal areas, vector maps lag behind construction and direct road edits are restricted; Plus Codes, Satellite view, live location and off-road apps (Gaia GPS/Wikiloc) are more reliable (**secondary-only**).
5. Stronger live-signal sources are TikTok Arabic search, Snap Map (live crowd/vibe), Instagram official profiles (real hours/menus/closures), X (real-time alerts), Webook (official events), and delivery apps like TheChefz (`thechefz.co`, fetched 2026-11-27) for live open/stock status.

### Guide placement recommendation
- Add a concise **"Local discovery and navigation signals"** section to `core/everyday-life.md` (or the planned `core/outdoors-and-leisure.md`) and a cross-reference in `business/consumer-apps.md`, keeping all **secondary-only** / **unverified** labels intact.
