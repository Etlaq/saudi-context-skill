# Saudi ministries, authorities and official/legal documents (as of 24 October 2026)

Not legal advice. These are research notes for AI agents. Labels follow `references/core/sources.md`: **verify**, **unverified**, **secondary-only**, **inferred**, **de facto**, **product default** and **general knowledge**.

Method and limits: the shared web-search budget for the session was used up on the first query, so these notes rest on direct fetches of known URLs: official sites, the HCCH, the SAMA Rulebook, Wathq, RER and MOFA, with Wikipedia and Argaam as secondary sources. All domains were checked with `curl`/`getent` from this machine on 24 Oct 2026. The resolver here is NAT64 (`64:ff9b::` addresses), and many Saudi sites geo-block or WAF-block foreign traffic. So a "000" result means **unreachable from this vantage point on 24 Oct 2026**, not that the site is down. Complements: `references/core/sources.md` (authority map) and `references/business/operations.md` (HR and company platforms). Neither file is duplicated here.

## A1. Current ministries: names, scope, domains, 2019–2026 changes

### Takeaway
There are about 24 portfolio ministries. Most were created, split or renamed between 2018 and 2021. The newest 2026 changes are officeholder changes, not structural ones: Investment got a new minister in Feb 2026, and in Jul 2026 the Minister of Energy also took Industry. **The brief's premise that MOMAH came from a "2025 merger" is wrong.** Housing merged into MOMRA on 24 Jan 2021, and the merged ministry was renamed «وزارة البلديات والإسكان» (Ministry of Municipalities and Housing) in Jul 2024.

### Cited Findings
- The current portfolio list (per en.wikipedia, last edited 14 Oct 2026; **secondary-only**) is Defence, National Guard, Interior, Foreign Affairs, Islamic Affairs (Dawah and Guidance), Education, Justice, Energy, Industry and Mineral Resources, Transport and Logistic Services, Commerce, Investment, Economy and Planning, Health, Media, Finance, Culture, Environment (Water and Agriculture), Hajj and Umrah, Communications and IT, Municipalities and Housing, Human Resources and Social Development, Sport and Tourism. The Prime Minister is Crown Prince Mohammed bin Salman (since 27 Sep 2022). — [Wikipedia: Council of Ministers](https://en.wikipedia.org/wiki/Council_of_Ministers_of_Saudi_Arabia)
- **Industry, 2026:** Prince Abdulaziz bin Salman became Minister of Industry and Mineral Resources on 11 Jul 2026 and stays Minister of Energy. Bandar Al-Khorayef was relieved and named a Minister of State. The ministry itself was created on 30 Aug 2019 by splitting the Ministry of Energy, Industry and Mineral Resources. Wikipedia cites Saudi Gazette (11 Jul 2026), which returned HTTP 402 here. — [Wikipedia: MIM](https://en.wikipedia.org/wiki/Ministry_of_Industry_and_Mineral_Resources_(Saudi_Arabia)) (**secondary-only**; the Saudi Gazette article was **unverified**: https://saudigazette.com.sa/article/662900)
- **Investment, 2026:** Fahd Al-Saif became minister on 12 Feb 2026, and Khalid Al-Falih was relieved. The ministry was formed on 25 Feb 2020 from SAGIA. — [Wikipedia: MISA](https://en.wikipedia.org/wiki/Ministry_of_Investment_(Saudi_Arabia)) (**secondary-only**; Wikipedia cites Argaam and Asharq Al-Awsat, 12–13 Feb 2026)
- **Municipalities and Housing:** the Ministry of Housing was merged into MOMRA by royal order on 24 Jan 2021, giving the "Ministry of Municipal and Rural Affairs and Housing" (MOMRAH). The order gave the Bureau of Experts 3 months to transfer staff and assets. — [Argaam, 24 Jan 2021](https://www.argaam.com/en/article/articledetail/id/1437954). A royal decree renamed it the Ministry of Municipalities and Housing — [Argaam, 21 Jul 2024](https://www.argaam.com/en/article/articledetail/id/1742111). Saudipedia gives the same history but not the rename date — [Saudipedia](https://saudipedia.com/en/article/253/government-and-politics/ministries/ministry-of-municipalities-and-housing). Its official site, momah.gov.sa, has the title "Ministry of Municipalities and Housing". The old domains momrah.gov.sa and momra.gov.sa have no DNS (curl check, 24 Oct 2026). (Rename **secondary-only**; decree number **unverified**.)
- **Transport and Logistic Services:** the Council of Ministers approved the rename from "Ministry of Transport" on 29 Jun 2021. Affiliated bodies include the Roads General Authority, the Saudi Ports Authority (Mawani), GACA, the National Transportation Safety Center and Saudi Arabia Railways. — [Wikipedia: MOTLS](https://en.wikipedia.org/wiki/Ministry_of_Transport_and_Logistic_Services) (**secondary-only**)
- **Tourism:** created on 25 Feb 2020 from the SCTH. Child bodies are the Saudi Tourism Authority, the Saudi Red Sea Authority and the Tourism Development Fund. — [Wikipedia: Ministry of Tourism](https://en.wikipedia.org/wiki/Ministry_of_Tourism_(Saudi_Arabia)) (**secondary-only**)
- **Media:** «وزارة الإعلام». The 2003 "Ministry of Culture and Information" was split on 1 Jun 2018 into the Ministry of Culture and the Ministry of Media (the date is flagged citation-needed on Wikipedia). — [Wikipedia: Ministry of Media](https://en.wikipedia.org/wiki/Ministry_of_Media_(Saudi_Arabia)) (**secondary-only**)
- **HRSD:** «وزارة الموارد البشرية والتنمية الاجتماعية». The Ministry of Civil Service was merged into it, but **the sources conflict on the date**: the same article says 2019 in its lead and a royal decree of February 2020 in its history section. — [Wikipedia: HRSD](https://en.wikipedia.org/wiki/Ministry_of_Human_Resources_and_Social_Development). The mcs.gov.sa domain has no DNS (curl check, 24 Oct 2026).
- **Directory table.** The Arabic names come from each official site's own `<title>` (primary) where captured; otherwise they are **general knowledge**. Domain status is from curl on 24 Oct 2026.

| Ministry (EN) | Arabic name | Domain | Status 24 Oct 2026 | Main platforms / notes |
|---|---|---|---|---|
| Interior | وزارة الداخلية (site title: «البوابة الإلكترونية لوزارة الداخلية السعودية») | moi.gov.sa | 200 | Absher (absher.sa → 302 to portal), Muqeem (muqeem.sa, 200, "بوابة مقيم") |
| Foreign Affairs | وزارة الخارجية (site title) | mofa.gov.sa | 200 | Attestation and Apostille: ratification.mofa.gov.sa (services.mofa.gov.sa redirects there); visas: ksavisa.sa; protocol: marasim.mofa.gov.sa |
| Justice | وزارة العدل (site title) | moj.gov.sa | 200 | Najiz (najiz.sa, 200); developers.najiz.sa; call centre 1950 |
| Commerce | وزارة التجارة (gen. knowledge) | mc.gov.sa | 000 (unreachable from here) | Saudi Business Center (business.sa, 000); complaints line 1900 (per sales-ecommerce.md) |
| Finance | وزارة المالية (gen. knowledge) | mof.gov.sa | 404 bare / 000 www | Etimad (etimad.sa → login.etimad.sa) |
| Economy and Planning | وزارة الاقتصاد والتخطيط (site title) | mep.gov.sa | 200 | — |
| Investment | وزارة الاستثمار (site title) | misa.gov.sa | 200 | Investor registration; data on Wathq |
| HRSD | وزارة الموارد البشرية والتنمية الاجتماعية (site title) | hrsd.gov.sa | 200 | Qiwa (qiwa.sa, 200), Mudad (mudad.com.sa, 200), Musaned |
| Health | وزارة الصحة (site title) | moh.gov.sa | 200 | Sehhaty (sehhaty.sa, 200) |
| Education | وزارة التعليم (site title) | moe.gov.sa | 200 | Madrasati (madrasati.sa / schools.madrasati.sa: 000 from here) |
| Media | وزارة الإعلام (site title) | media.gov.sa | 200 | Regulator is GAMR (below) |
| Culture | وزارة الثقافة (gen. knowledge) | moc.gov.sa | 000 (DNS resolves) | **"MoC" is ambiguous**: Commerce is mc.gov.sa, Culture is moc.gov.sa |
| Tourism | وزارة السياحة | mt.gov.sa | 500 bare / 403 www ("MT :: Attention", WAF) | — |
| Sport | وزارة الرياضة (gen. knowledge) | mos.gov.sa | 200 but WAF "Request Rejected"; sport.gov.sa has **no DNS** | — |
| Municipalities and Housing | وزارة البلديات والإسكان | momah.gov.sa | 200 | Balady (balady.gov.sa, 200), Sakani (sakani.sa, Cloudflare 403), Ejar (ejar.sa, Cloudflare 403) |
| Energy | وزارة الطاقة (site title) | moenergy.gov.sa | 200 | **energy.gov.sa is KA-CARE** (site title "King Abdullah City for Atomic and Renewable Energy"), not the ministry |
| Industry and Mineral Resources | وزارة الصناعة والثروة المعدنية (site title) | mim.gov.sa | 200 | — |
| Environment, Water and Agriculture | وزارة البيئة والمياه والزراعة (site title) | mewa.gov.sa | 200 | — |
| Transport and Logistic Services | وزارة النقل والخدمات اللوجستية | mot.gov.sa | 200 | — |
| Communications and IT | وزارة الاتصالات وتقنية المعلومات (gen. knowledge) | mcit.gov.sa | 200 but WAF "Unauthorized Access" | — |
| Hajj and Umrah | وزارة الحج والعمرة (site title) | haj.gov.sa | 200 | Nusuk (www.nusuk.sa 200; bare nusuk.sa 406) |
| Islamic Affairs, Dawah and Guidance | وزارة الشؤون الإسلامية والدعوة والإرشاد (site title) | moia.gov.sa | 200 | — |
| National Guard | وزارة الحرس الوطني | sang.gov.sa | 200 ("Ministry of National Guard") | Health affairs: mngha.med.sa (200) |
| Defence | وزارة الدفاع (site title) | mod.gov.sa | 200 | — |

### Inferences
- The Sport ministry's domain is probably mos.gov.sa: it resolves and returns a WAF page, while sport.gov.sa has no DNS. **Inferred; re-check from a Saudi IP.**
- The 2019–2021 restructuring wave (Energy/Industry split 2019; Investment, Tourism and Sport from authorities Feb 2020; Housing merger Jan 2021; MOTLS rename Jun 2021) was followed only by officeholder changes and the 2024 MOMAH rename. No source fetched here shows a new ministry in 2025–2026. **Inferred**, from the absence of contrary evidence; search was unavailable.

### Gaps
- The exact royal-order numbers and the SPA texts for the 2024 MOMAH rename and the 2026 appointments (SPA is reachable, but no article URL was found without search).
- Whether any 2025–2026 royal order created or merged a ministry. This needs an SPA or Umm al-Qura check.
- Official English names for Culture, Sport, Commerce and Finance could not be read from their own sites.

## A2. Main authorities and agencies

### Takeaway
Most regulators sit at `<acronym>.gov.sa`, and their own sites confirm the current Arabic names. Domain evidence confirms three renames or mergers: citc.gov.sa redirects to cst.gov.sa; gazt.gov.sa and customs.gov.sa have no DNS (now ZATCA); momrah.gov.sa has no DNS. The founding dates of SDAIA, DGA, NCA, GAMR, Nazaha, GEA, SAIP and SASO could not be sourced in this pass.

### Cited Findings
- The Arabic names below are from each body's own site `<title>`, fetched by curl on 24 Oct 2026 (**verified**, name only):
  - ZATCA «هيئة الزكاة والضريبة والجمارك» (zatca.gov.sa); Fatoora portal at fatoora.zatca.gov.sa (200)
  - CMA «هيئة السوق المالية» (cma.org.sa; cma.gov.sa resolves to the same host)
  - NCA «الهيئة الوطنية للأمن السيبراني» (nca.gov.sa)
  - DGA «هيئة الحكومة الرقمية» (dga.gov.sa)
  - CST «هيئة الاتصالات والفضاء والتقنية» (cst.gov.sa; **citc.gov.sa redirects to cst.gov.sa**)
  - GAMR «الهيئة العامة لتنظيم الإعلام» (gmedia.gov.sa)
  - SASO «الهيئة السعودية للمواصفات والمقاييس والجودة» (saso.gov.sa)
  - SAIP «الهيئة السعودية للملكية الفكرية» (saip.gov.sa)
  - GOSI «المؤسسة العامة للتأمينات الاجتماعية» (gosi.gov.sa)
  - Insurance Authority «هيئة التأمين» (ia.gov.sa)
  - GASTAT "General Authority for Statistics" (stats.gov.sa)
  - Nazaha «هيئة الرقابة ومكافحة الفساد» (nazaha.gov.sa)
  - Monsha'at «الهيئة العامة للمنشآت الصغيرة والمتوسطة» (monshaat.gov.sa)
  - Transport General Authority «الهيئة العامة للنقل» (tga.gov.sa)
  - GACA «الهيئة العامة للطيران المدني» (gaca.gov.sa)
  - SPGA «الهيئة العامة لعقارات الدولة» (spga.gov.sa)
  - Board of Grievances «ديوان المظالم» (bog.gov.sa)
  - NCAR «المركز الوطني للوثائق والمحفوظات» (ncar.gov.sa)
  - National Center for Government Resource Systems «المركز الوطني لنظم الموارد الحكومية» (ncgr.gov.sa)
  - Royal Commission for Jubail and Yanbu «الهيئة الملكية للجبيل وينبع» (www.rcjy.gov.sa)
  - Royal Commission for Riyadh City «الهيئة الملكية لمدينة الرياض» (www.rcrc.gov.sa)
  - Royal Commission for AlUla «الهيئة الملكية لمحافظة العلا» (rcu.gov.sa)
  - REDF «صندوق التنمية العقارية» (redf.gov.sa)
  - Saudi Post / SPL «البريد السعودي | سبل» (splonline.com.sa)
  - Umm al-Qura «جريدة أم القرى | الجريدة الرسمية السعودية» (uqn.gov.sa)
  - Saudi Building Code Center «المركز السعودي لكود البناء» (sbc.gov.sa). **sbc.gov.sa is the Building Code Center, not the Saudi Business Center** (business.sa).
  
  Sources: https://zatca.gov.sa/ · https://cma.org.sa/ · https://nca.gov.sa/ · https://dga.gov.sa/ · https://cst.gov.sa/ · https://gmedia.gov.sa/ · https://saso.gov.sa/ · https://saip.gov.sa/ · https://gosi.gov.sa/ · https://ia.gov.sa/ · https://stats.gov.sa/ · https://nazaha.gov.sa/ · https://monshaat.gov.sa/ · https://tga.gov.sa/ · https://gaca.gov.sa/ · https://spga.gov.sa/ · https://bog.gov.sa/ · https://ncar.gov.sa/ · https://www.rcjy.gov.sa/ · https://www.rcrc.gov.sa/ · https://redf.gov.sa/ · https://splonline.com.sa/ · https://www.uqn.gov.sa/ · https://www.sbc.gov.sa/
- These resolve but blocked automated fetching:
  - SDAIA (sdaia.gov.sa, WAF "Request Rejected"); Tawakkalna is at ta.sdaia.gov.sa (200, «توكلنا - Tawakkalna»)
  - SFDA (sfda.gov.sa, WAF)
  - GEA (gea.gov.sa, 403 "Access Unavailable")
  - PIF (bare 403; www.pif.gov.sa 200)
  - SAMA (sama.gov.sa, 000)
  - REGA (rega.gov.sa, 200 but no title captured)
  
  Sources: https://sdaia.gov.sa/ · https://ta.sdaia.gov.sa/ · https://www.pif.gov.sa/
- **ZATCA:** «هيئة الزكاة والضريبة والجمارك». Fatoora e-invoicing launched on 24 Aug 2021. The Wikipedia stub does not mention the 2021 GAZT–Customs merger. — [Wikipedia: ZATCA](https://en.wikipedia.org/wiki/Zakat,_Tax_and_Customs_Authority) (**secondary-only**). The legacy gazt.gov.sa and customs.gov.sa have no DNS (curl, 24 Oct 2026).
- **DGA platforms**, from its own homepage: my.gov.sa (the "National Portal"); Raqmi (raqmi.dga.gov.sa), which runs the Digital Stamp and new-platform licensing; the GOV.SA app; the Open Data Portal; e-Participation; and DGC vendor classification. The page does **not** mention a 199 call centre. — [DGA](https://dga.gov.sa/en)
- **Insurance Authority:** regulator since Nov 2023; it took over the CHI health-insurance mandate in Mar 2024 (already in `sources.md`). chi.gov.sa is **still live** («مجلس الضمان الصحي», 200, 24 Oct 2026). — https://www.chi.gov.sa/. A live legacy domain is not proof of a current mandate.
- **Royal Commissions** (RCJY, RCRC, RCU) are standalone bodies with their own domains (above).
- **Judiciary:** the Supreme Judicial Council (scj.gov.sa, linked from Najiz) and the Board of Grievances (administrative judiciary, bog.gov.sa). — [Najiz landing](https://najiz.sa/applications/landing); https://bog.gov.sa/

### Inferences
- Use domain redirects and dead legacy domains as quick evidence of renames: citc→cst, gazt/customs→zatca, momrah→momah. **Inferred.**
- For "who regulates X", keep `sources.md`'s table as the routing layer. These notes add Arabic names and domains.

### Gaps
- Founding dates and decrees for SDAIA (2019), NCA (2017), DGA (2021), GAMR (rename from the General Commission for Audiovisual Media), the Nazaha–Control and Investigation Board merger (2021), GEA, SAIP and SASO. Wikipedia guesses returned 404, and search was unavailable. These years are **general knowledge**; do not cite them as verified.
- The MISA-linked bodies and the full list of PIF-governed entities were not researched.
- SAMA's current domain behaviour (000 from here) and SFDA/SDAIA content need a check from a Saudi IP.

## A3. Main digital platforms, Nafath, my.gov.sa and the 199 call centre

### Takeaway
Most citizen and business platforms resolve. Three flags need re-checking: **nafath.sa had no DNS on 24 Oct 2026**, while iam.gov.sa ("National Single Sign-On") resolves; **my.gov.sa is behind a Cloudflare challenge**; and **laws.boe.gov.sa was unreachable**. The repo cites both nafath.sa and laws.boe.gov.sa. No source fetched here confirms a "199 unified government call centre".

### Cited Findings
- Platform domain log (curl from this machine, 24 Oct 2026). "000" means a connection failure from this vantage point.
  - **Reachable (200):**
    - qiwa.sa («قوى»)
    - mudad.com.sa ("Mudad Business")
    - muqeem.sa
    - balady.gov.sa («منصة بلدي»)
    - najiz.sa
    - fatoora.zatca.gov.sa
    - rer.sa («السجل العقاري»)
    - developer.wathq.sa
    - ta.sdaia.gov.sa (Tawakkalna)
    - sehhaty.sa
    - www.nusuk.sa
    - iam.gov.sa (redirects to /idpinit, title "National Single Sign-On")
    - ratification.mofa.gov.sa
  - **Redirects:** absher.sa → www.absher.sa/portal/landing.html (302); etimad.sa → login.etimad.sa (OIDC).
  - **Challenge or block:**
    - my.gov.sa: Cloudflare "Just a moment", 403; WebFetch also got 403
    - ejar.sa and sakani.sa: Cloudflare 403
    - wathq.sa: 400 on the bare root; developer.wathq.sa works
  - **Connection failed (000):** business.sa, madrasati.sa, schools.madrasati.sa, fsc.org.sa (Federation of Saudi Chambers), laws.boe.gov.sa and boe.gov.sa.
  - **No DNS:** nafath.sa, www.nafath.sa, tawakkalna.gov.sa, mcs.gov.sa, momrah.gov.sa, gazt.gov.sa, customs.gov.sa, yesser.gov.sa, sport.gov.sa, rer.gov.sa, saudichambers.org.sa, enjazit.com.sa.
  
  Sources (as tested): https://qiwa.sa · https://mudad.com.sa · https://muqeem.sa · https://balady.gov.sa · https://najiz.sa · https://rer.sa · https://developer.wathq.sa · https://ta.sdaia.gov.sa · https://www.iam.gov.sa · https://absher.sa · https://etimad.sa · https://my.gov.sa
- **Absher** (MOI) has three tracks: Absher Individuals, Absher Business and Absher Government. — [absher.sa](https://absher.sa/). The digital ID in Absher Individuals launched in Mar 2021; later additions include birth and death registration, marital-status updates and children's civil records. MOI says it has more than 20 million users. — [Wikipedia: Absher (application)](https://en.wikipedia.org/wiki/Absher_(application)) (**secondary-only**)
- **Najiz** is MOJ's judicial e-services platform: electronic POAs (issue, verify, register, activate/deactivate), real-estate deed services (inquiry, transfer «إفراغ», deed update, replacement deeds, deed verification), enforcement requests, case and hearing inquiries, e-wills (Dec 2022), and marriage-contract inquiry and verification. It had more than 150 remote services by Nov 2022. — [ar.wikipedia: ناجز](https://ar.wikipedia.org/wiki/ناجز) (**secondary-only**). The Najiz landing page links to a verification-services filter, a lawyers directory, enforcement providers, a marriage-officials directory, the 1950 line and developers.najiz.sa. — [Najiz](https://najiz.sa/applications/landing). The developer portal lists API products by category: Judiciary 63, Enforcement 21, Real-estate exchange 27, Notarization 49. — [developers.najiz.sa](https://developers.najiz.sa/)
- **MOJ contact:** call centre 1950 inside KSA, +966 920001950 from abroad; email 1950@moj.gov.sa. — [MOJ e-services page](https://www.moj.gov.sa/en/eServices/Pages/default.aspx)
- **Official-platform marker:** Najiz's footer shows DGA platform registration number 20260705051, linking to raqmi.dga.gov.sa. DGA's own site shows Digital Stamp 20240520402. — [Najiz](https://najiz.sa/applications/landing); [DGA](https://dga.gov.sa/en)

### Inferences
- nafath.sa may be IPv6-only, geo-restricted or retired in favour of iam.gov.sa. **Unverified.** The repo should re-check `references/localization/digital-product-launch.md`, which cites https://nafath.sa, before changing it.
- A visible DGA registration number linked to raqmi.dga.gov.sa is a useful signal that a site is a licensed government platform. **Inferred.** The registration itself should be checked on Raqmi.

### Gaps
- **The 199 unified government call centre is unverified.** It does not appear on DGA's homepage, and my.gov.sa could not be fetched. Do not state it as fact.
- The number of entities and services listed on my.gov.sa (blocked).
- Saudi Business Center details (business.sa unreachable).
- Madrasati and Sakani content (unreachable or blocked).

## A4. Official naming and citation conventions

### Takeaway
Cite an entity by its full official Arabic name, as its own site shows it, followed by the English name and an acronym in brackets. Address ministers as «معالي وزير …» and senior officials as «سعادة …». The repo's `dialects.md` already holds the honorific table and the letter skeleton; reuse it rather than restating it.

### Cited Findings
- Name patterns visible on official sites: ministries are «وزارة …» (e.g. «وزارة الموارد البشرية والتنمية الاجتماعية», «وزارة الشؤون الإسلامية والدعوة والإرشاد»). Authorities are «هيئة …» or «الهيئة العامة لـ…» (e.g. «الهيئة العامة لتنظيم الإعلام», «الهيئة العامة للنقل», «الهيئة العامة للمنشآت الصغيرة والمتوسطة»). Some are «الهيئة السعودية لـ…» (SASO, SAIP) or «الهيئة الوطنية لـ…» (NCA). Others are «المؤسسة العامة لـ…» (GOSI), «المركز الوطني لـ…» (NCAR, NCGR), «الهيئة الملكية لـ…» (Royal Commissions) or «ديوان …» (Board of Grievances). — site titles, curl 24 Oct 2026 (see A2 sources)
- The English forms on the sites themselves are not fully consistent. For example, MOT's own title says "Ministry of Transport and **Logistics** Services", while Wikipedia uses "Logistic Services". — https://mot.gov.sa/ ; [Wikipedia](https://en.wikipedia.org/wiki/Ministry_of_Transport_and_Logistic_Services)
- Honorifics: «معالي» for ministers and minister-rank officials, «سعادة» for directors-general and many ambassadors, with «المحترم» as the suffix. Royals take «سمو…» and «حفظه الله». — repo `references/language/dialects.md` lines 31–85 (existing reference; practice-based per its own note)

### Inferences
- Citation pattern for agents: «وزارة التجارة» (Ministry of Commerce, MC) on first mention, the acronym afterwards. Never use bare "MoC" without disambiguating, because Commerce is mc.gov.sa and Culture is moc.gov.sa. **Inferred.**
- When the Arabic and English names differ, the Arabic name controls (the `sources.md` rule). **Inferred** from that rule.

### Gaps
- No official DGA or Bureau of Experts style guide for English entity names was found.

## B1. Identity and civil documents

### Takeaway
Identity documents are issued by MOI bodies and have digital equivalents in Absher, with the digital ID live since Mar 2021, and in Tawakkalna. Field formats are already in the repo (`fields/identity.md`). This pass did not confirm, from an official source, the legal equivalence of digital and physical IDs, the family record or the passport rules.

### Cited Findings
- National ID and Iqama are 10 digits, starting `1` (Saudi) or `2` (resident). The Luhn check is **de facto**. Only the issuer, via Absher or Yakeen/Nafath, verifies identity. — repo `references/localization/forms-and-fields.md` and `fields/identity.md` (existing references)
- Absher Individuals offers a downloadable digital ID (Mar 2021) and online birth and death registration, marital-status updates and children's civil records. — [Wikipedia: Absher (application)](https://en.wikipedia.org/wiki/Absher_(application)) (**secondary-only**)
- Marriage contracts are issued by licensed marriage officials («مأذون») listed in Najiz's marriage-officials directory, and Najiz offers marriage-contract inquiry and verification. — [Najiz landing](https://najiz.sa/applications/landing); [ar.wikipedia: ناجز](https://ar.wikipedia.org/wiki/ناجز) (the services list is **secondary-only**)
- MOFA attestation accepts civil documents, including birth certificates, marriage contracts and criminal records. Saudi nationals are exempt from the 30 SAR fee only for birth, academic and death certificates. — [MOFA ratification portal](https://ratification.mofa.gov.sa/)

### Inferences
- MOFA's exemption list treats birth, death and academic certificates as standard documents that go to MOFA, so expect Saudi civil documents bound for abroad to pass the MOFA chain or get an Apostille (see B4). **Inferred.**

### Gaps
- Issuing bodies were not confirmed from an official page. **General knowledge, unsourced:** the National ID, family record and civil events come from the Civil Status Agency «الأحوال المدنية» (MOI), the Iqama from Jawazat via Muqeem/Absher, and passports from Jawazat (MOI).
- Whether a digital ID in Absher or Tawakkalna is legally equivalent to the card. It is widely assumed in practice (**unverified**), but no official statement was fetched.
- The legal basis for digital-document validity (Electronic Transactions Law, Royal Decree M/18 of 1428H; **general knowledge**), and whether Tawakkalna's digital documents are official equivalents: not fetched.
- Family record («سجل الأسرة») issuance and its digital form; passport validity and fees: not researched.

## B2. Company documents

### Takeaway
Under the new Commercial Register Law (Royal Decree M/83, 19/03/1446H, per SAMA circular 106900951; check the decree number against the BOE text), the CR certificate no longer expires. The **Unified National Number (starts with 7)** is the establishment's identifier. Annual confirmation is mandatory, and verification runs through Wathq, the MC website or the certificate's QR code. Other company certificates (VAT, Zakat, GOSI, Saudization, Chamber, municipal) come from their own platforms.

### Cited Findings
- SAMA circular 106900951 (28 Apr 2025), in force, on the new Commercial Register Law (Royal Decree M/83, 19/03/1446H, as stated in the circular; not checked against BOE, which was unreachable):
  - The UNN, starting with 7, is "the official identifier", and MC stops issuing CR numbers.
  - The CR certificate has no expiry; registration *status* is what matters.
  - Annual data confirmation is required; a registration is suspended if confirmation is more than 90 days late, and a suspended registration counts as expired.
  - Subsidiary CRs are abolished, with a 5-year grace period.
  - No city appears on the CR; the National Address is the geographic reference.
  - An updated CR certificate format is in use.
  - Banks verify via Wathq integration, direct inquiry on the MC website, or the **QR code on the certificate**.
  
  — [SAMA Rulebook](https://rulebook.sama.gov.sa/en/node/10428) (**verify**; official regulator documentation, not the law text). The repo already reflects this in `operations.md` and `fields/business-and-money.md`.
- **Wathq** API products: Commercial Register (v1 test, v2 new) and Company Contracts (v1 test, v2 new) from MC, covering articles of association, partners and manager authorities; Judicial Powers of Attorney and Real Estate Deeds from MOJ; National Address from SPL; Employee Data from GOSI (wages, employment relationship); Ministry of Investment data on foreign-investing entities; and SDR drug data. There are 24 APIs in total. Access is self-serve (register, choose a package, create an app, get a key). Prices are not published on the landing page. A Thiqah logo appears in the footer. — [developer.wathq.sa](https://developer.wathq.sa/)
- MOFA attestation's document categories include commercial documents and "Ministry of Commerce registrations" and "FDA licensing extracts". — [MOFA ratification portal](https://ratification.mofa.gov.sa/)

### Inferences
- Articles of association (عقد التأسيس) are company contracts held by MC and are verifiable through Wathq's Company Contracts API. **Inferred** from the Wathq product list.
- When a counterparty supplies a CR PDF, the QR code or a Wathq lookup should decide its status, because the certificate no longer carries an expiry date. **Inferred** from the SAMA circular.

### Gaps
- Issuers of the other company certificates, **general knowledge, unsourced** (consistent with `operations.md`'s platform table): the VAT and Zakat certificates from ZATCA, the GOSI certificate from GOSI, the Saudization (Nitaqat) certificate from Qiwa, Chamber membership from the regional chamber, and the municipal licence from Balady. Which of these Etimad bids and bank KYC require is **unverified**.
- The certificate formats, validity periods and verification methods for the Zakat, GOSI and Saudization certificates: not fetched (search unavailable).
- Chamber of Commerce membership and attestation process: fsc.org.sa unreachable, saudichambers.org.sa has no DNS.
- Whether "CR extract" vs "UNN certificate" naming has changed on business.sa: unreachable.

## B3. Legal documents: POAs, notarised contracts, judgments, deeds, Qiwa and Ejar

### Takeaway
Powers of attorney (وكالة) are issued, verified, registered and activated or deactivated electronically on Najiz, and are machine-verifiable through Wathq's Judicial POA API. Title deeds (صك) are moving to the Real Estate Registry (rer.sa) in announced areas, with Najiz handling deed services elsewhere. Employment contracts live on Qiwa and leases on Ejar (`operations.md`).

### Cited Findings
- **POA on Najiz:** issue, verify, request registration, and activate or deactivate («تعطيل») a POA. The page uses deactivation rather than "revocation/فسخ". — [ar.wikipedia: ناجز](https://ar.wikipedia.org/wiki/ناجز) (**secondary-only**)
- **POA via Wathq:** "Judicial Powers of Attorney" returns the full details of a judicial POA (source: MOJ). — [developer.wathq.sa](https://developer.wathq.sa/)
- **POA for use abroad:** MOFA's portal has a separate «طلب تصديق وكالة إلكترونية» (attest an electronic POA) request type. — [MOFA ratification portal](https://ratification.mofa.gov.sa/)
- **Real Estate Registry (السجل العقاري):**
  - Registrars are licensed by the General Real Estate Authority (الهيئة العامة للعقار).
  - Ownership is evidenced by a «صك تسجيل الملكية» and a property register sheet («الصحيفة العقارية»), both downloadable.
  - First registration applies in announced real-estate areas («المناطق العقارية المعلنة»); elsewhere a "deed on demand" service exists.
  - Ownership documents can be checked with the «التحقق من وثائق ملكية العقار» service.
  
  — [rer.sa](https://www.rer.sa/)
- **Deeds via Najiz:** deed inquiry, transfer (إفراغ), deed update, replacement of lost or damaged deeds, and deed verification. The Saudi Real Estate Exchange launched on 27 Aug 2023. — [ar.wikipedia: ناجز](https://ar.wikipedia.org/wiki/ناجز) (**secondary-only**). Wathq's "Real Estate Deeds" API returns deed status and details. — [developer.wathq.sa](https://developer.wathq.sa/)
- **Enforcement:** enforcement requests are filed on Najiz, which also has a directory of licensed enforcement service providers. — [Najiz](https://najiz.sa/applications/landing); [ar.wikipedia: ناجز](https://ar.wikipedia.org/wiki/ناجز)
- **Notaries:** in Oct 2020 MOJ appointed 100 women as notaries. — [Wikipedia: MOJ](https://en.wikipedia.org/wiki/Ministry_of_Justice_(Saudi_Arabia)) (**secondary-only**). Najiz's developer portal has 49 "Notarization" (التوثيق) API products. — [developers.najiz.sa](https://developers.najiz.sa/)
- **Employment contracts:** documented on Qiwa, with the Arabic text prevailing (`operations.md`, existing reference). **Leases:** Ejar is needed for Balady (`operations.md`).

### Inferences
- Treat a POA's validity as live status (active or deactivated) checked on Najiz or Wathq at the time of use. Do not rely on a PDF copy. **Inferred.**
- In announced real-estate areas, the RER title and property sheet are the documents to request. Elsewhere, use the Najiz deed and deed verification. **Inferred** from rer.sa and Najiz.

### Gaps
- The private licensed-notaries programme (الموثقون المرخصون: private notaries issuing POAs and notarising contracts through Najiz) is **unverified / unsourced**. No fetched page describes it.
- How judgments are issued and enforced (Najiz case services and enforcement courts; the Board of Grievances for administrative judgments) is **general knowledge, unsourced** beyond the Najiz case-inquiry and enforcement-request services cited above.
- Whether an Ejar lease is an enforceable executive instrument («سند تنفيذي»). This is a widely repeated claim, but it is **unverified** here (ejar.sa behind Cloudflare).
- The POA number format and the inputs needed for public POA verification (SPA content not rendered).
- The fees and procedure for e-notarised contracts.

## B4. Attestation, legalisation, Apostille and certified translation

### Takeaway
**Verified:** Saudi Arabia acceded to the Hague Apostille Convention on 8 Apr 2022, with entry into force on **7 Dec 2022**. The competent authority is the **Minister of Foreign Affairs** (MOFA). Apostilles are requested and verified at ratification.mofa.gov.sa, and the fee is 30 SAR (**verify**; per HCCH, 4 Jun 2026). Documents going to or coming from non-Convention states (the UAE, Qatar and Kuwait are not listed on the HCCH table, checked 24 Oct 2026) still need the legalisation chain ending at MOFA or a Saudi mission.

### Cited Findings
- HCCH status table: Saudi Arabia, accession (A) on 8-IV-2022, entry into force on 7-XII-2022, no objections listed; 130 contracting parties in total. — [HCCH status table](https://www.hcch.net/en/instruments/conventions/status-table/?cid=41) (**verified**)
- Competent authority (Art. 6): "The Minister of Foreign Affairs". P.O. box/postal code 12735; tel +966 11 406 7777 ext. 5190; website https://ratification.mofa.gov.sa/ApostilleRatification/Search; fee **30 SAR** (**verify**; per the HCCH page updated 4 Jun 2026). No e-Apostille or e-Register is listed. Page last updated 4 Jun 2026. — [HCCH authority page](https://www.hcch.net/en/states/authorities/details3/?aid=1173) (**verified**)
- Apostille verification fields on MOFA: certificate number, issue date, ratification type, capacity of the signer, document type, signed by, place of issue, issued by. — [MOFA Apostille verification](https://ratification.mofa.gov.sa/ApostilleRatification/Search)
- **MOFA attestation («تصديق»)** on its portal:
  - Request types: documents, electronic POA, request search, appointment booking.
  - Venue: HQ and branches, or missions abroad. Method: via Saudi Post or a branch visit.
  - Document categories: educational, judicial, commercial, letters, personal status, civil affairs, health, scholarships.
  - Rule: documents must first be stamped and signed by the authorised official of the issuing body and then pass the attestation chain ending with MOFA. Altered documents may be rejected.
  - Fee: 30 SAR per attestation, paid electronically.
  - Apostille is a separate section, with request, verify and fee-refund functions.
  
  — [MOFA ratification portal](https://ratification.mofa.gov.sa/)
- **GCC Apostille status:** Bahrain acceded 10-IV-2013, in force 31-XII-2013. Oman acceded 12-V-2011, in force 30-I-2012. The **UAE, Qatar and Kuwait do not appear** on the table. — [HCCH status table](https://www.hcch.net/en/instruments/conventions/status-table/?cid=41) (**verified**, 24 Oct 2026); same picture in [Wikipedia: Apostille Convention](https://en.wikipedia.org/wiki/Apostille_Convention)

### Inferences
- For a foreign public document used in KSA: if the issuing state is a Convention party, an Apostille from that state replaces Saudi embassy legalisation. Otherwise the chain is issuing authority → that state's foreign ministry → Saudi embassy or consulate → (often) MOFA in KSA. **Inferred** from the Convention's mechanism. Re-check whether the receiving Saudi entity also needs a certified Arabic translation (**unverified**).
- For a Saudi document used abroad in a Convention state, use a MOFA Apostille (30 SAR). For a non-Convention state, use MOFA attestation, then that state's embassy. **Inferred.**

### Gaps
- **Certified translation:** the licensing of translation offices, which body licenses them, and whether courts or government entities require a licensed office's stamp. Not fetched; licensing body **unverified**.
- **Chamber of Commerce attestation** of commercial documents (invoices, certificates of origin, company letters) before MOFA is reported as common practice, but it is **unverified** (fsc.org.sa unreachable; saudichambers.org.sa has no DNS).
- Whether Saudi Arabia has joined the e-APP (e-Apostille). HCCH lists none.
- MOFA processing times and delivery costs.

## B5. Verification: QR codes, Wathq, Absher and the legal validity of e-documents

### Takeaway
Verify a document against its issuer's live record, not its appearance. Use the QR code on the CR certificate or the MC website, Wathq APIs (CR, company contracts, judicial POAs, deeds, National Address, GOSI employment), Najiz verification services (POAs, deeds, marriage contracts), rer.sa (title documents), MOFA (Apostilles) and the ZATCA e-invoice QR code (repo).

### Cited Findings
- **CR:** verify by Wathq integration, by MC website inquiry, or by the QR code on the certificate. — [SAMA Rulebook](https://rulebook.sama.gov.sa/en/node/10428) (**verify**)
- **Wathq:** self-serve, package-based APIs (list in B2). — [developer.wathq.sa](https://developer.wathq.sa/)
- **Real estate:** «التحقق من وثائق ملكية العقار» on rer.sa. — [rer.sa](https://www.rer.sa/)
- **Apostille:** MOFA verification by certificate number and date. — [MOFA](https://ratification.mofa.gov.sa/ApostilleRatification/Search)
- **Najiz:** has a dedicated "verification services" filter in its e-services directory, but the services did not render for automated fetching. — [Najiz e-services (verification)](https://najiz.sa/applications/help-connect/e-services?verificationServices=true)
- **ZATCA e-invoice QR:** TLV format, then Base64. — repo `references/compliance/tax-einvoicing.md` (existing reference)
- **Number formats:** National ID and Iqama `^[12]\d{9}$`; UNN `^7\d{9}$` (length **inferred**); VAT number 15 digits. — repo `fields/identity.md`, `fields/business-and-money.md` (existing references)

### Inferences
- Integrations must follow `sources.md`: describe a flow as "verified via Wathq" only if a Wathq subscription is live. A QR scan that opens a gov.sa page is a manual check, not an integration. **Inferred.**
- Check that a QR code or verification URL resolves to an official domain (a `.gov.sa` domain or one listed in A3), so a forged code pointing elsewhere is caught. **Inferred.**

### Gaps
- The legal validity of electronic documents (Electronic Transactions Law and its implementing rules) was not fetched. **General knowledge:** the Electronic Transactions Law (Royal Decree M/18, 8/3/1428H) gives electronic records and signatures legal effect, subject to its conditions.
- No published format was found for the POA number or the deed number.
- How Absher documents are verified by third parties (e.g. digital ID QR) was not confirmed.

## B6. Drafting conventions: letters, dates, stamps, bilingual contracts

### Takeaway
Reuse the repo's existing rules: the letter skeleton and honorifics in `dialects.md`, Hijri/Gregorian dating in `calendar-time.md`, and letterhead with the UNN, VAT number and National Address plus the stamp expectation in `operations.md`. New evidence here: MOFA requires documents to be **stamped and signed by the issuing body's authorised official** before attestation. This is an official basis for stamps on documents going into the attestation chain.

### Cited Findings
- MOFA attestation requires the document to be stamped and signed by the authorised official of the issuing entity first, and documents with erasures or additions may be rejected. — [MOFA ratification portal](https://ratification.mofa.gov.sa/)
- Letterhead shows the UNN (starting with 7), the VAT number and the National Address; banks and embassies still expect a stamp; official letters carry both Hijri and Gregorian dates. — repo `references/business/operations.md` line 11 (existing reference, carry its label)
- Employment contracts and HR letters are bilingual, with the Arabic text prevailing. — repo `operations.md` rule 3 (existing reference)
- Official letter skeleton (خطاب رسمي), honorifics and formulae («نفيدكم…», «سعادة/ … المحترم»). — repo `references/language/dialects.md` lines 31–85 (existing reference)
- Official Arabic legal text controls where the Arabic and English differ. — repo `references/core/sources.md` (existing reference)

### Inferences
- Any company document that may later need MOFA attestation (letters, certificates, contracts for use abroad) should carry the authorised signatory's signature and the entity stamp from the start, and be free of handwritten alterations. **Inferred** from MOFA's rule.
- Apply the existing repo rule that Arabic prevails to bilingual contracts and letters, and state it in a prevailing-language clause. **Inferred** from `sources.md` and `operations.md`.

### Gaps
- Contract layout expected by Saudi parties and courts is **unsourced practice**: Arabic first or in the right column; a clause such as «يكون النص العربي هو المعتمد عند الاختلاف»; page numbering «صفحة (x) من (y)»; each page initialled; clause numbers in both scripts. An English-only contract would likely need a certified Arabic translation for litigation (**unverified**).
- Whether a company stamp is legally required for contract validity, as distinct from attestation, is **unverified**; it needs a legal source. The stamp is still expected by banks and embassies (`operations.md`), and is required for the MOFA chain (cited above).
- No official MOJ or Board of Grievances guidance on contract formatting, or a court rule on page numbering, was found.
- The rule on whether translations submitted to courts must come from a licensed office is **unverified** (see B4).
