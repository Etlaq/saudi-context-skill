# Government directory

Names, domains, platforms and renames of Saudi ministries and authorities, initially dated 24 Oct 2026, with selected entries checked 25 Oct 2026 (see Sources for limits). Which authority regulates a topic: `sources.md`. Honorifics and letter formulae: `../language/dialects.md`. Laws and courts: `../compliance/legal-system.md`.

## Defaults

- On first mention, write the full Arabic name as the body's own site shows it, then the English name and the acronym: «وزارة التجارة» (Ministry of Commerce, MoC). Use the acronym after that. Where Arabic and English differ, the Arabic name controls.
- **In this skill "MoC" means the Ministry of Commerce** (mc.gov.sa). Write the Ministry of Culture in full (moc.gov.sa); the domains are easy to confuse.
- Don't put officeholders' names in fixed text. Write the post and "verify on SPA".
- A live legacy domain does not prove a current mandate: chi.gov.sa still loads although the Insurance Authority took over CHI's health-insurance mandate.
- A failed fetch from outside the Kingdom does not prove a site is down. Many Saudi sites geo-block or sit behind a WAF. Record the attempt and try another official page.
- **Do not state a "199" unified government call centre.** No fetched source confirms one, and DGA's homepage does not mention it. Give each body's own published contact instead.

## Decision guide

- Is this site official? It should sit on a `.gov.sa` domain or a platform domain listed below. A visible DGA registration number that links to raqmi.dga.gov.sa is a good sign (**inferred**); check the number on Raqmi.
- Is this the current name? Fetch the body's own site title. A redirect or a dead domain is the fastest evidence of a rename (citc → cst, gazt and customs → zatca, momrah → momah) (**inferred**).
- Two bodies, similar names or domains? Check "Easy to confuse" before writing.
- Officeholder or new ministry? Check SPA or Umm al-Qura. No source fetched here shows a ministry created or merged in 2025–26 (**inferred** from absence; search was unavailable).

## Core knowledge

Status codes below are from curl on 24 Oct 2026, from outside the Kingdom. "Blocked from abroad" means the connection failed, a WAF refused it or a challenge page appeared; it says nothing about availability inside KSA. Arabic names come from each site's own title unless marked (gk), meaning **general knowledge**.

### Ministries

| Ministry | Arabic | Domain | Platforms and notes |
|---|---|---|---|
| Interior | وزارة الداخلية | moi.gov.sa | Absher, Muqeem |
| Foreign Affairs | وزارة الخارجية | mofa.gov.sa | Attestation and Apostille: ratification.mofa.gov.sa; visas: ksavisa.sa |
| Justice | وزارة العدل | moj.gov.sa | Najiz, developers.najiz.sa, 1950 line; Taradhi |
| Commerce (MoC) | وزارة التجارة (gk) | mc.gov.sa (blocked from abroad) | Saudi Business Center, business.sa (blocked from abroad) |
| Finance | وزارة المالية (gk) | mof.gov.sa (404 bare, blocked www) | Etimad |
| Economy and Planning | وزارة الاقتصاد والتخطيط | mep.gov.sa | |
| Investment (MISA) | وزارة الاستثمار | misa.gov.sa | Investor registration; data on Wathq |
| Human Resources and Social Development (HRSD) | وزارة الموارد البشرية والتنمية الاجتماعية | hrsd.gov.sa | Qiwa, Mudad, Musaned |
| Health | وزارة الصحة | moh.gov.sa | Sehhaty |
| Education | وزارة التعليم | moe.gov.sa | Madrasati (blocked from abroad) |
| Media | وزارة الإعلام | media.gov.sa | Regulator is GAMR |
| Culture | وزارة الثقافة (gk) | moc.gov.sa (resolves; blocked from abroad) | Not Commerce |
| Tourism | وزارة السياحة | mt.gov.sa (WAF) | |
| Sport | وزارة الرياضة (gk) | mos.gov.sa (WAF; domain **inferred**) | sport.gov.sa has no DNS |
| Municipalities and Housing (MOMAH) | وزارة البلديات والإسكان | momah.gov.sa | Balady, Sakani (blocked from abroad) |
| Energy | وزارة الطاقة | moenergy.gov.sa | Not energy.gov.sa |
| Industry and Mineral Resources | وزارة الصناعة والثروة المعدنية | mim.gov.sa | |
| Environment, Water and Agriculture | وزارة البيئة والمياه والزراعة | mewa.gov.sa | |
| Transport and Logistic Services (MOTLS) | وزارة النقل والخدمات اللوجستية | mot.gov.sa | Its own title says "Logistics Services" |
| Communications and IT (MCIT) | وزارة الاتصالات وتقنية المعلومات (gk) | mcit.gov.sa (WAF) | |
| Hajj and Umrah | وزارة الحج والعمرة | haj.gov.sa | Nusuk |
| Islamic Affairs, Dawah and Guidance | وزارة الشؤون الإسلامية والدعوة والإرشاد | moia.gov.sa | |
| National Guard | وزارة الحرس الوطني | sang.gov.sa | Health affairs: mngha.med.sa |
| Defence | وزارة الدفاع | mod.gov.sa | |

The list of 24 portfolios follows Wikipedia (edited 14 Oct 2026; **secondary-only**). The official English names of Culture, Sport, Commerce and Finance could not be read from their own sites.

### Authorities and other bodies

| Body | Arabic | Domain | Scope, in brief |
|---|---|---|---|
| ZATCA | هيئة الزكاة والضريبة والجمارك | zatca.gov.sa | Tax, zakat, customs; Fatoora |
| CST | هيئة الاتصالات والفضاء والتقنية | cst.gov.sa | Telecom, cloud, platform authorisation |
| DGA | هيئة الحكومة الرقمية | dga.gov.sa | Government digital services; my.gov.sa, Raqmi |
| NCA | الهيئة الوطنية للأمن السيبراني | nca.gov.sa | Cybersecurity controls |
| SDAIA | الهيئة السعودية للبيانات والذكاء الاصطناعي | sdaia.gov.sa (WAF) | Personal data, AI; Tawakkalna |
| GAMR | الهيئة العامة لتنظيم الإعلام | gmedia.gov.sa | Media and advertising |
| SASO | الهيئة السعودية للمواصفات والمقاييس والجودة | saso.gov.sa | Product safety, standards; SABER |
| SAIP | الهيئة السعودية للملكية الفكرية | saip.gov.sa | Copyright, trademarks, patents |
| Nazaha | هيئة الرقابة ومكافحة الفساد | nazaha.gov.sa | Anti-corruption |
| CMA | هيئة السوق المالية | cma.org.sa | Capital markets |
| SAMA | البنك المركزي السعودي (gk) | sama.gov.sa (blocked from abroad) | Banking, payments |
| SFDA | الهيئة العامة للغذاء والدواء | sfda.gov.sa (WAF) | Food, drugs, cosmetics, devices |
| Insurance Authority | هيئة التأمين | ia.gov.sa | Insurance, including health |
| GOSI | المؤسسة العامة للتأمينات الاجتماعية | gosi.gov.sa | Social insurance |
| REGA | الهيئة العامة للعقار | rega.gov.sa (no title captured) | Real estate; Ejar, FAL (`../sectors/real-estate.md`) |
| Monsha'at | الهيئة العامة للمنشآت الصغيرة والمتوسطة | monshaat.gov.sa | SMEs |
| GASTAT | الهيئة العامة للإحصاء (gk) | stats.gov.sa | Statistics |
| Transport General Authority | الهيئة العامة للنقل | tga.gov.sa | Land and sea transport |
| GACA | الهيئة العامة للطيران المدني | gaca.gov.sa | Civil aviation |
| GAC | الهيئة العامة للمنافسة | gac.gov.sa (not confirmed) | Competition, mergers |
| SAFIU | الإدارة العامة للتحريات المالية | safiu.gov.sa (refused) | Financial intelligence |
| Public Prosecution | النيابة العامة | pp.gov.sa (not confirmed) | Prosecutions |
| Board of Grievances | ديوان المظالم | bog.gov.sa | Administrative judiciary |
| Supreme Judicial Council | المجلس الأعلى للقضاء (gk) | scj.gov.sa | General judiciary |
| Bureau of Experts | هيئة الخبراء بمجلس الوزراء | laws.boe.gov.sa (intermittent) | Law database |
| Umm al-Qura | جريدة أم القرى | uqn.gov.sa | Official gazette |
| SPL (Saudi Post) | البريد السعودي \| سبل | splonline.com.sa | National Address |
| Saudi Building Code Center | المركز السعودي لكود البناء | sbc.gov.sa | Building code, not business |
| NCAR | المركز الوطني للوثائق والمحفوظات | ncar.gov.sa | National archives |
| Royal Commissions | الهيئة الملكية للجبيل وينبع؛ لمدينة الرياض؛ لمحافظة العلا | rcjy.gov.sa, rcrc.gov.sa, rcu.gov.sa | Standalone bodies |
| Istitlaa | منصة استطلاع | istitlaa.ncc.gov.sa | Public consultation on drafts |
| APD | هيئة رعاية الأشخاص ذوي الإعاقة | apd.gov.sa | Authority for the Care of People with Disabilities; disability rights law (`../localization/digital-product-launch.md`) |
| Premium Residency Center | بوابة الإقامة المميزة | pr.gov.sa (JS only) | Premium Residency; sapr.gov.sa did not connect (`government-services.md`) |

Not confirmed live from abroad: gac.gov.sa, safiu.gov.sa, pp.gov.sa and cpa.org.sa (Consumer Protection Association). Founding dates for SDAIA, NCA, DGA, GAMR, Nazaha, SAIP and SASO were not sourced; treat any year you recall as general knowledge.

### Platforms

| Platform | Run by | Domain | Status, 24 Oct 2026 |
|---|---|---|---|
| Absher (Individuals, Business, Government) | MOI | absher.sa → www.absher.sa portal | Redirects |
| Nafath (النفاذ الوطني) | National single sign-on; site footer: developed and operated by SDAIA | www.iam.gov.sa ("National Single Sign-On") | Loads. Its contact page names the Nafath call centre, 8001221111, and Support@nic.gov.sa (fetched 25 Oct 2026). nafath.sa had no DNS and no official page endorses it |
| Najiz | MoJ | najiz.sa | Loads |
| Qiwa | HRSD | qiwa.sa | Loads |
| Mudad | HRSD | mudad.com.sa | Loads |
| Muqeem | MOI | muqeem.sa | Loads |
| Balady | MOMAH | balady.gov.sa | Loads; 940 municipal reports, 199040 Balady support (`government-services.md`) |
| Etimad | MoF | etimad.sa → login.etimad.sa | Redirects |
| Fatoora | ZATCA | fatoora.zatca.gov.sa | Loads |
| Wathq | Data from MoC, MoJ, SPL, GOSI, MISA (Thiqah logo) | developer.wathq.sa | Loads; wathq.sa root returned 400 |
| Ejar | REGA | ejar.sa | Blocked from abroad |
| Nusuk | Ministry of Hajj and Umrah | www.nusuk.sa | Loads; bare nusuk.sa returned 406 |
| my.gov.sa (National Portal) | DGA | my.gov.sa | Blocked from abroad |
| Tawakkalna | SDAIA | ta.sdaia.gov.sa | Loads; tawakkalna.gov.sa has no DNS |
| Real Estate Registry | Licensed by REGA | rer.sa | Loads |
| Sehhaty | MOH | sehhaty.sa | Loads |

What each platform is for in HR and company workflows: `../business/operations.md`; for individuals (Absher, traffic, Sehhaty, social support): `government-services.md`. Integration claims follow `../../SKILL.md` default 7.

### Renames and mergers

Dates are **secondary-only** (Wikipedia, Argaam) unless an official source is cited.

- 1 Jun 2018: the Ministry of Culture and Information split into Culture and Media (flagged citation-needed on Wikipedia).
- 30 Aug 2019: Industry and Mineral Resources split from Energy.
- 25 Feb 2020: SAGIA became the Ministry of Investment (MISA); the SCTH became the Ministry of Tourism; Sport became a ministry.
- Civil Service merged into HRSD: HRSD's 2020 report dates the merger to 25 Feb 2020. Its current history page instead prints "1441H (2021)" for Royal Order A/455, and secondary accounts had conflicting dates. Both HRSD sources are official; the exact decree date remains **unverified** pending the gazetted order. mcs.gov.sa has no DNS.
- 24 Jan 2021: Housing merged into MOMRA, giving MOMRAH; renamed the Ministry of Municipalities and Housing (MOMAH) on 21 Jul 2024 (Umm al-Qura; order number **unverified**). momrah.gov.sa and momra.gov.sa have no DNS. MOMAH did not come from a 2025 merger.
- 29 Jun 2021: Transport renamed Transport and Logistic Services.
- GAZT and Customs became ZATCA; gazt.gov.sa and customs.gov.sa have no DNS.
- CITC became CST; citc.gov.sa redirects to cst.gov.sa.
- Mar 2024: the Insurance Authority took over CHI's health-insurance mandate (`sources.md`).
- yesser.gov.sa has no DNS.
- 2026: official publications confirm an Investment appointment on 12 Feb (SPA) and an Industry appointment on 11 Jul, the latter held with Energy under Royal Order A/19 of 26/1/1448H (Umm al-Qura). These are appointments, not evidence of a ministry merger. Current holders: **verify** on SPA.

### Easy to confuse

| Looks like | Actually |
|---|---|
| mc.gov.sa vs moc.gov.sa | Commerce vs Culture |
| moenergy.gov.sa vs energy.gov.sa | Ministry of Energy vs KA-CARE (King Abdullah City for Atomic and Renewable Energy) |
| business.sa vs sbc.gov.sa | Saudi Business Center vs Saudi Building Code Center |
| nafath.sa vs iam.gov.sa | Not an official domain vs Nafath's official site |
| chi.gov.sa | Still live; the mandate moved to the Insurance Authority |
| Supreme Court vs High Administrative Court | Two apex courts, general and administrative |

### Names and citation

Arabic name patterns on official sites: «وزارة …» for ministries; «هيئة …» or «الهيئة العامة لـ…» for authorities; «الهيئة السعودية لـ…» (SASO, SAIP); «الهيئة الوطنية لـ…» (NCA); «المؤسسة العامة لـ…» (GOSI); «المركز الوطني لـ…» (NCAR); «الهيئة الملكية لـ…» (Royal Commissions); «ديوان …» (Board of Grievances). English forms vary even on the bodies' own sites, as with MOT's "Logistics" against the common "Logistic", so quote the English as the site gives it and let the Arabic decide. No official style guide for English entity names was found.

## Check before delivering

- [ ] Each entity appears once in full Arabic with its English name and acronym; later mentions use the acronym.
- [ ] "MoC" is only ever Commerce; Culture is written in full; domains mc.gov.sa and moc.gov.sa not swapped.
- [ ] No 199 call centre is stated; contacts come from the body's own page.
- [ ] Officeholders are marked "verify on SPA", never fixed.
- [ ] Domains come from this file or a fresh check; a legacy or unreachable domain is not treated as proof either way.
- [ ] Nafath links point to iam.gov.sa, never nafath.sa.

## Sources

Re-check names, domains and platforms against each body's own site, SPA and Umm al-Qura. Curl results from outside the Kingdom do not show availability inside it.

- Official sites (titles fetched 24 Oct 2026): https://mofa.gov.sa/ ; https://moj.gov.sa/ ; https://momah.gov.sa/ ; https://moenergy.gov.sa/ ; https://energy.gov.sa/ ; https://mot.gov.sa/ ; https://zatca.gov.sa/ ; https://cma.org.sa/ ; https://nca.gov.sa/ ; https://dga.gov.sa/en ; https://cst.gov.sa/ ; https://gmedia.gov.sa/ ; https://saso.gov.sa/ ; https://saip.gov.sa/ ; https://gosi.gov.sa/ ; https://ia.gov.sa/ ; https://stats.gov.sa/ ; https://nazaha.gov.sa/ ; https://monshaat.gov.sa/ ; https://tga.gov.sa/ ; https://gaca.gov.sa/ ; https://bog.gov.sa/ ; https://ncar.gov.sa/ ; https://www.rcjy.gov.sa/ ; https://www.rcrc.gov.sa/ ; https://rcu.gov.sa/ ; https://splonline.com.sa/ ; https://www.uqn.gov.sa/ ; https://www.sbc.gov.sa/ ; https://www.chi.gov.sa/
- Platforms: https://absher.sa ; https://www.iam.gov.sa (contact: https://www.iam.gov.sa/contact.html) ; https://najiz.sa/applications/landing ; https://qiwa.sa ; https://mudad.com.sa ; https://muqeem.sa ; https://balady.gov.sa ; https://etimad.sa ; https://fatoora.zatca.gov.sa ; https://developer.wathq.sa ; https://www.nusuk.sa ; https://my.gov.sa ; https://ta.sdaia.gov.sa ; https://www.rer.sa ; https://ratification.mofa.gov.sa ; https://istitlaa.ncc.gov.sa/en/Pages/default.aspx
- Renames (**secondary-only**): Argaam, Housing merger https://www.argaam.com/en/article/articledetail/id/1437954 ; Argaam, MOMAH rename https://www.argaam.com/en/article/articledetail/id/1742111 ; Wikipedia, Council of Ministers https://en.wikipedia.org/wiki/Council_of_Ministers_of_Saudi_Arabia ; MISA https://en.wikipedia.org/wiki/Ministry_of_Investment_(Saudi_Arabia) ; MIM https://en.wikipedia.org/wiki/Ministry_of_Industry_and_Mineral_Resources_(Saudi_Arabia) ; MOTLS https://en.wikipedia.org/wiki/Ministry_of_Transport_and_Logistic_Services ; HRSD https://en.wikipedia.org/wiki/Ministry_of_Human_Resources_and_Social_Development ; Media https://en.wikipedia.org/wiki/Ministry_of_Media_(Saudi_Arabia) ; Tourism https://en.wikipedia.org/wiki/Ministry_of_Tourism_(Saudi_Arabia)
- Official rename and appointment checks (25 Oct 2026): MOMAH, https://www.uqn.gov.sa/details?p=25278 ; 12 Feb 2026 appointments, https://spa.gov.sa/en/N2511150 ; 11 Jul 2026 Industry appointment, https://www.uqn.gov.sa/news/4001364
- HRSD merger sources conflict: 2020 report, https://www.hrsd.gov.sa/sites/default/files/2020-05/12052020.pdf ; current history, https://www.hrsd.gov.sa/ministry/about-ministry/about-us
- Unverified: the 199 call centre; order number for the 2024 MOMAH rename; the gazetted date of the HRSD merger; whether any ministry was created in 2025–26; founding dates of the authorities. Full record: `research/reports/Saudi legal system and business law.md`.
