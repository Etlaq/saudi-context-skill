# Country primer

Use Saudi history, government, geography and national symbols to avoid generic "Gulf" or pre-2017 assumptions.

Review history, geography, climate and government structure yearly. Check officeholders, the currency peg, electrical standards, emergency numbers and giga-project status when they matter. Population figures belong to the culture files and change with GASTAT releases.

## Defaults

1. Use Saudi facts, dialect, dress and rules, rather than borrowing from the UAE, Qatar or "the Gulf" (`../business/cultural-differences.md`).
2. Riyadh is the capital; Jeddah is the main Red Sea port and commercial city.
3. Region names, spellings, ISO 3166-2:SA codes and capitals: `../localization/fields/lists.md`.
4. Name posts, not people, in fixed text ("the Crown Prince and Prime Minister"), and check the holder on SPA (`government-directory.md`). Historical kings may be named.
5. Keep history and government factual. Avoid political, succession or royal-family commentary (`../business/business-culture.md` Default 5).
6. Don't assume an audience is Saudi or Muslim. About 44% of residents are non-Saudi (GASTAT 2024 estimate; figures and breakdown in `../business/cultural-differences.md`).
7. Describe Saudi Arabia as it is in 2026: tourism visas, cinemas, concerts, women driving and mixed workplaces are ordinary.

## Decision guide

| The task | Do this |
|---|---|
| "About Saudi Arabia" page, pitch deck background, explainer | Use the timeline and structure below; cite official sources; stay brief and neutral |
| A form or dataset with regions or cities | Use the IDs in `../localization/fields/lists.md`; place descriptions below |
| Scheduling outdoor work, events, deliveries or shoots | Check the season and climate notes below and the summer work ban in `../business/operations.md` |
| Selling hardware or appliances | 230 V, 60 Hz, Type G plugs (Electricity row below); check the product's SASO conformity rules before writing specs |
| National Day, Founding Day or Flag Day content | Dates in `calendar-time.md`; framing in `../language/copywriting.md`; flag and emblem rules in `../business/business-culture.md` |
| Travel, pilgrim or holy-city content | Entry rules and seasons in `../sectors/tourism-hospitality.md` |
| A question on how laws are made | `../compliance/legal-system.md` |

## Core knowledge

### History: a short timeline

Dates are **general knowledge** unless marked. Check Sources.

| Year | Event |
|---|---|
| 1727 | Imam Muhammad bin Saud founds the first Saudi state in Diriyah, outside today's Riyadh. Founding Day (22 Feb) marks this |
| 1818 | The first state ends when an Ottoman-Egyptian campaign takes Diriyah |
| 1824 | Imam Turki bin Abdullah founds the second Saudi state, with Riyadh as its seat; it ends in 1891 |
| 1902 | Abdulaziz bin Abdulrahman Al Saud (Ibn Saud) recovers Riyadh and begins the unification campaigns |
| 1932, 23 Sep | The Kingdom of Saudi Arabia is proclaimed, joining the Hijaz and Najd and their dependencies. National Day marks this |
| 1937, 11 Mar | King Abdulaziz approves the current flag design; Flag Day marks this (saudiflag.sa) |
| 1938 | Commercial oil is found at Dammam No. 7, Dhahran |
| 1992 | The Basic Law of Governance, the Shura Council Law and the Law of Regions are issued (details: `../compliance/legal-system.md`) |
| 2016, 25 Apr | Vision 2030 launched (official Vision achievements booklet) |
| 2017–2019 | Social reforms: cinemas, women driving, eased guardianship travel rules (dates and labels: `../business/cultural-differences.md`) |

Kings in order: Abdulaziz (1932–1953), Saud (1953–1964), Faisal (1964–1975), Khalid (1975–1982), Fahd (1982–2005), Abdullah (2005–2015), Salman (2015–, as of Oct 2026). Fahd adopted the title «خادم الحرمين الشريفين» (Custodian of the Two Holy Mosques) in 1986, and it has been used since. Honorifics in letters: `../language/dialects.md`.

### Government structure

- **The King** heads the state and has final executive, regulatory (legislative) and judicial authority under the Basic Law. Laws issue by royal decree.
- **The Crown Prince** («ولي العهد») is the designated successor. Royal Order A/61 of 1/3/1444H (27 Sept 2022) named the Crown Prince **Prime Minister** («رئيس مجلس الوزراء»), as an exception to Basic Law art. 56 and the relevant Cabinet Law provisions. The King chairs Cabinet sessions he attends. Check the current officeholder on SPA (**verify**).
- **The Council of Ministers** («مجلس الوزراء») sets policy, approves laws article by article and runs the ministries. Two councils sit under it for economy and for security; ministries and authorities: `government-directory.md`.
- **The Shura Council** («مجلس الشورى») is appointed by the King to study draft laws and propose amendments. It cannot pass laws alone. There is no elected national legislature (**general knowledge**).
- **The Basic Law of Governance** («النظام الأساسي للحكم», 1992) is the constitutional text; the Quran and Sunnah are the constitution. Articles and the law-making ladder: `../compliance/legal-system.md`.
- **Regions**: each of the 13 regions has an emir («أمير المنطقة»), appointed by royal order, with a regional council. Governorates («محافظات») and centres sit under the region.
- **Cities**: municipal services, permits and building rules run through amanat («أمانة»; for example «أمانة منطقة الرياض», «أمانة محافظة جدة») and smaller municipalities («بلديات»), under the Ministry of Municipalities and Housing (MOMAH) and its Balady platform (`government-directory.md`). Municipal councils exist with partly elected members (**general knowledge**, **verify** current rules).

Route shop licences, signage permits and building approvals to the municipality (amanah), CRs to MoC, work visas to HRSD and MOI. Check the level before naming an authority (**inferred**).

### Regions and cities

The 13 administrative regions («المناطق الإدارية»), Arabic names, ISO codes and capitals: `../localization/fields/lists.md` Regions. There is no SA-13. Regional background (**general knowledge**):

| Region | Known for |
|---|---|
| Riyadh | The capital; government, head offices, finance; Diriyah; Riyadh Season events; Najdi heritage |
| Makkah | Makkah (Masjid al-Haram, Hajj, Umrah); Jeddah (Red Sea port, trade, King Abdulaziz International Airport, historic Al-Balad); Taif (summer resort, roses) |
| Madinah | Madinah (the Prophet's Mosque); Yanbu (industrial port); AlUla (Hegra, heritage tourism) |
| Eastern Province | Oil and gas (Saudi Aramco in Dhahran); Dammam, Al-Khobar and Dhahran as one metro; Jubail industry; Al-Ahsa oasis and dates; King Fahd Causeway to Bahrain from Al-Khobar; Gulf-leaning speech |
| Al-Qassim | Farming heartland; Buraydah date market; Unaizah |
| Hail | Northern Najd, farming, rock art |
| Tabuk | Northwest; NEOM and Red Sea coast projects (status **verify**); cold winters inland |
| Northern Borders | Arar; border with Iraq; phosphate mining |
| Al-Jawf | Sakaka; olives; Dumat al-Jandal |
| Jazan | Southwest coast; farming, Khawlani coffee, Farasan Islands |
| Najran | South; border with Yemen; mud-brick architecture |
| Al-Bahah | Highlands, forests, domestic summer tourism |
| Asir | Abha and the Sarawat mountains; cool summers; Al-Qatt Al-Asiri art; domestic summer tourism |

About two-thirds of residents live in the Riyadh, Makkah and Eastern regions (`../business/cultural-differences.md` Regions).

Holy cities: non-Muslims may not enter Makkah. Madinah access and the unresolved perimeter: `islam-in-practice.md`, Holy sites. Nusuk handles Hajj and Umrah permits. Hajj-season access controls cover everyone, including residents (`../sectors/tourism-hospitality.md`). Check the year's Hajj announcements before planning Makkah shoots, events or deliveries.

### Geography and climate

For figures, warnings and forecasts use the National Center for Meteorology (ncm.gov.sa).

- Mostly desert: the Nafud in the north, the Rub' al-Khali (Empty Quarter) in the south, the Dahna sand belt between, and the Najd plateau in the centre. The Hijaz and Sarawat mountains run along the west; Asir and Al-Bahah are the green, cooler highlands. There are no permanent rivers; wadis carry water only after rain.
- Summer (roughly May–September): extreme heat. Riyadh and the interior are dry; Jeddah, Dammam and the coasts are humid. Midday is when outdoor life stops. The summer midday outdoor-work ban: `../business/operations.md`.
- Winter (roughly November–February): mild days; nights can be cold, especially in the north and highlands, with frost and occasional snow (Tabuk mountains).
- Rain is low and irregular, mostly between November and April, with summer showers in Asir. Short heavy storms cause flash floods in wadis and in cities with limited drainage (Jeddah's floods are the known example). NCM and Civil Defence issue alerts; schools sometimes switch to remote learning on rain days (**general knowledge**).
- Spring and early-summer dust and sand storms disrupt visibility, flights and outdoor plans.

Business implications (**inferred**):
- Deliveries: cold chain for food and medicines in summer; rider heat breaks; delivery peaks move to the evening and late night.
- Events and outdoor shoots: schedule October to April; summer events go indoors or late at night; keep rain and dust contingency days.
- Outdoor ads: high sun and dust wash out fine detail and low contrast; summer footfall is in malls, not streets.
- Seasons: many residents travel in the summer school holiday; domestic summer tourism goes to Taif, Abha and Al-Bahah (`../business/marketing.md`).

### Everyday facts

| Item | Fact | Owner or check |
|---|---|---|
| Population | ~35.3M (GASTAT 2024 estimate), ~44% non-Saudi | `../business/cultural-differences.md` |
| Official language | Arabic; English is common in business and signage; expat communities speak Urdu, Hindi, Bengali, Malayalam, Tagalog and others (**general knowledge**) | `../language/dialects.md` |
| Religion | Islam is the state religion; citizens are Muslim, mostly Sunni, with a Shia minority; many residents are not Muslim. Keep sect out of content | `../business/business-culture.md` |
| Currency | Saudi riyal (SAR, «ريال سعودي»), 100 halalas; pegged at 3.75 per US dollar (**verify**; SAMA exchange-rate table, checked 25 Oct 2026) | Riyal sign: `../localization/arabic-ui.md` |
| Time | Asia/Riyadh, UTC+3, no daylight saving; week starts Sunday, weekend Friday–Saturday | `calendar-time.md` |
| Calendar | Gregorian for most business; Hijri (Umm al-Qura) in official and religious contexts | `calendar-time.md` |
| Driving | Right-hand traffic, left-hand-drive cars; speeds in km/h | |
| Electricity | 230/400 V, 60 Hz (Gulf low-voltage regulation, SASO). National plug: Type G, three rectangular pins, fused 13 A. Older buildings may still have 127/220 V supply and other sockets; the transition has no confirmed end date | saso.gov.sa |
| Measures | Metric; fuel in litres, land in square metres, gold in grams | |
| Phone | +966; mobiles start 05 locally | `../localization/fields/contact-and-address.md` |
| Internet | `.sa`, `.com.sa` and `.السعودية` via SaudiNIC | `../localization/search-and-discovery.md` |
| Emergency | 911 centres in Makkah, Madinah, Riyadh and the Eastern Region (SPA, 18 Jun 2026); 999 police, 997 ambulance, 998 Civil Defence. Do not claim nationwide 911 (**verify**; `../localization/fields/contact-and-address.md`) | |

### National symbols

- **Flag** («العلم»): green, with the Shahada «لا إله إلا الله محمد رسول الله» in white above a drawn sword; width two-thirds of the length (saudiflag.sa). The Shahada makes it sacred text. Usage rules, including half-mast, commercial use and merchandise: `../business/business-culture.md`.
- **Emblem** («الشعار»): two crossed swords under a palm tree. Not for commercial use (`../business/business-culture.md`).
- **Anthem**: «النشيد الوطني», opening «سارعي للمجد والعلياء» (**general knowledge**). Don't use it as a jingle or remix it.
- **National days**: Founding Day 22 Feb and National Day 23 Sep are public holidays; Flag Day 11 Mar is a commemoration, not a day off (`calendar-time.md`). Distinguish Founding Day (1727, Diriyah, heritage) from National Day (1932, unification) (`../language/copywriting.md`).

### Common mistakes agents make

| Mistake | Correct |
|---|---|
| Treating KSA as interchangeable with the UAE or "the Gulf": Emirati dress, Dubai prices, Khaleeji VO, UAE free-zone rules | Saudi-specific rules, talent and sources (`../business/cultural-differences.md`) |
| Jeddah as the capital, or "the Saudi government in Jeddah" | Riyadh is the capital; Jeddah is the port and commercial city |
| Pre-2017 rules: no women drivers, no cinemas, segregated restaurant entrances, no tourist visas | Current baseline (`../business/cultural-differences.md`) |
| The opposite error: assuming everything relaxed | Religion, royals, the flag and public decency rules held or tightened |
| "Mecca" and "Medina" in Saudi-facing copy | Makkah and Madinah, the official spellings |
| Wrong regions: "Mecca Province", "Al-Sharqiya Region", "Riyadh Emirate", counting 14 regions | Names and count from `../localization/fields/lists.md` |
| Assuming every user is Saudi, Arabic-speaking and Muslim | Name the audience: citizens, Arab expats, South Asian workers, Western professionals |
| Describing the King as Prime Minister today | Crown Prince is Prime Minister (**verify**) |
| Calling the Shura a parliament that passes laws | Appointed consultative council |
| "Persian Gulf" on maps or in copy | "Arabian Gulf" (`../business/business-culture.md`) |
| Treating Founding Day as "the old National Day" | Two separate days and identities |
| Summer outdoor launch or delivery promise at midday | Evening, indoor or winter scheduling |

Example (**inferred**): an investor slide could read "Capital: Riyadh. 13 regions. Population ~35M (GASTAT 2024). Currency SAR, pegged to the US dollar. Vision 2030 since 2016". Source each figure, mark the peg rate verify, and omit political commentary.

## Check before delivering

- [ ] Riyadh named as capital; no UAE or generic Gulf facts; region names match `../localization/fields/lists.md`, 13 regions.
- [ ] Officeholders described by post, holder checked on SPA; the Crown Prince as Prime Minister checked if stated.
- [ ] History neutral; Founding Day and National Day kept distinct.
- [ ] Peg rate, emergency numbers and project status carry their labels or were checked; electrical specs allow for legacy 127/220 V buildings.
- [ ] Audience not assumed Saudi or Muslim; holy-city entry stated correctly.
- [ ] Flag, emblem and anthem use passes `../business/business-culture.md`.
- [ ] Outdoor plans checked against season, Hajj and the summer work ban.

## Sources

Check officeholders and royal orders on SPA (spa.gov.sa, loads from abroad) and Umm al-Qura (uqn.gov.sa); laws on the Bureau of Experts; population on GASTAT; weather on NCM. Fetches on 24 Oct 2026, from outside the Kingdom: my.gov.sa and vision2030.gov.sa returned 403; sama.gov.sa failed TLS; iec.ch world-plugs returned 403; Saudipedia pages rendered without article content.

- Saudi flag (Ministry of Culture): https://www.saudiflag.sa/ (design, proportions, 11 March 1937 approval, Flag Day; fetched) ; guideline PDF: https://cms.saudiflag.sa/uploads/Saudi_flag_ENGLISH_2023_617441c5ce.pdf
- GASTAT: https://www.stats.gov.sa/en/home (2024 estimate 35,300,280; fetched)
- Basic Law, Council of Ministers Law, Shura Council Law: links in `../compliance/legal-system.md` Sources
- Saudi Press Agency: https://www.spa.gov.sa/ ; Umm al-Qura: https://www.uqn.gov.sa/
- National Center for Meteorology: https://ncm.gov.sa/
- SASO: Gulf low-voltage regulation (230/400 V, 60 Hz; fetched 25 Oct 2026): https://www.saso.gov.sa/en/Laws-And-Regulations/Technical_regulations/Documents/Gulf-Technical-Regulation-for-Low-Voltage-Electrical-Equipment-and-Appliances-BD-142004-01.pdf ; plugs and sockets campaign (Type G, 127 V phase-out): https://www.saso.gov.sa/ar/consumer_awareness/awareness_campaigns/plugs_and_sockets_campaign/Pages/campagine_about.aspx ; SAMA (exchange rate): https://www.sama.gov.sa/
- Vision 2030: https://www.vision2030.gov.sa (blocked from abroad)
- To check general-knowledge history (first and second states, 1902, 1932, Dammam No. 7, reign dates): Darah, King Abdulaziz Foundation, https://www.darah.org.sa/ ; Saudi Aramco history, https://www.aramco.com/ ; Saudipedia, https://saudipedia.com/
- Royal Order A/61 (27 Sept 2022): https://www.uqn.gov.sa/details?p=20247 ; SPA English: https://www.spa.gov.sa/2387811 ; Vision 2030 launch, per the booklet's Introduction (indexed text checked 26 Oct 2026): https://www.vision2030.gov.sa/media/irsiefvh/achievements-booklet_en.pdf ; 911 regions (18 Jun 2026): https://www.spa.gov.sa/fa/N2615201 ; SAMA exchange rates: https://sama.gov.sa/en-US/Currency/FinExc/pages/currency.aspx (checked 25 Oct 2026).
- Madinah access: `islam-in-practice.md` owns the rule and unresolved mapped boundary. Saudi eVisa terms §12.2, read 26 Oct 2026: https://visa.visitsaudi.com/Home/TermsConditions
