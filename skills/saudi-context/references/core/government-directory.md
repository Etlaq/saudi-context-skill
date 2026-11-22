# Government directory

Saudi ministries, authorities and platforms, dated 24 Oct 2026. Regulatory mandates: `references/core/sources.md`. Honorifics and letter formulae: `references/language/dialects.md`. Laws and courts: `references/compliance/legal-system.md`.

## Defaults

- First mention: use the body's official Arabic name, English name and acronym: «وزارة التجارة» (Ministry of Commerce, MoC). Then use the acronym. Arabic controls where names differ.
- "MoC" means the Ministry of Commerce (mc.gov.sa). Write the Ministry of Culture in full (moc.gov.sa); check the domain.
- Don't put officeholders' names in fixed text. Write the post and "**verify** on SPA".
- Check legacy domains against current mandates: chi.gov.sa still loads although the Insurance Authority took over CHI's health-insurance mandate.
- For failed fetches, follow `references/core/sources.md`: record the attempt and try another official page. Geo-blocks and WAFs can block access from abroad.
- No fetched source confirms a "199" unified government call centre; DGA's homepage does not mention it. Use each body's published contact.

## Decision guide

- Check official status: use a `.gov.sa` domain or a platform domain listed below. Check visible DGA registration numbers linking to raqmi.dga.gov.sa on Raqmi (**inferred**).
- Check the current name in the body's site title. Redirects or dead domains can indicate renames (citc → cst, gazt and customs → zatca, momrah → momah) (**inferred**).
- For similar names or domains, check "Easy to confuse" before writing.
- Officeholder or new ministry? Check SPA or Umm al-Qura. No fetched source showed a ministry created or merged in 2025–26 (**inferred** from absence; search unavailable).

## Core knowledge

Arabic names use site titles unless marked (gk), meaning **general knowledge**. Fetch results from abroad, which don't show availability inside KSA: [source-access-log-D](https://github.com/Etlaq/saudi-context-skill/blob/main/research/reports/source-access-log-D.md).

### Ministries

| Ministry | Arabic | Domain | Platforms and notes |
|---|---|---|---|
| Interior | وزارة الداخلية | moi.gov.sa | Absher, Muqeem |
| Foreign Affairs | وزارة الخارجية | mofa.gov.sa | Attestation and Apostille: ratification.mofa.gov.sa; visas: ksavisa.sa (application service at services.ksavisa.sa, per its user manual checked 26 Oct 2026; **verify**) |
| Justice | وزارة العدل | moj.gov.sa | Najiz, developers.najiz.sa, 1950 line; Taradhi |
| Commerce (MoC) | وزارة التجارة (gk) | mc.gov.sa | Saudi Business Center, business.sa |
| Finance | وزارة المالية (gk) | mof.gov.sa | Etimad |
| Economy and Planning | وزارة الاقتصاد والتخطيط | mep.gov.sa | |
| Investment (MISA) | وزارة الاستثمار | misa.gov.sa | Investor registration; data on Wathq |
| Human Resources and Social Development (HRSD) | وزارة الموارد البشرية والتنمية الاجتماعية | hrsd.gov.sa | Qiwa, Mudad, Musaned |
| Health | وزارة الصحة | moh.gov.sa | Sehhaty |
| Education | وزارة التعليم | moe.gov.sa | Madrasati |
| Media | وزارة الإعلام | media.gov.sa | Regulator is GAMR |
| Culture | وزارة الثقافة (gk) | moc.gov.sa | Not Commerce |
| Tourism | وزارة السياحة | mt.gov.sa | |
| Sport | وزارة الرياضة (gk) | mos.gov.sa (domain **inferred**) | sport.gov.sa has no DNS |
| Municipalities and Housing (MOMAH) | وزارة البلديات والإسكان | momah.gov.sa | Balady, Sakani |
| Energy | وزارة الطاقة | moenergy.gov.sa | Not energy.gov.sa |
| Industry and Mineral Resources | وزارة الصناعة والثروة المعدنية | mim.gov.sa | |
| Environment, Water and Agriculture | وزارة البيئة والمياه والزراعة | mewa.gov.sa | |
| Transport and Logistic Services (MOTLS) | وزارة النقل والخدمات اللوجستية | mot.gov.sa | Its own title says "Logistics Services" |
| Communications and IT (MCIT) | وزارة الاتصالات وتقنية المعلومات (gk) | mcit.gov.sa | |
| Hajj and Umrah | وزارة الحج والعمرة | haj.gov.sa | Nusuk |
| Islamic Affairs, Dawah and Guidance | وزارة الشؤون الإسلامية والدعوة والإرشاد | moia.gov.sa | |
| National Guard | وزارة الحرس الوطني | sang.gov.sa | Health affairs: mngha.med.sa |
| Defence | وزارة الدفاع | mod.gov.sa | |

The 24 portfolios follow Wikipedia (edited 14 Oct 2026; **secondary-only**). English names for Culture, Sport, Commerce and Finance are not from their sites.

### Authorities and other bodies

| Body | Arabic | Domain | Scope, in brief |
|---|---|---|---|
| ZATCA | هيئة الزكاة والضريبة والجمارك | zatca.gov.sa | Tax, zakat, customs; Fatoora |
| CST | هيئة الاتصالات والفضاء والتقنية | cst.gov.sa | Telecom, cloud, platform authorisation |
| DGA | هيئة الحكومة الرقمية | dga.gov.sa | Government digital services; my.gov.sa, Raqmi |
| NCA | الهيئة الوطنية للأمن السيبراني | nca.gov.sa | Cybersecurity controls |
| SDAIA | الهيئة السعودية للبيانات والذكاء الاصطناعي | sdaia.gov.sa | Personal data, AI; Tawakkalna |
| GAMR | الهيئة العامة لتنظيم الإعلام | gmedia.gov.sa | Media and advertising |
| SASO | الهيئة السعودية للمواصفات والمقاييس والجودة | saso.gov.sa | Product safety, standards; SABER |
| SAIP | الهيئة السعودية للملكية الفكرية | saip.gov.sa | Copyright, trademarks, patents |
| Nazaha | هيئة الرقابة ومكافحة الفساد | nazaha.gov.sa | Anti-corruption |
| CMA | هيئة السوق المالية | cma.gov.sa (cma.org.sa redirects; staff email still @cma.org.sa) | Capital markets |
| SAMA | البنك المركزي السعودي (gk) | sama.gov.sa | Banking, payments |
| SFDA | الهيئة العامة للغذاء والدواء | sfda.gov.sa | Food, drugs, cosmetics, devices |
| Insurance Authority | هيئة التأمين | ia.gov.sa | Insurance, including health |
| GOSI | المؤسسة العامة للتأمينات الاجتماعية | gosi.gov.sa | Social insurance |
| REGA | الهيئة العامة للعقار | rega.gov.sa | Real estate; Ejar, FAL (`references/sectors/real-estate.md`) |
| Monsha'at | الهيئة العامة للمنشآت الصغيرة والمتوسطة | monshaat.gov.sa | SMEs |
| GASTAT | الهيئة العامة للإحصاء (gk) | stats.gov.sa | Statistics |
| Transport General Authority | الهيئة العامة للنقل | tga.gov.sa | Land and sea transport |
| GACA | الهيئة العامة للطيران المدني | gaca.gov.sa | Civil aviation |
| GAC | الهيئة العامة للمنافسة | gac.gov.sa (not confirmed) | Competition, mergers |
| SAFIU | الإدارة العامة للتحريات المالية | safiu.gov.sa (not confirmed) | Financial intelligence |
| Public Prosecution | النيابة العامة | pp.gov.sa (not confirmed) | Prosecutions |
| Board of Grievances | ديوان المظالم | bog.gov.sa | Administrative judiciary |
| Supreme Judicial Council | المجلس الأعلى للقضاء (gk) | scj.gov.sa | General judiciary |
| Bureau of Experts | هيئة الخبراء بمجلس الوزراء | laws.boe.gov.sa | Law database |
| Umm al-Qura | جريدة أم القرى | uqn.gov.sa | Official gazette |
| SPL (Saudi Post) | البريد السعودي \| سبل | splonline.com.sa | National Address |
| Saudi Building Code Center | المركز السعودي لكود البناء | sbc.gov.sa | Building code, not business |
| NCAR | المركز الوطني للوثائق والمحفوظات | ncar.gov.sa | National archives |
| Royal Commissions | الهيئة الملكية للجبيل وينبع؛ لمدينة الرياض؛ لمحافظة العلا | rcjy.gov.sa, rcrc.gov.sa, rcu.gov.sa | Standalone bodies |
| Istitlaa | منصة استطلاع | istitlaa.ncc.gov.sa | Public consultation on drafts |
| APD | هيئة رعاية الأشخاص ذوي الإعاقة | apd.gov.sa | Authority for the Care of People with Disabilities; disability rights law (`references/localization/digital-product-launch.md`) |
| Premium Residency Center | بوابة الإقامة المميزة | pr.gov.sa | Premium Residency; not sapr.gov.sa (`references/core/government-services.md`) |

### Platforms

| Platform | Run by | Domain | Notes |
|---|---|---|---|
| Absher (Individuals, Business, Government) | MOI | absher.sa → www.absher.sa portal | |
| Nafath (النفاذ الوطني) | National single sign-on; site footer: developed and operated by SDAIA | www.iam.gov.sa ("National Single Sign-On") | Contact page names the Nafath call centre, 8001221111, and Support@nic.gov.sa. Not nafath.sa: no official page endorses it |
| Najiz | MoJ | najiz.sa | |
| Qiwa | HRSD | qiwa.sa | |
| Mudad | HRSD | mudad.com.sa | |
| Muqeem | MOI | muqeem.sa | |
| Balady | MOMAH | balady.gov.sa | 940 municipal reports, 199040 Balady support (`references/core/government-services.md`) |
| Etimad | MoF | etimad.sa → login.etimad.sa | |
| Fatoora | ZATCA | fatoora.zatca.gov.sa | |
| Wathq | Data from MoC, MoJ, SPL, GOSI, MISA (Thiqah logo) | developer.wathq.sa | |
| Ejar | REGA | ejar.sa | |
| Nusuk | Ministry of Hajj and Umrah | www.nusuk.sa | Use the www host |
| my.gov.sa (National Portal) | DGA | my.gov.sa | |
| Tawakkalna | SDAIA | ta.sdaia.gov.sa | Not tawakkalna.gov.sa (no DNS) |
| Real Estate Registry | Licensed by REGA | rer.sa | |
| Sehhaty | MOH | sehhaty.sa | |

HR and company workflows: `references/business/operations.md`; for individuals (Absher, traffic, Sehhaty, social support): `references/core/government-services.md`. Integration claims follow `SKILL.md` default 7.

### Renames and mergers

Dates are **secondary-only** (Wikipedia, Argaam) unless an official source is cited.

- 1 Jun 2018: the Ministry of Culture and Information split into Culture and Media (flagged citation-needed on Wikipedia).
- 30 Aug 2019: Industry and Mineral Resources split from Energy.
- 25 Feb 2020: SAGIA became the Ministry of Investment (MISA); the SCTH became the Ministry of Tourism; Sport became a ministry.
- Civil Service merged into HRSD: HRSD's 2020 report says 25 Feb 2020; its current history page says "1441H (2021)" for Royal Order A/455. Secondary dates also conflict. Both sources are official; the decree date remains **unverified** pending the gazetted order. mcs.gov.sa has no DNS.
- 24 Jan 2021: Housing merged into MOMRA, giving MOMRAH; renamed the Ministry of Municipalities and Housing (MOMAH) on 21 Jul 2024 (Umm al-Qura; order number **unverified**). momrah.gov.sa and momra.gov.sa have no DNS. MOMAH did not come from a 2025 merger.
- 29 Jun 2021: Transport renamed Transport and Logistic Services.
- GAZT and Customs became ZATCA; gazt.gov.sa and customs.gov.sa have no DNS.
- CITC became CST; citc.gov.sa redirects to cst.gov.sa.
- Mar 2024: the Insurance Authority took over CHI's health-insurance mandate (`references/core/sources.md`).
- yesser.gov.sa has no DNS.
- 2026: official publications confirm an Investment appointment on 12 Feb (SPA) and an Industry appointment on 11 Jul, the latter held with Energy under Royal Order A/19 of 26/1/1448H (Umm al-Qura). These appointments do not establish a ministry merger. Current holders: **verify** on SPA.

### Easy to confuse

| Looks like | Actually |
|---|---|
| mc.gov.sa vs moc.gov.sa | Commerce vs Culture |
| moenergy.gov.sa vs energy.gov.sa | Ministry of Energy vs KA-CARE (King Abdullah City for Atomic and Renewable Energy) |
| business.sa vs sbc.gov.sa | Saudi Business Center vs Saudi Building Code Center |
| nafath.sa vs iam.gov.sa | Not documented as official (**unverified**) vs Nafath's official site |
| chi.gov.sa | Still live; the mandate moved to the Insurance Authority |
| Supreme Court vs High Administrative Court | Two apex courts, general and administrative |

### Names and citation

Official Arabic name patterns: «وزارة …» for ministries; «هيئة …» or «الهيئة العامة لـ…» for authorities; «الهيئة السعودية لـ…» (SASO, SAIP); «الهيئة الوطنية لـ…» (NCA); «المؤسسة العامة لـ…» (GOSI); «المركز الوطني لـ…» (NCAR); «الهيئة الملكية لـ…» (Royal Commissions); «ديوان …» (Board of Grievances). English names vary even on official sites: MOT uses "Logistics", commonly "Logistic". Quote the site's English; Arabic controls. No official English naming guide was found.

## Check before delivering

- [ ] Entities introduced per Defaults; "MoC" only ever Commerce, mc.gov.sa and moc.gov.sa not swapped.
- [ ] No 199 call centre; contacts come from the body's own page; officeholders marked "**verify** on SPA".
- [ ] Domains come from this file or a fresh check; a legacy or unreachable domain is not treated as proof either way.
- [ ] Nafath links point to iam.gov.sa, never nafath.sa.

## Sources

[Sources for this guide](../citations/core/government-directory.md)
