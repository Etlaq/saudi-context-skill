# Vision 2030 attribution audit, 2026-11-26

Scope: `skills/saudi-context/SKILL.md` and `references/` (not `citations/`). Repo files only were edited: this note. Line numbers are from the working tree on 2026-11-26.

## Evidence labels used

- **repo**: wording and citations already in the guide, not re-fetched.
- **web-secondary**: `search_web` summary on 2026-11-26. It cited vision2030.gov.sa, MISA, Saudipedia and vendor blogs but returned redirect URLs, so it is **secondary-only** and I could not confirm what each page said.
- **blocked**: `https://www.vision2030.gov.sa/en/explore/programs` and `/explore/projects` returned HTTP 403 to curl on 2026-11-26. No bypass attempted. Official programme and KPI pages are **unchecked** in this audit.

## Counts

- Table rows: 36 (some rows group adjacent lines).
- Keep: 12. Reword: 19. Cut: 4 (lines 81, 92, 94, 107 of `vision-2030.md`).
- Official programme and KPI pages could not be fetched (403), so keep rows rest on repo evidence.

## Main wrong or loose attributions

1. `vision-2030.md` places non-VRP items under a Vision heading: Riyadh Season, Roshn League sponsorship, Al-Hilal ownership, Savvy, Ma'aden, HUMAIN, Ceer/Lucid, the AFC Asian Cup, the 2034 World Cup and Expo 2030. They come from PIF, a ministry, SAFF/AFC, FIFA, BIE or a company, not from a VRP. Only the PIF-owned ones tie to the PIF Program, and only loosely (web-secondary).
2. Line 3 calls the whole plan "the national transformation plan". National Transformation Program (NTP) is one VRP, so the label confuses the two.
3. `sales-ecommerce.md:84,124` and `marketing.md:141` present a Vision section or "alignment" as a normal proposal or marketing component. The documented procurement criteria are local content (LCGPA mechanisms, mandatory list, price preference) and Saudization. I found no documented rule that a tender scores Vision alignment (web-secondary: it describes local content weighting, not Vision scoring). Alignment is a buyer-specific expectation.
4. `tourism-hospitality.md:63` calls NEOM, Red Sea and AMAALA "Vision 2030 projects". They are PIF companies, so describe them by owner and status.
5. `vision-2030.md:92` quotes Ma'aden's "third pillar of the economy" slogan as fact-adjacent colour. It is a company self-description.
6. Line 97: the 50% renewable target is a Ministry of Energy/SPA target (repo). I found no VRP KPI for it.
7. Line 94: Ceer, Lucid and Foxconn ownership is **inferred** from logos. That is weak support for a Vision-linked claim.
8. Line 62: "new-sector champions" is promotional.

## Documented Vision-linked items (keep)

| Item | Evidence |
|---|---|
| Nine VRPs in the 2025 annual report, with Arabic names | repo (Annual Report 2025, MISA); web-secondary lists eleven, including the concluded Fiscal Sustainability and Privatization programmes, which matches line 49 |
| Fiscal Sustainability and Privatization programmes concluded | repo (annual report, SPA) |
| Headline KPIs: homeownership, female labour-force participation, private-sector GDP share, Umrah pilgrims, life expectancy | repo (annual report); **verify** against programme pages (blocked) |
| 93% and 90% progress headline, with the caveat | repo (CEDA, SPA) |
| Launch 25 Apr 2016; three pillar names | repo (booklet, Saudipedia) |
| CEDA role; 2017 VRP specification; 2021 restructure | repo (Saudipedia, **secondary-only**) |
| Military localisation aim (GAMI): ">50% by 2030" | repo (GAMI site). The aim is documented in the original Vision text per my recollection, **unchecked** |
| PIF Program covers giga-projects | repo, web-secondary |

## Findings table

| file:line | current wording | action | proposed wording |
|---|---|---|---|
| `references/business/vision-2030.md:3` | "How the national transformation plan is structured, and how to use it accurately in proposals, market sizing, B2G pitches and content." | reword | "Vision 2030 programmes, official KPIs and giga-project status, for proposals, market sizing and B2G pitches. The National Transformation Program is one of the programmes." |
| `vision-2030.md:9` | Default 1: "Tie a pitch to a named programme and a named KPI, never to 'Vision 2030' in general..." | reword | "When a deliverable claims alignment, name the programme and KPI as published on vision2030.gov.sa. If you can't confirm one, state the contribution in your own measurable terms." (positive form, no prohibition) |
| `vision-2030.md:20` | "B2G proposal section «المواءمة مع رؤية المملكة 2030»" row, as a standard section | reword | "Alignment section, only when the RFP or buyer asks for one" and keep the one-or-two programmes row. Local content and Saudization are the documented criteria: `references/business/sales-ecommerce.md`. |
| `vision-2030.md:23` | Content row: «نساهم في تحقيق رؤية 2030» as the bad example | keep | Keep. It is a specificity example. |
| `vision-2030.md:72` | "main investor in the giga-projects and in new-sector champions" | reword | "main investor in the giga-projects and in PIF portfolio companies" |
| `vision-2030.md:78` | Red Sea, AMAALA: "Red Sea Global (PIF) tourism destinations" | keep | Keep. Ownership, not a Vision claim. |
| `vision-2030.md:81` | ROSHN: "Also the title sponsor of the Roshn Saudi League" | cut | Cut the sponsorship sentence. It is a naming fact, already in line 90 and `marketing.md`. |
| `vision-2030.md:87` | Heading "### Emerging sectors" | reword | "### Other PIF-backed and sector items (not VRPs)" |
| `vision-2030.md:89` | "Tourism" pointer | keep | Keep. |
| `vision-2030.md:90` | Entertainment and sport: club stakes, Ministry of Sport offering, league naming | reword | Move to `references/business/marketing.md` or `tourism-hospitality.md` and leave: "Football club ownership and league naming: `references/business/marketing.md`." Club-ownership facts are not Vision KPIs. |
| `vision-2030.md:91` | Gaming and esports: Savvy Games Group backed by PIF | reword | "Savvy Games Group (PIF-owned) operates gaming investments: savvygames.com" with no sector framing, or move to marketing. |
| `vision-2030.md:92` | Mining: "calls mining 'the third pillar of the economy'" | cut | Cut the slogan. Keep: "Ma'aden: PIF holds 63.78% (statements at 31 Mar 2026, **secondary-only**). Future Minerals Forum 2027: 12–14 Jan 2027 (**verify**)." |
| `vision-2030.md:93` | AI and data centres: HUMAIN, Aramco term sheet, ALLaM, HUMAIN Chat | reword | Move product detail to `references/localization/cloud-and-ai-providers.md` or `speech-technology.md`. Keep one line: "HUMAIN is PIF-owned (PIF, 12 May 2025). SDAIA is the data and AI authority." |
| `vision-2030.md:94` | EVs: Ceer, Lucid, "joint venture **inferred**" | cut | Cut Ceer. Keep only Lucid's KAEC assembly status if the guide needs it (Lucid is a PIF-majority company), with the owner's source. |
| `vision-2030.md:95` | Defence localisation, GAMI | keep | Keep. Attribute it to GAMI and reference the original Vision text once verified. |
| `vision-2030.md:96` | Logistics: National Transport and Logistics Strategy "targets 10% of GDP" | reword | "The National Transport and Logistics Strategy (Ministry of Transport and Logistic Services) carries its own targets; cite the strategy owner. NIDLP is the related VRP." (**verify** against the ministry page) |
| `vision-2030.md:97` | Renewables and hydrogen: "50% renewable... by 2030" | reword | "Ministry of Energy / SPA target: 50% renewable electricity by 2030 (**verify**). It is not a VRP KPI." |
| `vision-2030.md:99-103` | "### Mega events": AFC Asian Cup, World Cup 2034, Expo 2030 | reword | Rename "### Mega events (organiser-owned)". State each owner: SAFF/AFC, FIFA, BIE/Expo 2030 Riyadh Company. Drop any Vision framing. |
| `vision-2030.md:107` | "Do not open Arabic paragraphs with «انطلاقًا من رؤية المملكة 2030»" | cut | Cut. The Weak/Better pair on lines 109-110 already shows the fix, and `arabic-slop.md` owns slogan openers. |
| `vision-2030.md:109` | Weak: «يتماشى مشروعنا مع رؤية 2030 ويدعم التحول الوطني.» | keep | Keep as the weak example. Say "التحول الوطني" is also the name of a VRP, so don't use it as a generic phrase. |
| `references/business/sales-ecommerce.md:84` | "concrete Vision 2030, local content and Saudization sections (programmes, KPIs, local jobs...)" | reword | "local content and Saudization sections as the RFP requires (LCGPA mechanisms, local jobs, local spend); a Vision-alignment section only if the buyer asks (`references/business/vision-2030.md`)" |
| `sales-ecommerce.md:124` | Template item "7. المواءمة مع رؤية المملكة 2030" | reword | "7. (Optional, if the RFP asks) المواءمة مع رؤية المملكة 2030: programme and KPI" |
| `sales-ecommerce.md:92,99` | PIF buys through own portals; Vision targets are policy context | keep | Keep. Both match repo sources. |
| `references/business/marketing.md:141` | "Vision 2030: align through specific contributions (jobs, local sourcing, tourism, quality of life)." | reword | "Official Vision, PIF or project logos need the owner's permission. Claims about jobs or local sourcing: state the fact and the date. Programme and KPI wording: `references/business/vision-2030.md`." |
| `marketing.md:107` | LinkedIn account lists "giga-project and PIF portfolio companies" | keep | Keep. It names an audience. |
| `references/sectors/tourism-hospitality.md:63` | "For NEOM, The Red Sea, AMAALA and other Vision 2030 projects, distinguish..." | reword | "For NEOM, The Red Sea, AMAALA and other PIF-backed destinations, distinguish an announcement, a phased opening and a currently bookable service." |
| `references/business/business-culture.md:77` | "Some giga-projects have been scaled back or delayed; check current status" | keep | Keep. It is factual. |
| `references/business/best-practices.md:59` | "PIF and giga-project companies use their own supplier portals" | keep | Keep. |
| `references/examples/b2g-letter.md:14` | "Vision 2030 alignment names a real programme and KPI or is left out." | reword | "Add a programme and KPI line only when the entity's strategy or the request calls for it, and take both from the programme page." |
| `b2g-letter.md:42` | Template line «مستهدف [...] ضمن [اسم البرنامج المعني من برامج تحقيق رؤية المملكة 2030]» | reword | Mark the line as optional in the template: "(اختياري)". |
| `references/core/country-primer.md:43` | "2016, 25 Apr \| Vision 2030 launched" | keep | History anchor, official booklet. |
| `references/language/glossary.md:154` | «همة حتى القمة» "A past identity, not an evergreen or Vision 2030 slogan" | reword | "A past identity (2019, 2020), not an evergreen slogan." The slogan was a National Day identity, so the Vision mention adds nothing. |
| `skills/saudi-context/SKILL.md:70` | "Vision 2030 ... for announced targets and dated project status" | reword | "Vision Realization Programmes with official KPIs, and PIF giga-project status" |
| `references/localization/arabic-design.md:176` | "Studio and giga-project identities (Diriyah, NEOM, Ithra...)" | keep | Keep. Design context, not an attribution. |
| `references/sectors/fintech.md:35`, `fields/business-and-money.md:52` | "Vision Bank" | keep | Not a Vision 2030 mention. Digital bank name. |
| `references/sectors/food-delivery-safety.md:11,134` | "double vision" | keep | Not relevant (medical). |

## Items often attributed to Vision that are not official

- Culture, consumer habits and "modernisation" stories (web-secondary and no repo claim of official status). The guide currently has none of these as claims. Keep it that way: none of them is a VRP target.
- Football league sponsorship, club ownership and esports event hosting: owner announcements, not KPIs.
- Single-company claims (Ma'aden slogan, Ceer, Lucid plant capacity).
- Expo 2030 and World Cup 2034 hosting: awarded by BIE and FIFA. Tying them to Vision is the organisers' and government's framing, not a programme KPI.
- Renewables, logistics and tourism strategies: own owners and targets.

## How Vision alignment works in practice

- Procurement scoring I could document is local content: the LCGPA mandatory list, the price preference and a targeted local content weighting (web-secondary, vendor and law-firm summaries; the exact percentages need LCGPA or Etimad primary sources, **unchecked**). Vision alignment is not a scored criterion in anything I found.
- Entities such as PIF companies use their own supplier portals (repo: `sales-ecommerce.md:92`).
- A tender or buyer may still ask for alignment; follow its template (repo: `sales-ecommerce.md`).

## Review of `vision-2030.md` for accuracy and voice

- Strong: dated status, caveats on KPIs and the 93% headline, an explicit rule to cite the strategy owner.
- Weak: scope creep (above), promotional phrasing (lines 62, 92), unlabelled ownership by inference (lines 83, 94), and prohibition-style defaults (lines 9, 107).
- Open: the 2025 report's nine-programme list and KPI figures were not re-fetched here because the official site returned 403. A follow-up should check them against a saved copy of the annual report.
- Citation file `references/citations/business/vision-2030.md` needs matching edits after any change to the guide. Other guides' citation files may need updates for the lines above. AGENTS.md also requires a changelog entry and a recorded scenario result when guidance changes.
