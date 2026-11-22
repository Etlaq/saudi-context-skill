# Skill edits proposal — advisor positioning (2026-11-22)
**Status: PROPOSAL ONLY — do not apply until Codex reviews return.** Prepared while 9 Codex reviews run. Sources: `research/reports/province-deep-research-2026-11-22.md` (already written) + live references read 2026-11-22. Target: position the skill as business + financial advisor (everything-in-one) while keeping every new fact labelled (GASTAT 2022 / Saudipedia / UNESCO / Map). No live `references/` file is edited by this document.

Conventions used in all diffs below:
- **verify** = check official source on the day (same vocabulary as `references/core/sources.md`).
- **UNVERIFIED** = no authoritative source fetched; never imitate, never publish as fact.
- Unified diffs use `-` (remove) / `+` (add). Where a full replacement table is clearer, the section gives the replacement table and names the exact lines it replaces.

## 0. Shared baseline (applies to §§1–2, 6)

- Population = GASTAT Census 2022 via GLMM (residents, not citizens). Total 32,175,224, 41.6% non-Saudi (verify).
- Riyadh + Makkah + Eastern = 21,738,465 ≈ 67–68%: say "~two-thirds (computed ~67% in 2022)" and "`references/business/cultural-differences.md` Regions".
- Makkah conflict footnote (required everywhere the figure appears): GLMM 8,021,463 (48.2% non-Saudi; 4.15M Saudi / 3.87M non-Saudi) vs alternative 7.77M (citypop) — **flag conflict, needs GASTAT PDF check**. Existing live tables use 8.02M; diffs keep 8.02M and add the footnote.
- Dishes = Culinary Arts Commission (CAC) 2024 designated dish via Saudipedia. Jareesh = national master dish; Maqshush = national dessert. Kabsa / mandi / masoob / areeka regional attributions stay **UNVERIFIED**.
- Architecture = Saudi Architecture Characters Map, launched 16 Mar 2025, 19 geography/climate styles (not administrative regions). King Salman Urban Charter (2021, "Salmani style") is the parallel vocabulary. Never present Najdi as all-Saudi.
- ICH: name elements individually, **never a total**. WHS: 8 inscribed (7 cultural + 1 natural); Tentative entries named separately, never as WHS.

## 1. `references/core/country-primer.md` — Regions table (~lines 62–82)

Replace the 2-column "Known for" table (lines 66–80) with the enriched table. Keep lines 62–65 and 82–84, with the edits noted after the table.

```diff
-**general knowledge**):
+**general knowledge**, populations GASTAT Census 2022 via GLMM (**verify**)):
 | Region | Known for |
 |---|---|
-| Riyadh | The capital; government, head offices, finance; Diriyah; Riyadh Season events; Najdi heritage |
-| Makkah | Makkah (Masjid al-Haram, Hajj, Umrah); Jeddah (Red Sea port, trade, King Abdulaziz International Airport, historic Al-Balad); Taif (summer resort, roses) |
-| Madinah | Madinah (the Prophet's Mosque); Yanbu (industrial port); AlUla (Hegra, heritage tourism) |
-| Eastern Province | Oil and gas (Saudi Aramco in Dhahran); Dammam, Al-Khobar and Dhahran as one metro; Jubail industry; Al-Ahsa oasis and dates; King Fahd Causeway to Bahrain from Al-Khobar; Gulf-leaning speech |
-| Al-Qassim | Farming heartland; Buraydah date market; Unaizah |
-| Hail | Northern Najd, farming, rock art |
-| Tabuk | Northwest; NEOM and Red Sea coast projects (status **verify**); cold winters inland |
-| Northern Borders | Arar; border with Iraq; phosphate mining |
-| Al-Jawf | Sakaka; olives; Dumat al-Jandal |
-| Jazan | Southwest coast; farming, Khawlani coffee, Farasan Islands |
-| Najran | South; border with Yemen; mud-brick architecture |
-| Al-Bahah | Highlands, forests, domestic summer tourism |
-| Asir | Abha and the Sarawat mountains; cool summers; Al-Qatt Al-Asiri art; domestic summer tourism |
+| Region | Known for | Pop 2022 | Non-Saudi | CAC 2024 dish | Map style(s)* |
+|---|---|---|---|---|---|
+| Riyadh | The capital; government, head offices, finance; Diriyah (At-Turaif WHS 2010); Riyadh Season; Al-Faw WHS 2024 (Riyadh region) | 8.59M | 48.3% | Marqooq (Riyadh) | Central Najdi |
+| Makkah | Makkah (Masjid al-Haram, Hajj, Umrah); Jeddah (Red Sea port, trade, airport, Al-Balad WHS 2014); Taif (summer resort, roses ICH 2024) | 8.02M† | 48.2% | Saleeg (Makkah) | Hejazi Coast; Taif Highlands; Tuhama Coast/Foothills |
+| Madinah | Madinah (Prophet's Mosque); Yanbu (industrial port); AlUla (Hegra WHS 2008 — Nabatean sandstone tombs; basalt is the error to drop) | 2.14M | 36.8% | Madini rice | Inner Madinah; Madinah Rural; Hejazi Coast |
+| Eastern Province | Oil and gas (Aramco, Dhahran); Dammam–Khobar–Dhahran metro; Jubail; Al-Ahsa WHS 2018; Causeway to Bahrain; speech varies by community, not one accent | 5.13M | 42.4% | Hasawi rice (red short-grain, Al-Ahsa only) | Al-Ahsa Oasis; Al-Qatif Oasis; East Coast; Eastern Najdi (interior) |
+| Al-Qassim | Farming heartland; Buraydah date market; Unaizah | 1.34M | 26–33%‡ | Klija | Central Najdi‡ |
+| Hail | Northern Najd; farming; Rock Art WHS 2015 (Jubbah/Shuwaymis) | 0.75M | ~29% | Kubaibat | Northern Najdi |
+| Tabuk | Northwest; NEOM / Red Sea / AMAALA (status **verify**); cold winters, snow nearby | 0.89M | ~28% | Sayadiyah | Tabuk Coast |
+| Northern Borders | Arar; Iraq border; phosphate (Waad al-Shamal) | 0.37M | ~27% | Mulaihiyah | Northern Najdi (no separate style) |
+| Al-Jawf | Sakaka; olives (23M trees, ~88% KSA); Dumat al-Jandal | 0.60M | ~26%§ | Bakeelah | not found — do not assign |
+| Jazan | Southwest coast; farming; Khawlani coffee ICH 2022; Farasan Islands (MAB 2021) | 1.40M | ~29% | Maghsh | Farasan Islands; Tuhama Coast; Tuhama Foothills |
+| Najran | South; Yemen border; stone/clay tower houses; Hima WHS 2021 | 0.59M | 33.3% | Raqsh | Najran |
+| Al-Bahah | Highlands, forests, domestic summer tourism | 0.34M | ~26% | Muqanah | Sarawat Mountains |
+| Asir | Abha, Sarawat; cool summers; Al-Qatt Al-Asiri ICH 2017; Rijal Alma'a is Tentative only (2015), not WHS | 2.02M | ~29% | Haneeth | Aseer Escarpment; Abha Highlands; Sarawat Mountains; Tuhama Foothills; Tuhama Coast |
-About two-thirds of residents live in the Riyadh, Makkah and Eastern regions (`references/business/cultural-differences.md` Regions).
+About two-thirds of residents live in the Riyadh, Makkah and Eastern regions — computed ~67% in 2022 (`references/business/cultural-differences.md` Regions). National dishes: Jareesh (master dish) and Maqshush (national dessert); kabsa/mandi/masoob/areeka regional attributions are **UNVERIFIED**.

\* Map styles per Saudi Architecture Characters Map (16 Mar 2025), 19 geography/climate styles — full list in `references/business/cultural-differences.md`.
† Makkah: GLMM 8,021,463 (48.2% non-Saudi) vs alternative 7.77M — **conflict, needs GASTAT PDF check**.
‡ Al-Qassim: exact Saudi/non-Saudi split not in the GASTAT region table; 26–33% is the secondary bucket (**verify**). Map label Central Najdi inferred — **verify** gazette.
§ Al-Jawf: GLMM 73.9% Saudi vs Saudipedia headline 67.7% — **flag both**.
```

Also fix the geography bullet: `Hegra` examples must read sandstone (Nabatean-carved), never basalt (Codex heritage fix).

## 2. `references/business/cultural-differences.md` — Regions section (~lines 34–51)

Replace the bullets at lines 47–50 with upgraded citations and the full named lists. Line 36–44 table stays; add footnotes † ‡ § to the Makkah / Qassim-bucket / Jawf rows.

```diff
-- Regional dishes (Culinary Arts Commission, 2024; **secondary-only**): one dish per province, among them marqooq (Riyadh), saleeg (Makkah), Hasawi rice (Eastern Province), klija (Qassim), haneeth (Aseer) and maghsh (Jazan). Jareesh is the national dish and maqshush the national dessert. Take the full list from Saudipedia. Kabsa is on neither list; regional attributions for kabsa, mandi, masoob and areeka are **unverified**. Breakfast, meal times and coffee habits: `references/core/everyday-life.md`.
+- Regional dishes (Culinary Arts Commission, 2024, via Saudipedia designated-dish list): Riyadh Marqooq, Makkah Saleeg, Madinah Madini rice, Eastern Province Hasawi rice, Al-Qassim Klija, Hail Kubaibat, Tabuk Sayadiyah, Northern Borders Mulaihiyah, Al-Jawf Bakeelah, Jazan Maghsh, Najran Raqsh, Al-Bahah Muqanah, Asir Haneeth. National dishes: Jareesh (master dish) and Maqshush (national dessert). Kabsa is on neither list; regional attributions for kabsa, mandi, masoob and areeka are **UNVERIFIED**. Breakfast, meal times and coffee habits: `references/core/everyday-life.md`.
-- UNESCO intangible heritage (**secondary-only**): Saudi elements include the Najdi Ardah (2015), Al-Qatt Al-Asiri (2017), Khawlani coffee from Jazan (2022) and Taif roses (2024). Name elements, never a total. Sources conflict: 16 as of Nov 2025 per Saudipedia and Arab News; Wikipedia adds the bisht and Arabic kohl from 2025; Sadu's co-nominating states differ. "Arabic coffee, a symbol of generosity" is a multinational entry; commercial naming: `references/business/business-culture.md` Etiquette (Coffee).
+- UNESCO intangible heritage (UNESCO ICH Saudi page via Saudipedia — name elements, **never a total**; counts conflict, so no number is quoted): Majlis (2015); Ardah Njdiyah (2015); Mezmar (2016); Al-Qatt Al-Asiri (2017); Date palm (2019, multinational); Al Sadu (2020); Falconry (2021, multinational); Traditional thobe tailoring (2021); Khawlani coffee from Jazan (2022); Alheda'a call (2022); Traditional engraving / Harees (2023); Henna (2024, multinational); Taif roses (2024); Semsemiyah (2024); Arabic coffee, a symbol of generosity (multinational; dallah; commercial naming is "Saudi coffee" per MoC 30 Jan 2022); Traditional weaving / Bisht (2025); Arabic kohl (2025). Confirm against the ICH Saudi page; Sadu's co-nominating states differ by source. Commercial naming: `references/business/business-culture.md` Etiquette (Coffee).
-- Saudi Architecture Characters Map (launched 16 Mar 2025; **secondary-only**): 19 styles defined by geography and climate, not administrative region, e.g. Central Najdi, Hejazi Coast, Asir Escarpment, Farasan Islands, Al-Ahsa Oasis, Al-Qatif Oasis (spellings vary by outlet). With the King Salman Urban Charter (2021, "Salmani style") it makes regional heritage an official design vocabulary: name the style, and don't present Najdi as all of Saudi Arabia (**inferred**).
+- Saudi Architecture Characters Map (launched 16 Mar 2025; Crown Prince announcement via MoC/Saudipedia): 19 geography/climate styles — Central Najdi, Northern Najdi, Tabuk Coast, Inner Madinah, Madinah Rural, Hejazi Coast, Taif Highlands, Sarawat Mountains, Aseer Escarpment, Tuhama Foothills, Tuhama Coast, Farasan Islands, Abha Highlands, Bisha Desert, Najran, Al-Ahsa Oasis, Al-Qatif Oasis, East Coast, Eastern Najdi — each with traditional / transitional / contemporary readings. With the King Salman Urban Charter (2021, "Salmani style"; 6 values: Authenticity, Continuity, Human-Centered, Livable, Innovation, Sustainability) it makes regional heritage an official design vocabulary: name the style, and don't present Najdi as all of Saudi Arabia (**inferred**). Contrast set: Najdi laban/rabads/furjat/shurfat; Hijazi coral mangabi + taklilat + lime + roshan; oases mud/coral courtyards; Asir stone+mud multi-storey + slate rain bands + Qatt; Farasan whitewash + Kamaryat glass; Hegra Nabatean sandstone (never basalt). Spellings may vary by outlet (**verify** gazette).
```

Keep the digital-use bullet (line 50) as-is; it already carries the CST source and the "no invented shares" rule.

## 3. `references/language/dialects.md` — Regional dialects (~lines 104–132)

Keep the Najdi/Hijazi bullets and the vocabulary table. Replace the "South and North" bullet (line 109) with four Orientation blocks. All new forms are **UNVERIFIED** beyond Jazani; imitation is banned — neutral Saudi spoken Arabic or MSA unless a local writes/reviews.

```diff
-- South and North: highly diverse. Use neutral Saudi spoken Arabic or MSA unless a local writes it; imitated regional dialect reads as mockery.
+- **Eastern Province (orientation only — no single accent).** Speech follows the speaker's community and family origin (Najdi-origin and tribal families, Al-Ahsa, Qatif and others). Some speakers use Gulf-shared items such as «وايد»; others never do. Treat these as community or family features, not province-wide markers, and don't write "Eastern" copy by adding them. Hasawi uvular [q]/[g] phonology carries a citation risk — do not present a Hasawi/Baharna wordlist without an authoritative lexicon (**UNVERIFIED**). Local reviewer required.
+- **Southern dialects (orientation only).** Jazani (Jazan) is distinct: [ʔam-] definite article, non-emphatic /r/, initial CC clusters (**verified** per Jazani study; what/how/pronouns **UNVERIFIED**). Ghamdi/Zahrani (Al-Bahah) reportedly retain interdentals/diphthongs; Asiri (Asir) is Yemeni-adjacent — both **UNVERIFIED** for copy use. Najran (Najran): only a secondary "Southern Najdi" claim (Banu Yam); no lexicon fetched (**UNVERIFIED**). Use neutral Saudi spoken Arabic or MSA unless a local writes it; imitated southern dialect reads as mockery.
+- **Northern dialects (orientation only).** Northwestern Arabian is a distinct group, not Najdi/Hijazi: Tabuk Bani Atiyah feminine -ki > -ik, plural feminine -kin > -kum (Palva group, York 2025 study — **verify**); Duba mixes Bedouin and settled traits. Hail is Northern Najdi (Shammar: qaf/[g], jeem/[dZ], wesh/wein) but a Hail-only lexicon is **UNVERIFIED** — do not invent. Northern Borders / Al-Jawf share the Najdi base (Ethnologue "North Najdi" for Al-Jawf; phonology **UNVERIFIED**). AlUla/Elawi northern variant is **UNVERIFIED** — do not caricature. Do not reuse the Najdi/Hijazi table for Tabuk; neutral Saudi unless a local reviews it.
+- **Hadronic: Najran (orientation only — do not imitate).** Najran carries Hadraic suffix -l (a non-Arabic element). No copy lexicon exists here (**UNVERIFIED**). Never imitate Najran speech without a local reviewer. Demographic note only: Yam (Qahtan/Hamdan) majority Ismaili per HRW 2008, single source — never infer sect from name or region (`references/business/business-culture.md`, `references/core/sources.md`).
```

Binding rules to add at the end of the section (after the vocabulary table):

```
Rule: MSA for documents; neutral Saudi spoken Arabic nationally; local dialect only when a local writes or reviews it (Defaults). Banned without an authoritative lexicon + local reviewer: Hail-only wordlist, Hasawi/Baharna wordlist, Tabuk imitation, Najran imitation, AlUla/Elawi caricature. Any dialect copy must name its native reviewer in the delivery.
```

## 4. `references/core/everyday-life.md` — Food and dining (~lines 91–98)

Replace the first bullet (line 93) with the designated-dish table. Keep breakfast / meal-time / coffee bullets; add the kabsa ban.

```diff
-- Main dishes and regional designations: `references/business/cultural-differences.md` Regions.
+- Designated dishes (Culinary Arts Commission 2024 via Saudipedia; cite, don't improvise). National: Jareesh (master dish, cracked wheat/vegetable, optional lamb) and Maqshush (national dessert, honeyed cake with ghee/dates).
+
+| Province | Designated dish | Notes |
+|---|---|---|
+| Riyadh | Marqooq — wheat discs in meat-vegetable stew | National: Jareesh + Maqshush |
+| Makkah | Saleeg — creamy rice cooked in broth + milk | Breakfast: mutabbaq, ma'soob |
+| Madinah | Madini rice — white rice in red broth | Dates: Ajwa, Anbara, Safawi, Ruthana, Barni al-Ula, Sukrah |
+| Eastern Province | Hasawi rice — red short-grain, Al-Ahsa only | Second after dates; never generic "Hasawi" |
+| Al-Qassim | Klija — whole-wheat cookies, date syrup/cardamom | Buraydah UNESCO City of Gastronomy 2021 |
+| Hail | Kubaibat — vine leaves / rice / meat | Harees, Hanaini also served |
+| Tabuk | Sayadiyah | Northwest |
+| Northern Borders | Mulaihiyah | — |
+| Al-Jawf | Bakeelah (Bukayla) | Holwa date is Slow Food |
+| Jazan | Maghsh — meat in a stone pot | Khawlani coffee ICH 2022 |
+| Najran | Raqsh (Ruqsh) | Wafed, Bur, Hamisa also served |
+| Al-Bahah | Muqanah (Maqana) | — |
+| Asir | Haneeth — slow lamb in a clay oven | Al-Qatt Al-Asiri ICH 2017 |
+
+Kabsa, mandi, masoob and areeka regional attributions are **UNVERIFIED** — never present them as designated dishes.
```

## 5. `references/sectors/tourism-hospitality.md` — Seasons and destinations (~lines 63–65)

Replace the paragraph at line 64 with the 8-WHS table + Tentative row + per-region one-liners. Keep the licence/visa body above untouched.

```diff
 ### Seasons and destinations
-Riyadh Season 2026 was announced to start 21 Oct for 10 weeks (GEA via SPA, 26 Sep 2026; **verify** current operating dates). Visit Saudi's Arabic page repeats this but displays 20 Oct 2026 to 28 Feb 2027 in its date fields. The conflicting operating calendar remains **unverified**; confirm venue dates before booking. Other city seasons (Jeddah and others) follow their organisers' announcements. AlUla is run by RCU; Red Sea Global (PIF) develops The Red Sea and AMAALA (**unverified**). Calendar weight: `references/business/marketing.md`.
+Riyadh Season 2026 was announced to start 21 Oct for 10 weeks (GEA via SPA, 26 Sep 2026; **verify** current operating dates). Visit Saudi's Arabic page repeats this but displays 20 Oct 2026 to 28 Feb 2027 in its date fields. The conflicting operating calendar remains **UNVERIFIED**; confirm venue dates before booking. Other city seasons (Jeddah and others) follow their organisers' announcements. AlUla is run by RCU; Red Sea Global (PIF) develops The Red Sea and AMAALA (**unverified**). Calendar weight: `references/business/marketing.md`. Outdoor windows: October–April; summer indoors/evenings; cold chain in summer (`references/core/country-primer.md` Geography).
+
+World Heritage (UNESCO WHC Saudi page; 8 inscribed: 7 cultural + 1 natural — name sites, never a total):
+
+| Site | Region | Inscribed |
+|---|---|---|
+| Hegra / Al-Hijr (Nabatean sandstone tombs — never basalt) | Madinah | 2008, first Saudi WHS |
+| At-Turaif, Diriyah | Riyadh | 2010 |
+| Historic Jeddah, the Gate to Makkah | Makkah | 2014 |
+| Rock Art in the Hail Region (Jubbah/Shuwaymis) | Hail | 2015 |
+| Al-Ahsa Oasis | Eastern | 2018 |
+| Hima Cultural Area | Najran | 2021 |
+| Uruq Bani Ma'arid (natural) | Riyadh | 2023 |
+| Al-Faw | Riyadh | 2024 |
+
+Tentative List only (not WHS): Rijal Alma'a (2015); Thee Ain (2015 per UNESCO — the 2012 date is wrong); Dumat / Ancient Walled Oases (2022, scope **verify**). Never cite Rijal Alma'a as a 2021 inscription.
+
+Per-region one-liners: Riyadh — At-Turaif, Masmak, Edge of the World + Riyadh Season, Qiddiya/Diriyah tours; Makkah — Al-Balad, Corniche, Red Sea diving (Makkah entry rules above); Madinah — Hegra, Dadan, Jabal Ikmah via RCU; Eastern — Al-Ahsa (Qaisariya, Jawatha), Tarout, Ithra; Qassim — Water Tower, Shinanah, Uyun Jiwa; Hail — Faid, Salma; Tabuk — Wadi Disah, Haql, Duba castle (no WHS); Northern Borders — Linah, Darb Zubaydah (no UNESCO found); Al-Jawf — Dumat Lake, olive festival (no WHS); Jazan — Farasan ferry/ferry islands, Fifa, Wadi Lajab; Najran — Al-Aan (1689), Al-Ukhdood; Al-Bahah — Raghadan/Khairah, Shada; Asir — Soudah, Rijal heritage (Tentative), Asir National Park. Farasan Islands hold Saudi's first MAB listing (2021).
```

## 6. `references/localization/fields/lists.md` — Regions + Cities

IDs stay stable (ISO `SA-01…SA-14`, no `SA-13`). Add a "Known-for" column to Regions; extend Cities. Postal mapping stays marked **unofficial**.

```diff
-| ID | Arabic | English | Capital | Postal first digit |
-|---|---|---|---|---|
-| `SA-01` | منطقة الرياض | Riyadh | riyadh | 1 |
-| `SA-02` | منطقة مكة المكرمة | Makkah | makkah | 2 |
-| `SA-03` | منطقة المدينة المنورة | Madinah | madinah | 4 |
-| `SA-04` | المنطقة الشرقية | Eastern Province | dammam | 3 |
-| `SA-05` | منطقة القصيم | Al-Qassim | buraydah | 5 |
-| `SA-06` | منطقة حائل | Hail | hail | 5 |
-| `SA-07` | منطقة تبوك | Tabuk | tabuk | 4 |
-| `SA-08` | منطقة الحدود الشمالية | Northern Borders | arar | 7 |
-| `SA-09` | منطقة جازان | Jazan | jazan | 8 |
-| `SA-10` | منطقة نجران | Najran | najran | 6 |
-| `SA-11` | منطقة الباحة | Al-Bahah | al-bahah | 6 |
-| `SA-12` | منطقة الجوف | Al-Jawf | sakaka | 7 |
-| `SA-14` | منطقة عسير | Asir | abha | 6 |
+| ID | Arabic | English | Capital | Postal† | Known-for (dish | style | pop 2022) |
+|---|---|---|---|---|---|
+| `SA-01` | الرياض | Riyadh | riyadh | 1 | Marqooq · Central Najdi · 8.59M (48.3% non-Saudi) |
+| `SA-02` | مكة المكرمة | Makkah | makkah | 2 | Saleeg · Hejazi Coast / Taif Highlands · 8.02M† (48.2%) |
+| `SA-03` | المدينة المنورة | Madinah | madinah | 4 | Madini rice · Inner Madinah / Madinah Rural · 2.14M (36.8%) |
+| `SA-04` | الشرقية | Eastern Province | dammam | 3 | Hasawi rice · Al-Ahsa / Al-Qatif / East Coast · 5.13M (42.4%) |
+| `SA-05` | القصيم | Al-Qassim | buraydah | 5 | Klija · Central Najdi‡ · 1.34M (26–33%‡) |
+| `SA-06` | حائل | Hail | hail | 5 | Kubaibat · Northern Najdi · 0.75M (~29%) |
+| `SA-07` | تبوك | Tabuk | tabuk | 4 | Sayadiyah · Tabuk Coast · 0.89M (~28%) |
+| `SA-08` | الحدود الشمالية | Northern Borders | arar | 7 | Mulaihiyah · Northern Najdi · 0.37M (~27%) |
+| `SA-09` | جازان | Jazan | jazan | 8 | Maghsh · Farasan / Tuhama Coast · 1.40M (~29%) |
+| `SA-10` | نجران | Najran | najran | 6 | Raqsh · Najran · 0.59M (33.3%) |
+| `SA-11` | الباحة | Al-Bahah | al-bahah | 6 | Muqanah · Sarawat Mountains · 0.34M (~26%) |
+| `SA-12` | الجوف | Al-Jawf | sakaka | 7 | Bakeelah · style not found · 0.60M (~26%) |
+| `SA-14` | عسير | Asir | abha | 6 | Haneeth · Aseer Escarpment / Abha Highlands · 2.02M (~29%) |
+
+† Postal first digit is an **unofficial** soft hint (unchanged). † Makkah 8.02M vs alt 7.77M — **conflict, needs GASTAT PDF check**. ‡ Al-Qassim split + Map label secondary bucket — **verify**.
```

Cities: append rows (keep `Region` as ISO ID):

```
| `khamis-mushait` | خميس مشيط | Khamis Mushait | `SA-14` |
| `sabya` | صبيا | Sabya | `SA-09` |
| `abu-arish` | أبو عريش | Abu Arish | `SA-09` |
| `samtah` | صامطة | Samtah | `SA-09` |
| `duba` | ضباء | Duba | `SA-07` |
| `umluj` | أملج | Umluj | `SA-07` |
| `tabarjal` | طبرجل | Tabarjal | `SA-12` |
```

## 7. `SKILL.md` — Defaults: advisor triggers + orientation disclaimer

Targets Default 7 (lines 19) and the `description` frontmatter (line 3). Keep SKILL.md under the existing posture ("Mark regulated facts **verify** … give orientation, not legal advice").

```diff
-description: Saudi Arabia (KSA) context and defaults. Use for any Saudi-facing task, including Arabic writing, copy, dialect or voice-over; marketing, sales or doing business in KSA; building Saudi websites and apps (RTL, riyal, Hijri, IDs, IBAN, plates), cloud hosting, data residency and AI providers; ZATCA, VAT, PDPL, Saudization, law, courts and official documents; ministries and government services; stocks and investing; quoting Quran or hadith; food delivery safety; Ramadan and holidays.
+description: Saudi Arabia (KSA) context and defaults. Use for any Saudi-facing task, including Arabic writing, copy, dialect or voice-over; marketing, sales or doing business in KSA — business advisor, financial advisor, revenue systems, Cairo-market GTM, fundraising and treasury; BNPL, payments and open banking; building Saudi websites and apps (RTL, riyal, Hijri, IDs, IBAN, plates), cloud hosting, data residency and AI providers; ZATCA, VAT, PDPL, Saudization, law, courts and official documents; ministries and government services; stocks and investing; quoting Quran or hadith; food delivery safety; Ramadan and holidays. Orientation only — not legal, tax or financial advice; route to a licensed adviser.
```

```diff
-7. Mark regulated facts **verify**: rates, fees, licences and data rules change, so give orientation, not legal advice, and name the official source. **Claim an Absher, Nafath, ZATCA or SPL integration only when shown**; otherwise write "designed against" or "tested against". On legal questions give legal information with citations and refer fact-specific advice to a licensed lawyer (`references/compliance/legal-system.md`).
+7. Mark regulated facts **verify**: rates, fees, licences and data rules change, so give orientation, not legal advice, and name the official source. This skill is orientation only — not legal, tax or financial advice. For business, fundraising, treasury, BNPL, capital-market or company-structure decisions, route the user to a licensed Saudi adviser (lawyer, accountant, SAMA/CMA-licensed firm) and say what you are not licensed to do. **Claim an Absher, Nafath, ZATCA or SPL integration only when shown**; otherwise write "designed against" or "tested against". On legal questions give legal information with citations and refer fact-specific advice to a licensed lawyer (`references/compliance/legal-system.md`).
```

Advisor routing note (insert under the routing table, new row):

```
| Business / financial advisor (GTM, revenue systems, fundraising, treasury, BNPL) | `references/business/marketing.md`, `references/business/sales-ecommerce.md`, `references/business/operations.md`, `references/sectors/fintech.md`, `references/sectors/capital-markets.md` — orientation only; licensed-adviser routing per Default 7 |
```

What this changes (no new files): trigger terms in `description` + Default 7 surface the advisor role; marketing / sales-ecommerce / operations / fintech / capital-markets already carry the GTM, revenue-system, treasury and BNPL facts (`marketing.md` calendar + Qitaf/loyalty; `sales-ecommerce.md` Logistics + Payment states + BNPL placement; `operations.md` Finance basics; `fintech.md` BNPL licence + saudization 50→75%; `capital-markets.md` orientation disclaimer). No giga-budget-as-demand, no stated-vs-measured conflation, no per-region Snap/TikTok shares — existing guards stay.

## 8. `CHANGELOG.md` — entry draft (insert at top, before `## 2026-11-13`)

```
## 2026-11-22

- **Regional enrichment (pending Codex review):** Regions tables in `references/core/country-primer.md` and `references/business/cultural-differences.md` gain Pop 2022 / Non-Saudi% / CAC 2024 dish / 19-style Map columns (GASTAT 2022 via GLMM, Saudipedia, MoC Map 16 Mar 2025); Makkah 7.77M vs 8.02M flagged as a conflict. CAC citations upgraded to Saudipedia; UNESCO totals dropped — ICH named element-by-element, WHS fixed at 8 (Hegra sandstone, never basalt; Rijal Alma'a Tentative 2015, not WHS; Thee Ain 2015). Dialects gain Eastern / Southern / Northern / Hadronic (Najran) orientation blocks with imitating banned beyond Jazani. `references/core/everyday-life.md` gains the 13-dish table; `references/sectors/tourism-hospitality.md` gains the 8-WHS table + per-region one-liners; `references/localization/fields/lists.md` gains the Known-for column and 7 cities. SKILL.md adds advisor triggers (business/financial advisor, revenue systems, Cairo-market GTM, fundraising, treasury, BNPL) + orientation-only disclaimer routing to a licensed adviser. Proposal: `research/reports/skill-edits-proposal-2026-11-22.md`; evidence: `research/reports/province-deep-research-2026-11-22.md`.
```

## Appendix — evidence anchors + unresolved labels (keep them)

- Anchors: Saudipedia province/dish pages; GASTAT Census 2022 via GLMM; UNESCO WHC + ICH Saudi pages; NCM/JMA climate; SPA/MoC Map launch. All cuts route through these; giga status, NEOM area, per-style PDFs stay **verify**.
- Keep UNVERIFIED: 2024 regional estimates; GASTAT حضر/ريف per region (World Bank 84.46% is national only); Hasawi/Baharna, Hail-only, Najran, AlUla/Elawi lexica; weddings/dress/coffee sequences; Qassim Central-vs-Northern Najdi label; Dumat Tentative scope.
- Sightline for the 9 Codex reviews: this proposal does not pre-empt their verdicts on dialect-culture, heritage, business-marketing, revenue-systems, social, writing-communication, podcasts-experts, sources, AI-agents/ChatGPT-ads. Apply only the rows that return PASS/Corrected.


