# Sources & Research

Maintainers' research record behind this skill: the cross-source disagreements found so far and the full source tables for the forms, fields and plate material. Each reference file carries its own short Sources list; this file holds the detail, kept as found.

Source precedence, claim labels, the scope test and blocked-source handling: see `../references/core/sources.md`.

## Core knowledge

### Where to look first

Authority-by-area table: `../references/core/sources.md`.

### Evidence record

For claims that change product behaviour, keep a record:

```yaml
claim:
claim_type: law | regulator_rule | government_guidance | procurement | provider_rule | standard | market_research | common_practice | default | unknown
authority:
url:
language: ar | en | both
published_or_effective:
accessed:
scope:
applies_to_product: yes | no | unclear
conflicts_or_access_limits:
```

### Disagreements

Recorded so far. Each is also marked where the fact is used.

**General and UI**
1. `ar-SA` calendar default: current engines (Node 26 / ICU 78, Bun 1.4) resolve bare `ar-SA` to Gregorian; older Apple ICU data made Umm al-Qura the default. Both are true across platforms: always name `-u-ca-`.
2. `ar-SA` digits: CLDR's default is Arabic-Indic; most Saudi commercial apps show Western digits (observation, unverified).
3. CLDR prints the abbreviation `ر.س.` with a final dot; many storefronts show `ر.س`.
4. SAMA's riyal-sign rules are widely reported as "left of the number in every language"; the guidelines also say to align the sign with the text direction, read here as placement, not mirroring.

**Forms and fields**
1. Saudi ID checksum: SAMA says a verification digit exists (formula on request); Microsoft Purview says no checksum. Luhn is de facto.
2. Visitor/border first digit: SAMA 3 or 5; secondary sources 3 or 4.
3. Border number persistence across visas: Gulf News vs wdeftksa.
4. Valid mobile prefixes: some guides omit 050/051; CST plan + stc show both in use.
5. Toll-free fourth digit: CST allows 0–9; stc lists 1,2,3,4,6,7.
6. SPL API says "four digit" post code; all samples and the format page use 5.
7. CR law effective date: 2025 (MoC) vs 2026 (one secondary site).
8. UNN length: 10 in secondary sources; MoC guide screenshots show 10 and 9.
9. ZATCA BR-KSA-14 inline list omits PAS; its bullet list includes it.
10. ZATCA QR max length: 700 (v1.2) vs 500 (older guide).
11. IBAN example on a bank FAQ fails mod-97.
12. Istimara sequence number: 10 vs 9 digits.
13. English region/city spellings (Jazan/Jizan, Asir/Aseer, …): SPL, GASTAT, CST and ISO differ.
14. Fajr angle: 18.5° (current Umm al-Qura) vs 18°/19° in older libraries; Ramadan Isha 120 min built-in (praytimes) vs manual +30 (adhan-js).
15. ICU Umm al-Qura range: 1300–1600 now; 1318–1480 in older builds.
16. University grade labels: the KKU copy's English spells "Denile"/"Withdrewn"; corrected.
17. Qatar QID source example contradicts its own birth-year rule.
18. `NATIONALITIES` deviates from GASTAT's strings on purpose for UI use: Arabic إندونيسيا / إثيوبيا / سريلانكا / المملكة المتحدة (GASTAT أندونيسيا / أثيوبيا / سيريلانكا / the full UK name); English Syria / Türkiye / United States / Palestine (GASTAT Syrian Arab Republic / Turkey / United States of America / "Palestine, State of"). Also listed in the module comment.

**Plates**: see the plate research notes below, section 7.

### Forms and fields

All accessed **2026-10-19**. **O** = official (government, regulator, standards body, or the upstream source code of a runtime). **R** = official content seen only through a reliable relay (a news report of an official statement, a university copy of a regulation, a mirror of a gazette text). **U** = unofficial (vendor, library, blog, encyclopedia). Several government sites (SAMA, my.gov.sa, open.data.gov.sa, GASTAT's older pages, ISO's platform, ejar.sa PDFs) blocked automated fetching or returned 404; where that happened it is stated, and the claim is marked accordingly.

#### Identity

| Claim | Source | Class |
|---|---|---|
| 10-digit MOI number; first digit 1 citizen, 2 resident, 3/5 visitor & GCC, 6 pilgrim, 7 entity; digit 10 is a verification digit, formula from NIC on request | SAMA Rulebook, Account Opening Rules, Appendix C (No. 65681/67, 1/11/1440H) — https://rulebook.sama.gov.sa/en/node/2420 | O |
| Luhn check digit for 1…/2… numbers | alhazmy13/Saudi-ID-Validator @ `069fb64846f32f41082bcc0e24ed96b0a5817fe2` (MIT) — https://github.com/alhazmy13/Saudi-ID-Validator | U (de facto) |
| Vectors `1000000008`, `١٠٠٠٠٠٠٠٠٨` valid; `1000000000`, `100000000` invalid | npm `saudi-id-validator` 1.0.6 — https://www.npmjs.com/package/saudi-id-validator ; PyPI `saudi-ids-validator` | U |
| "Checksum: No" for Saudi National ID detection | Microsoft Purview SIT definition — https://learn.microsoft.com/en-us/purview/sit-defn-saudi-arabia-national-id | U (conflicts with SAMA; a scanner setting) |
| Yakeen is Elm's identity verification service | SAMA Rulebook — https://rulebook.sama.gov.sa/en/node/6439 | O |
| Border number 10 digits, "usually 3 or 4" | ksaexpats.com; noblecoreksa.com; egypttelegraph.com | U (conflicts with SAMA's 3/5) |
| Border number written on visa / entry stamp; persistence disputed | gulfnews.com (2023-01-12); wdeftksa.com | U |
| MRZ check digit 7-3-1, A=10…Z=35, `<`=0 | ICAO Doc 9303 Part 3, 8th ed. 2021, §4.9 — https://www.icao.int/sites/default/files/publications/DocSeries/9303_p3_cons_en.pdf | O |
| Specimen TD3 MRZ `L898902C36UTO7408122F3404159ZE184226B<<<<<16`; document number up to 9 chars; sex F/M/`<` | ICAO Doc 9303 Part 4, 8th ed. 2021 — https://www.icao.int/sites/default/files/publications/DocSeries/9303_p4_cons_en.pdf | O |
| Arabic name transliteration not standardised (16/32/256 variants of محمد and a sample name) | ICAO Doc 9303 Part 3, Appendix B (as above) | O |
| Passports use the civil-register English name; correct at Civil Affairs first | Passports Department post relayed by ajel.sa (2022-02-10) | R |
| Saudi ID card fields (English and Arabic full name, MRZ on new card) | Uqudo docs — https://docs.uqudo.com/docs/kyc/uqudo-api/scan/country-specific-ids/sau_id-saudi-arabia-id | U |
| Emirates ID 15 digits continuous | Abu Dhabi DOH HIE Standard 1 | O (emirate-level, not the federal issuer) |
| Emirates ID Luhn | django-localflavor AE; EmiratesKit | U |
| Kuwait civil ID structure, mod-11 weights, vectors | django-localflavor `localflavor/kw/utils.py`, `tests/test_kw.py` — https://github.com/django/django-localflavor | U |
| Bahrain CPR 9 digits; Qatar QID 11 digits | blog.wego.com (now 404, snippet); dohaguides.com | U |
| Country codes and Arabic/English country names | GASTAT, National Code of Countries and Nationalities (2017), EN and AR PDFs — https://stats.gov.sa/documents/d/guest/saudi-classification-of-countries-and-nationalities-nccn-2017-en-pdf-1 (and `-ar-pdf-1`) | O |

#### Contact and address

| Claim | Source | Class |
|---|---|---|
| Mobile `05` + 8, 052 contingency, 06 future; landline `0 ZZ NXX XXXX` with ZZ 11/12/13/14/16/17, N 2–8; toll-free `800` + 7; unified `92(00\|11\|22)` + 5; short codes | CST National Numbering Plan RR08, 5th version (Feb 2024, Decision 523/1445) — https://www.cst.gov.sa/en/regulations-and-licenses/regulations/Document-1573 | O |
| Number portability since 2006; emergency numbers | CST numbering page — https://www.cst.gov.sa/en/about/Numbering | O |
| Operator prefix ranges (stc, Mobily, Zain, Virgin, Lebara, Bravo) | stc Reference Interconnection Offer, Annex C (Oct 2025) | U (operator document) |
| Some guides omit 050/051 | various third-party sites | U (wrong) |
| National Address components, order, Arabic labels, short address letter meanings | address.gov.sa format overview — https://address.gov.sa/en/address-format/overview | O |
| Additional number meaning | SPL — https://splonline.com.sa/en/national-address-1/ | O |
| SPL API: `language=A\|E`, one language per response, lookups, English line formats, "four digit" post code typo | https://api.address.gov.sa/apidocumentation | O |
| Postal code first digit → region | Wikipedia, Postal codes in Saudi Arabia (citing old address.gov.sa) | U |
| ISO 3166-2:SA codes, no SA-13 | Wikipedia ISO 3166-2:SA | U (ISO platform not checked) |
| City spellings (2022 census) | citypopulation.de citing GASTAT | U |
| `.السعودية` TLD | SaudiNIC — https://nic.sa/en | O |

#### Business and money

| Claim | Source | Class |
|---|---|---|
| CR Law and Trade Names Law in force 2025-04-03 | Ministry of Commerce statements via alarabiya.net, argaam.com | R (one site says 2026: wrong) |
| Branch registers abolished, 5 years to consolidate | Royal Decree M/83 (19/03/1446H), via qanoniah.com; gazette https://www.uqn.gov.sa/details?p=26564 | R |
| Unified National Number beginning with 7 is "the primary and sole identifier" | SAMA Circular 106900951 (28/4/2025) — https://rulebook.sama.gov.sa/en/node/10428 | O |
| UNN 10 digits | daftra, noblecoreksa; MoC service guide samples (also shows a 9-digit sample) — https://mc.gov.sa/ar/eservices/Documents/70en.pdf | U / ambiguous O |
| VAT 15 digits, first and last 3 (BR-KSA-40/44); buyer-ID schemes (BR-KSA-08/14); address rules (BR-KSA-09/10/37/63/66/67); dates Gregorian (BR-KSA-F-01); Western digits in amounts | ZATCA E-Invoicing XML Implementation Standard v1.2 (2023-05-19) and Data Dictionary — https://zatca.gov.sa/en/E-Invoicing/SystemsDevelopers/Pages/E-Invoice-specifications.aspx | O |
| BR-KSA-14 inline list omits PAS while its bullets include it | same document | O (internal inconsistency) |
| VAT group: 11th digit 1; TIN 10 digits | ZATCA E-invoicing Detailed Technical Guidelines v2 (CSR field table) — https://zatca.gov.sa/en/E-Invoicing/Introduction/Guidelines/Documents/E-invoicing-Detailed-Technical-Guideline.pdf | O |
| QR TLV tags 1–9, ≤ 700 chars | ZATCA Security Features Implementation Standards v1.2 | O (older guide says 500) |
| VAT 15% from 2020-07-01 | ZATCA news 342 — https://zatca.gov.sa/en/MediaCenter/News/Pages/News-342.aspx | O |
| Saudi IBAN starts SA, 24 chars, example `SA0380000000608010167519` | SAMA IBAN Checker — https://www.sama.gov.sa/en-US/Services/Pages/IbanChecker.aspx | O (seen via search snippet; page blocks bots) |
| Print IBAN in groups of four, store without spaces; example `SA39 1500 0999 1031 4343 0001` | SAMA Circular 301000000391 — https://rulebook.sama.gov.sa/en/printed-iban-account-formats | O |
| Bank code → bank mapping | ksaexpats.com | U (SAMA publishes none) |
| Arabic bank names | SAMA Local Banks page (AR) — https://www.sama.gov.sa/ar-SA/Supervision/LicenseEntities/Pages/LocalBanks.aspx | O (pre-merger names; current names from SAMA's D-SIB list and general knowledge) |
| Digital banks listed: STC Bank, Saudi Digital Bank | SAMA Digital Banks page | O (stale; no IBAN codes) |
| A bank FAQ "example" IBAN that fails mod-97 | emiratesnbd.com.sa IBAN FAQ | U (do not use) |
| SAR, 682, minor unit 2 | ISO 4217 list one (SIX) — https://www.six-group.com/dam/download/financial-information/data-center/iso-currrency/lists/list-one.xml | O |
| U+20C1 SAUDI RIYAL SIGN | Unicode 17.0 UnicodeData.txt | O |

#### Dates and time

| Claim | Source | Class |
|---|---|---|
| ICU Umm al-Qura table 1300–1600 AH, arithmetic fallback outside | icu4c `source/i18n/islamcal.cpp` — https://github.com/unicode-org/icu | O |
| `ar-SA` resolves to Gregorian; `-u-ca-islamic` is not Umm al-Qura | observed in Node 26.7 (ICU 78.3), Bun 1.4.2/1.4.3 | O (runtime behaviour) |
| Umm al-Qura prepared by KACST | ummulqura.org.sa (content not readable); saudipedia.com | R / U |
| Religious dates by moon sighting can differ | gulfnews.com, omanobserver.om | U |
| Legal majority = 18 Hijri years; periods counted in Hijri | Civil Transactions Law, Arts. 2, 12(2) — https://www.uqn.gov.sa/details?p=23125 | O |
| Weekend Friday–Saturday from 2013-06-29 | Royal Order of 23 June 2013, via arabnews.com/news/455923, crowell.com | R |
| Civil-service pay to Gregorian 2016; Gregorian for official dealings 2023 | gulfnews.com; arabnews.com/node/2401501 | U |
| Asia/Riyadh UTC+3, no DST since 1947 | IANA tzdata (zdump) | O |
| Umm al-Qura prayer method 18.5° / 90 min (120 Ramadan) | praytimes.org; adhan-js METHODS.md | U |
| Ramadan working hours 6/day, 36/week for Muslims | Labour Law Art. 98 — https://hrsd.gov.sa/knowledge-centre/articles/312 | O |

#### Vehicles

| Claim | Source | Class |
|---|---|---|
| VIN characters, check digit weights and values, vector `1G4AH59H45G118341` | 49 CFR 565.13, 565.15 — https://www.law.cornell.edu/cfr/text/49/565.15 | O (US rule) |
| Vector `1M8GDM9AXKP042788` → X | Wikipedia, Vehicle identification number | U |
| Check digit mandatory only in North America | Wikipedia; carsxe.com | U |
| Istimara sequence number 10 digits | lifeinsaudiarabia.net | U (others say 9) |
| Licence shows ID and file number | ksaexpats.com | U |
| Unified compulsory motor policy | SAMA Rulebook — https://rulebook.sama.gov.sa/en/node/7886 | O (no number format) |

#### Health and education

| Claim | Source | Class |
|---|---|---|
| Sick-leave service code starts with GSL; verification with ID | MOH statement via ajel.sa (2021-09-14), okaz.com.sa | R |
| NPHIES patient identifier types | https://portal.nphies.sa/ig/ValueSet-patient-identifier-type.html | O |
| NPHIES Coverage field lengths | https://portal.nphies.sa/ig/StructureDefinition-coverage.html | O |
| Noor uses ID/Iqama | Noor parent registration guide — noor.moe.gov.sa/UserGuides/EduWaveEMIS_NOOR_UserGuideline_Registration_ParentGuide.pdf | O |
| University grade table, classification, honours | Unified Undergraduate Study and Examinations Regulation (CUA 1444/9/1), KKU copy and KSU 1433 copy | R |
| GAT / Tahsili out of 100 | khaleejcalculators.com, open-exam-prep.com | U |

#### Real estate and employment

| Claim | Source | Class |
|---|---|---|
| Electronic deed = barcode or 12-digit number | MOJ via ajel.sa | R |
| Real Estate Registry property number | ajel.sa, al-madina.com | U |
| Ejar statuses; no number format | REGA Ejar services guide (Dec 2024) | O |
| Ad licence and FAL display rules | rega.gov.sa news (2024-05-16) | O |
| SSCO structure, 6-digit code | GASTAT manual (Jan 2025) — https://stats.gov.sa/documents/d/guest/the-guiding-manual-for-the-saudi-unified-classification-of-occupations-en-2-pdf | O |
| Nitaqat SAR 4,000 | GLMM, Mercer | U (not verified on hrsd.gov.sa) |

#### Privacy

| Claim | Source | Class |
|---|---|---|
| Definitions of sensitive, health, credit data (Art. 1 items 11, 13, 15) | PDPL text, SDAIA — https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL | O |

### License plates

Every source was accessed on **2026-10-19**. The type column marks the kind of evidence:

- **primary**: law or regulation.
- **photo**: an image of a real plate, inspected directly.
- **academic**: a peer-reviewed paper or conference proceedings.
- **reference**: an encyclopaedia or collector site.
- **secondary**: a commercial blog or guide.
- **snippet**: only a search-result summary was seen; the page itself could not be fetched.

| # | Source | Type | What it supports |
|---|---|---|---|
| 1 | The Executive Regulations of the Traffic Law (English text), Qanoniah: https://qanoniah.com/en/File/GR3BwpVm2vnpNQmL1AgM0bXra-The-Executive-Regulations-of-the-Traffic-Law | primary | Plate types (art. 7/1), specifications (7/2), type must be shown (7/2/3), plate matches registration type (8/1/2), transfer within type (8/8), auctions (7/4), emblem logos (7/5) |
| 2 | Wikipedia, "Vehicle registration plates of Saudi Arabia", revision oldid 1352834674: https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Saudi_Arabia | reference | 17-letter table, reading directions, digit counts and padding, strip colours and symbols, sizes, 2009 ban, history |
| 3 | Wikipedia (Arabic), "لوحات تسجيل المركبات في السعودية": https://ar.wikipedia.org/wiki/لوحات_تسجيل_المركبات_في_السعودية | reference | Same table; emblem service at SAR 800; cites isaudi.info, almnsa.com and Asharq Al-Awsat |
| 4 | Olav's Saudi Arabian license plates (last updated 26 April 2026): http://www.olavsplates.com/saudi_arabia.html and the text version https://www.olavsplates.com/saudi_arabia_slow.html | reference | Series dates (1978–96, 1996–2007, 2007–), "since 2009 leading zeroes may be omitted", motorcycle series, example plates and transliterations |
| 5 | Syarah Car Guide, "أنواع لوحات السيارات في السعودية" (updated 8 September 2025): https://syarah.com/carsguide/carsplate-type-saudi/ | secondary | Letter table (أ, هـ, ى), type colours. Contradicts itself on colours. |
| 6 | Carsvid, "حروف لوحات السيارات بالعربي والانجليزي في السعودية" (13 December 2025): https://carsvid.com/blog/لوحات-السيارات/حروف-لوحات-السيارات-بالعربي-والانجليزي/ | secondary | Letter table, the 11 excluded Arabic letters, reasons for exclusion |
| 7 | Matrículas del mundo, "Saudi Arabia (KSA) license plate": https://matriculasdelmundo.com/en/saudi-arabia.html | reference | Layout (Arabic top, Latin bottom), letter table, colour and symbol table (export grey ◀, diplomatic C.D.), sizes, older formats |
| 8 | NuGet package SaudiPlate 0.1.0 by osamman (22 April 2026): https://www.nuget.org/packages/SaudiPlate | secondary (code) | Independent implementation of the same mapping (writes ي for V) and Arabic-Indic digit normalization |
| 9 | El-Sherbeeny, A. M., and Park, W.-H. (King Saud University), "Ergonomic Evaluation of Vehicle License Plates used in Saudi Arabia", Proc. 3rd European IEOM Conference, Pilsen, July 2019: https://ieomsociety.org/pilsen2019/papers/550.pdf | academic | Up to 4 numbers and 3 letters; Latin added in the 2007 series; strip colours (white private, grey import/export, blue commercial, yellow public, green diplomatic plus C.D.); motorcycle plate Arabic-only, up to 2 letters and 3 numbers |
| 10 | Alfehaid, R. K., Almutairi, S. M., and Ul Haq, Q. E. (Naif Arab University for Security Sciences), "A Deep Learning Based Approach for License Plate Recognition", JISCR 8(2):167–177, 2025, doi:10.26735/TKIP7914: https://journals.nauss.edu.sa/index.php/JISCR/article/view/3687 | academic | 27 OCR classes (10 digits plus 17 Latin letters); English → Arabic mapping layer; left-to-right output "6720BSJ" |
| 11 | ksaplate.com guides: "Arabic Letters on Saudi License Plates: Complete Guide to All 17 Letters" https://ksaplate.com/blog/arabic-letters-saudi-license-plates-complete-guide ; "How to Read a Saudi License Plate" https://ksaplate.com/blog/how-to-read-a-saudi-license-plate ; "Saudi Licence Plate Colours" https://ksaplate.com/blog/saudi-license-plate-types-colors-complete-guide | snippet (the fetch was reset) | 17 letters; mapping chosen for uniqueness, not phonetics; digits left, letters right |
| 12 | Syarah (English), "Types of Number Plates in Saudi Arabia": https://syarah.com/carsguide/en/types-number-plates-saudi-arabia/ ; ksaexpats.com, "Saudi Arabia vehicle registration plates" and its plate-fee page: https://ksaexpats.com/saudi-arabia-vehicle-registration-plates/ , https://ksaexpats.com/saudi-arabia-vehicle-registration-plate-fee | snippet | Mapping rationale; colour list; fee table (export, public works, temporary) |
| 13 | Search-summary-only sources on excluded letters and the 2009 ban: abuosama.com (الحروف الممنوعة في اللوحات السعودية) https://abuosama.com/الحروف-الممنوعة-في-اللوحات-السعودية/ ; khdmatsaudi.com https://khdmatsaudi.com/حروف-اللوحات-السعودية-الممنوعة/ ; tpms-ksa.com blog ; China Daily, 13 April 2009, https://language.chinadaily.com.cn/news/2009-04/13/content_7672343.htm (404 on fetch) ; Autocar https://www.autocar.co.uk/node/31845 ; almuraba.net plate articles https://www.almuraba.net/?p=99 | snippet | Excluded letters and reasons; 2009 ban list (USA, BUT, BAD, BAR), about 90,000 plates, Al-Watan as the origin; old series nearly exhausted |
| 14 | Wikimedia Commons, "Saudi Arabia license plate 2014 North American size.JPG": https://commons.wikimedia.org/wiki/File:Saudi_Arabia_license_plate_2014_North_American_size.JPG | photo | ٧٤٠٣ / 7403, ا و ر over R U A |
| 15 | Wikimedia Commons, "Saudi Arabia licence plate right side KSA pre-2014.jpg": https://commons.wikimedia.org/wiki/File:Saudi_Arabia_licence_plate_right_side_KSA_pre-2014.jpg | photo | ٠٥٢٨ / 0528 with ٠ on the left; ص و ل over L U X |
| 16 | Wikimedia Commons, "Saudi Arabia license plate KSA.jpg": https://commons.wikimedia.org/wiki/File:Saudi_Arabia_license_plate_KSA.jpg | photo | ٦٢٥١ / 6251; أ ح ع over E J A (alef printed with hamza) |
| 17 | Wikimedia Commons, "Saudi Arabia license plate 2014 European size.jpg": https://commons.wikimedia.org/wiki/File:Saudi_Arabia_license_plate_2014_European_size.jpg | photo | Centre strip; ح ق ا over A G J |
| 18 | Wikimedia Commons, "SAUDI ARABIA, c.2000's -EXPORT PLATE - Flickr - woody1778a.jpg": https://commons.wikimedia.org/wiki/File:SAUDI_ARABIA,_c.2000%27s_-EXPORT_PLATE_-_Flickr_-_woody1778a.jpg | photo | ا ب ح / JBA 3690; grey strip with ◀ on a plate labelled export |
| 19 | Wikimedia Commons, "Saudi Arabia - License Plate - Private.png", plus the Taxi, Commercial, Diplomatic and Temporary renderings in https://commons.wikimedia.org/wiki/Category:License_plates_of_Saudi_Arabia | reference (rendering) | ح ن ط over T N J; strip colour and symbol per type as drawn by the uploader |
| 20 | Automatic Recognition and Localization of Saudi License Plates (ResearchGate, figure page): https://www.researchgate.net/publication/287234079_Automatic_Recognition_and_Localization_of_Saudi_License_Plates | snippet (403 on fetch) | "each Arabic character is aligned with its corresponding English character … The Arabic character is always on top" |
| 21 | Asharq Al-Awsat, "السعودية: 5 شعارات يمكن وضعها على لوحة المركبة" (2022), as cited by [3]: https://aawsat.com/home/article/3488436/ | reference (via [3]) | Five optional emblem designs; SAR 800 |
| 22 | Saudipedia, "Vehicles License Plates in Saudi Arabia" (page dated 19 April 2026): https://saudipedia.com/en/vehicles-license-plates-in-saudi-arabia | reference (state-run) | Plate categories; front and rear plates; emblem plates (2022); digital plate wallet on Absher (2024); auctions on Absher |
| 23 | Wikimedia Commons, "177 SD - Saudi motorcycle in Liechtenstein.jpg": https://commons.wikimedia.org/wiki/File:177_SD_-_Saudi_motorcycle_in_Liechtenstein.jpg | photo | Motorcycle plate: Arabic only, د س ١٧٧, with السعودية above |
| 24 | Absher, vehicle ownership transfer (مبايعة المركبات): https://www.absher.sa/vot | snippet | Uses the type names خصوصي and نقل خاص |
| 25 | ANPR.software, "We rebuilt Arabic reading for Saudi plates": https://anpr.software/blog/ksa-ocr-accuracy | secondary | 17-letter one-to-one Latin alphabet; Oman's H is Saudi J and Oman's M is Saudi Z; Qatari, Kuwaiti and Bahraini plates have no letters |
| 26 | Olav's close-up photos, http://www.olavsplates.com/foto_k/ : ksa_4464hxb_close.jpg, ksa_1811lkr_close.jpg, ksa_2020vjr_close.jpg, ksa_1axs_close.jpg | photo | ه↔H, ك↔K, dotless ى↔V on real plates; a single unpadded digit (1 AXS); blue strip with ▼; vertical pairing |

**Tried and unavailable**

- **BBC News**, "Saudis ban 'lewd' number plates", 12 April 2009 (http://news.bbc.co.uk/2/hi/7995865.stm). The fetch was blocked. Its content is known through [2].
- **web.archive.org** copies of isaudi.info and almnsa.com, cited by [3]. The fetch was blocked.
- **KFUPM eprint 10477**, "Identification of Saudi Arabian License Plates". It returned HTTP 410.
- **Saudipedia (Arabic) article 17062**. It returned HTTP 404.
- **Not searched.** The session's search budget ran out before these could be searched: SASO and GSO plate standards, the Bureau of Experts copy of the Traffic Law regulations (laws.boe.gov.sa), and the MoI and Moroor pages.

#### Plate research notes

**On authority.** No Moroor (General Department of Traffic), Absher, MoI, SASO or GSO document giving the letter table or the plate layout could be found. The only primary legal text located is the Traffic Law Executive Regulations [1], which define plate types but not letters or colours. Everything else below rests on several independent secondary sources, plus direct inspection of photographs of real plates [14–19]. The photographs are the strongest evidence for layout and order. The web-search budget ran out before searches for SASO/GSO standards and the Bureau of Experts copy of the regulations could run, so those remain open.

#### 1. The 17 letters and the Latin mapping

| Arabic | Latin | [2] en.wiki | [3] ar.wiki | [5] Syarah | [6] Carsvid | [7] Matriculas | [8] NuGet SaudiPlate | Photos |
|---|---|---|---|---|---|---|---|---|
| ا | A | ✓ | ✓ | ✓ (أ) | ✓ (أ) | ✓ | ✓ | RUA, EJA (أ on plate), AGJ, JBA |
| ب | B | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | JBA |
| ح | J | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | EJA, AGJ, JBA, TNJ |
| د | D | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | motorcycle د س (Arabic only) |
| ر | R | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | RUA |
| س | S | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | motorcycle د س |
| ص | X | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | LUX |
| ط | T | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | TNJ |
| ع | E | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | EJA |
| ق | G | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | AGJ |
| ك | K | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | LKR [26] |
| ل | L | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | LUX |
| م | Z | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | — |
| ن | N | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | TNJ |
| ه | H | ✓ (هـ) | ✓ (هـ) | ✓ (هـ) | ✓ (هـ) | ✓ (هـ) | ✓ (ه) | HXB [26] |
| و | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | RUA, LUX |
| ى | V | ✓ (ى) | ✓ (ى) | ✓ (ى) | ✓ (ى) | ✓ (ى) | ✓ but written ي | VJR [26], dotless on the plate |

- Every pair agrees in at least six sources.
- 16 of the 17 pairs are also confirmed on photographed plates. Only م↔Z was not in any photo.
- The letter count of 17 is also confirmed independently:
  - The NAUSS ALPR paper [10] has 27 OCR classes, which is 10 digits plus 17 Latin letters.
  - The ksaplate.com guide title [11] says 17 letters.
- The olavsplates captions [4] transliterate with the same mapping: ص→X in "SJX", ح→J in "BKJ", ق→G in "GX" and ى→V in "VS".

**Glyph forms.** The tables write ه as **هـ**, with a tatweel so it reads as a letter and not as ٥, and ى as dotless **ى**. One photographed plate prints alef as **أ** [16]. The module stores the base letters ا, ه and ى, accepts the variants, and displays ه as هـ.

**Why the mapping is not phonetic.** ح→J, ص→X, م→Z, ع→E and ق→G look arbitrary. Secondary sources [11][12] explain that each Arabic letter needs a unique Latin letter. Wikipedia [2] notes that "the transliteration is not always correct." No official rationale was found.

#### 2. Letters never used

- **Arabic.** ت ث ج خ ذ ز ش ض ظ غ ف (11). Source: Carsvid [6], and the search summaries of abuosama.com and khdmatsaudi.com [13]. Also excluded: ي (the plate uses dotless ى), and ء, ؤ and ة, which are not letters of the set.
- **Reasons given (secondary sources only):**
  - To avoid visual confusion when plates are worn, dirty or seen from a distance, since the dots are what tells these letters apart. Bolt holes can also change a letter's shape.
  - Some letters have more than one possible Latin equivalent.
  - Some combinations could spell offensive words.
- **Structural observation (derived here, not sourced).** Each excluded letter differs from a kept letter only by dots: ب/ت/ث, ح/ج/خ, د/ذ, ر/ز, س/ش, ص/ض, ط/ظ, ع/غ, ق/ف. The module uses exactly these pairs for its "did you mean" suggestions.
- **Latin.** C F I M O P Q W Y never appear, because they are simply not in the mapping. No source gives a reason. Avoiding I/O, which look like 1/0, is a plausible reason but is unsourced.
- **Banned combinations.** In April 2009 the authorities banned some combinations whose Latin reading spelled offensive or unwanted words, and about 90,000 plates were replaced. Sources: BBC via Wikipedia [2][3]; Al-Watan via China Daily and Autocar search summaries [13]. Reported examples are USA, BUT, BAD, BAR, SEX and ASS. The examples are Latin words read off the printed row, which confirms that people read the Latin row left to right as a word. The full list isn't public, so an app should not try to enforce it.

#### 3. Digits

- **Count.** Plates have 1 to 4 digits [2][3][10]. The KSU ergonomics paper [9] says "up to four numbers and three letters."
- **Two scripts.** The Arabic row uses Arabic-Indic ٠-٩ and the Latin row 0-9. Every photo shows the two rows in the same left-to-right order, for example ٧٤٠٣ over 7403.
- **Leading zeros.** Standard plates show 4 digits, zero-padded [2][7]. Olav [4] says "since 2009 leading zeroes may be omitted" (example `1 AXS`). Personalised plates have 1–3 digits, "with or without zero padding" [2].
- **Inference.** The module treats `0528` and `528` as the same number, keeps what was typed for display, and rejects 0. No source shows a plate numbered 0, and none says whether `0001` and `1` are distinct registrations.

#### 4. Layout and reading order

Direct inspection of ten images [14–19][26]:

| Image | Arabic row, visually left → right | Latin row | Arabic reading order (R→L) |
|---|---|---|---|
| [14] US size, 2014 | ٧٤٠٣ \| ر و ا | 7403 \| R U A | ا و ر |
| [15] KSA strip, pre-2014 long | ٠٥٢٨ \| ل و ص | 0528 \| L U X | ص و ل |
| [16] KSA photo (Toyota), US size | ٦٢٥١ \| ع ح أ | 6251 \| E J A | أ ح ع |
| [17] EU size, 2014 (centre strip) | ٤٧٣٤ \| ا ق ح | 4734 \| A G J | ح ق ا |
| [18] Export plate (grey strip, ◀) | ٣٦٩٠ \| ح ب ا | 3690 \| J B A | ا ب ح |
| [19] Commons "Private" rendering | ٧٦٥٣ \| ط ن ح | 7653 \| T N J | ح ن ط |
| [26] Olav, 4464 HXB (2013 style, centre strip) | ٤٤٦٤ \| ه ص ب | 4464 \| H X B | ب ص ه |
| [26] Olav, 1811 LKR (2022 optional emblem style) | ١٨١١ \| ل ك ر | 1811 \| L K R | ر ك ل |
| [26] Olav, 2020 VJR | ٢٠٢٠ \| ى ح ر | 2020 \| V J R | ر ح ى |
| [26] Olav, 1 AXS (blue strip ▼, private transport) | ١ \| ا ص س | 1 \| A X S | س ص ا |

Conclusions:

- **Position.** Digits are in the left block and letters in the right block. The Arabic row is on top and the Latin row below. Matriculas [7] and the El-Sherbeeny paper [9] agree.
- **Pairing.** Each Arabic letter is vertically above its own Latin twin. A Saudi ALPR paper (ResearchGate search snippet [20]) says the same: "each Arabic character is aligned with its corresponding English character … The Arabic character is always on top."
- **The consequence.** Arabic read right to left (ا ب ح) and Latin read left to right (JBA) are reverse sequences. So "أ ب ح ١٢٣٤" corresponds to "1234 JBA"; plate [18] is literally ا ب ح / JBA. To be precise, the *visual* order of the two rows is the same column by column, and only the *reading* direction differs.
- **Text forms.**
  - Arabic logical text "ا ب ح 3690" rendered RTL puts the letters on the right with ا rightmost, and the digits on the left. That matches the plate.
  - Latin "3690 JBA" rendered LTR also matches the plate.
  - Both are wrapped in isolates (RLI…PDI or LRI…PDI). That keeps their internal order in any surrounding direction, which was verified in Chromium.
- **Strip.** The strip carries KSA, السعودية, the emblem and the type symbol. It sat on the right side until about 2014, and is in the centre on the long EU-size plate [2][7]. The "KSA" text went from vertical to horizontal around 2014 [2].
- **Sizes conflict.**
  - en.wiki says 335×155 mm for the US size and 550×110 mm for the EU size, and its infobox says 520×110 mm [2].
  - Matriculas says 305×153 mm and 520×113 mm [7].
  - Not needed for software.
- **Optional emblem designs since 2022.** There are five, with emblems such as Vision 2030, the swords and palm, Diriyah and Hegra. They cost SAR 800 via Absher [3][21] and don't change the letters or digits.

#### 5. Plate types and colours

Plate types come from the Traffic Law Executive Regulations, art. 7/1 [1] (primary):

- private (up to 8 seats, unpaid)
- private transport, light or heavy (split at 3,500 kg)
- private bus, small or large (split at 15 passengers)
- public transport, light or heavy
- public bus, small or large
- taxi
- diplomatic, consular, and regional or international bodies
- temporary
- public works (heavy machinery, mobile and agricultural equipment)
- export
- motorcycle
- historical or vintage

Art. 7/2/3 requires the plate to show the registration type. Art. 8/1/2 requires the plate to match the registration type. Art. 8/8 allows a plate to move between vehicles only within the same type. Saudipedia [22] lists the same categories.

Strip colour and symbol:

| Type | en.wiki [2] / ar.wiki [3] | Matriculas [7] | KSU paper [9] | Olav [4] | Commons images |
|---|---|---|---|---|---|
| Private | white, circle | white, circle | white | white panel, black circle | white, ● |
| Commercial / private transport | blue, ▼ ("commercial") | blue, ▼ ("private transport") | blue ("commercial") | blue, triangle ("private transport") | blue, ▼ ("Commercial") |
| Public transport / taxi | yellow, ▲ | yellow, ▲ | yellow ("public") | — | yellow, ▲ ("Taxi") |
| Diplomatic | green, no symbol, emblem in white box | green, **right arrow**, "C.D." on top | green, "C.D." | — | green, no symbol |
| Grey / silver, ◀ | **temporary** | **export** | **import/export** | — | file named "Temporary"; a real photo named "EXPORT PLATE" [18] |

The Syarah article [5] contradicts itself. One section gives white = private, blue = commercial, green = diplomatic, yellow = public and silver = temporary. A later section gives blue = private, red = diplomatic and green = government. That later section is treated as an error.

The module shows the grey strip with ◀ for both temporary and export. Colours for private bus, public bus, public works, motorcycle and vintage plates are unsourced and left neutral (`strip: null`).

**Formats.**

- Every current car type uses 3 letters and 1–4 digits.
- Diplomatic plates add "C.D." [7][9]. Matriculas says the last letter is usually D and the first two letters encode the mission, but the codes aren't public.
- Motorcycle plates are smaller and Arabic-only, with up to 2 letters and up to 3 digits. Olav [4] puts the 3-digit limit at roughly 2002–2020, and the KSU paper [9] and a Commons photo [23] (د س ١٧٧) agree. Olav implies changes after about 2020, but no current motorcycle format was found. The module allows 1–2 letters and 1–4 digits for motorcycles, and derives a Latin form even though the plate shows none.

**What a registration form must ask.** It asks for the type, letters and digits. Type is needed because it is part of a plate's legal identity and decides the format.

#### 6. Older formats

- **1996–2007.** Arabic only, 3 letters and 3 digits, black on white [4][7]. Same letter set: the olavsplates examples ا ا د, س ح ص and ب ك ح are all within the 17. Olav lists them as "former issues, still valid," so validation must accept 3 digits. It does, since the rule is 1–4.
- **Before 1996 (from about 1978).** Numeric only, for example the 6-digit `297497`, where the first digits encode the region. Olav lists these as obsolete and no longer valid. Earlier plates from the 1950s–70s had up to 7 digits and the city name [2][3][9]. They are not supported.
- **Background colours.** Before 2007 the whole plate background carried the type colour. Now only the strip does [2][7].

#### 7. Disagreements and conventions to know

1. **Which order to write the Latin form in.** Modern sources quote the printed row left to right: "2020 VJR", "LUX", the "BAD"/"BAR" ban list, and the NAUSS ALPR output "6720BSJ" [4][10][13]. But Olav transliterates the old Arabic-only plates in Arabic reading order ("AAD 387"), and a Commons file names the Arabic-only motorcycle plate د س as "SD", which is visual order. The module standardizes on the printed-row order, because that is what a non-Arabic reader and ALPR cameras produce.
2. **The silver/grey ◀ strip.** Wikipedia says temporary; Matriculas, the KSU paper and a real export photo say export (see §5).
3. **Diplomatic symbol.** Wikipedia and the Commons rendering show no symbol; Matriculas says a right arrow.
4. **Blue strip name.** Some sources call it "commercial" (Wikipedia, KSU), others "private transport" (Olav, Matriculas). The regulations' type is نقل خاص (private transport) [1], and the Absher transfer page uses the same term [24].
5. **Zero padding.** Matriculas says Arabic pads "on the right." Photo [15] shows ٠٥٢٨ with ٠ on the **left**, the same as the Latin row, so Matriculas is wrong here.
6. **ى or ي.** Most tables and the plates use dotless ى. The NuGet library [8] uses ي. Both are accepted on input; ى is the stored and displayed form.
7. **Sizes and strip date.** These conflict between en.wiki's body and infobox, and between en.wiki and Matriculas (§4).
8. **Syarah's claim that a two-letter code shows the registration region [5].** No other source supports it, and it conflicts with the sequential series. Ignored.
9. **Old-plate letters.** A 2023 news search summary says the old series was nearly used up, with only و and ي left. That also suggests ي/ى was in the old set. The plate guidance does not rely on it.

#### 8. Not found or not verified

- No official MoI, Moroor or Absher letter table, and no SASO or GSO plate standard. The searches for SASO/GSO and the Bureau of Experts were cut off by the session's search budget.
- No source on whether plate numbers are unique across registration types. That is why the key includes the type.
- No current (post-2020) motorcycle plate format.
- No source for the colours of private bus, public bus, public works and vintage plates.

### Arabic UI

- SAMA riyal symbol page, guidelines PDF and SVG download; Unicode 17.0 UnicodeData; CLDR `ar-SA` data; `Intl` probes in Bun 1.4.2 and Chromium (2026-10-19). URLs are in `../references/localization/arabic-ui.md`.
- Font support for U+20C1 was checked on 2026-10-19 against common Arabic web-font packages (their Arabic subsets stop before U+20C1) and a Linux noto-fonts 2026.09 package (Noto Naskh Arabic 2.021 includes it).

## Common AI mistakes to avoid

- [ ] Citing a vendor blog or law-firm summary as if it were the regulation.
- [ ] Treating a government portal, login screen or API page as proof of access, an SLA or an integration.
- [ ] Freezing a fee, threshold, holiday date or wave deadline that the source says changes.
- [ ] Resolving a disagreement silently instead of recording it.

## Verify

Re-fetch laws, circulars, fees, thresholds, holiday dates, officeholders, provider support and statistics for every consequential use. Re-probe `Intl` behaviour after runtime upgrades. This skill maps authorities and engineering questions; it doesn't give legal, tax or compliance opinions. As of 2026.

## Sources

- Bureau of Experts: https://laws.boe.gov.sa/ ; Umm al-Qura gazette: https://uqn.gov.sa/
- SDAIA data-protection platform: https://dgp.sdaia.gov.sa/wps/portal/pdp/home/
- SAMA Rulebook: https://rulebook.sama.gov.sa/en ; ZATCA: https://zatca.gov.sa/en/ ; CST: https://www.cst.gov.sa/en ; DGA: https://dga.gov.sa/en
- GASTAT: https://www.stats.gov.sa/en ; GAMR: https://gmedia.gov.sa/en ; Ministry of Hajj and Umrah: https://haj.gov.sa/en
