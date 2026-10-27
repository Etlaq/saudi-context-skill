# Fields: lists

Bilingual option lists for Saudi forms.

## Defaults

- Store the stable `id` (ISO code where one exists) and show the label in the UI language. Labels change with language and renames.
- Arabic nationality labels agree with the person's gender when it is known (سعودي / سعودية).

## Core knowledge

### Regions

The 13 administrative regions by ISO 3166-2:SA (there is no SA-13). What each region and city is known for: `../../core/country-primer.md`. The postal first digit is an **unofficial** mapping: a soft hint only.

| ID | Arabic | English | Capital | Postal first digit |
|---|---|---|---|---|
| `SA-01` | منطقة الرياض | Riyadh | riyadh | 1 |
| `SA-02` | منطقة مكة المكرمة | Makkah | makkah | 2 |
| `SA-03` | منطقة المدينة المنورة | Madinah | madinah | 4 |
| `SA-04` | المنطقة الشرقية | Eastern Province | dammam | 3 |
| `SA-05` | منطقة القصيم | Al-Qassim | buraydah | 5 |
| `SA-06` | منطقة حائل | Hail | hail | 5 |
| `SA-07` | منطقة تبوك | Tabuk | tabuk | 4 |
| `SA-08` | منطقة الحدود الشمالية | Northern Borders | arar | 7 |
| `SA-09` | منطقة جازان | Jazan | jazan | 8 |
| `SA-10` | منطقة نجران | Najran | najran | 6 |
| `SA-11` | منطقة الباحة | Al-Bahah | al-bahah | 6 |
| `SA-12` | منطقة الجوف | Al-Jawf | sakaka | 7 |
| `SA-14` | منطقة عسير | Asir | abha | 6 |

### Cities

A curated starter list of major cities; fetch SPL's full list with an SPL API key. Spellings follow SPL and GASTAT where they agree.

| ID | Arabic | English | Region |
|---|---|---|---|
| `riyadh` | الرياض | Riyadh | `SA-01` |
| `al-kharj` | الخرج | Al-Kharj | `SA-01` |
| `ad-dawadmi` | الدوادمي | Ad-Dawadmi | `SA-01` |
| `al-majmaah` | المجمعة | Al-Majmaah | `SA-01` |
| `makkah` | مكة المكرمة | Makkah | `SA-02` |
| `jeddah` | جدة | Jeddah | `SA-02` |
| `taif` | الطائف | Taif | `SA-02` |
| `al-qunfudhah` | القنفذة | Al-Qunfudhah | `SA-02` |
| `madinah` | المدينة المنورة | Madinah | `SA-03` |
| `yanbu` | ينبع | Yanbu | `SA-03` |
| `al-ula` | العلا | AlUla | `SA-03` |
| `dammam` | الدمام | Dammam | `SA-04` |
| `khobar` | الخبر | Al-Khobar | `SA-04` |
| `dhahran` | الظهران | Dhahran | `SA-04` |
| `al-ahsa` | الأحساء | Al-Ahsa | `SA-04` |
| `jubail` | الجبيل | Jubail | `SA-04` |
| `qatif` | القطيف | Qatif | `SA-04` |
| `hafar-al-batin` | حفر الباطن | Hafar Al-Batin | `SA-04` |
| `buraydah` | بريدة | Buraydah | `SA-05` |
| `unaizah` | عنيزة | Unaizah | `SA-05` |
| `ar-rass` | الرس | Ar-Rass | `SA-05` |
| `hail` | حائل | Hail | `SA-06` |
| `tabuk` | تبوك | Tabuk | `SA-07` |
| `arar` | عرعر | Arar | `SA-08` |
| `rafha` | رفحاء | Rafha | `SA-08` |
| `jazan` | جازان | Jazan | `SA-09` |
| `najran` | نجران | Najran | `SA-10` |
| `al-bahah` | الباحة | Al-Bahah | `SA-11` |
| `sakaka` | سكاكا | Sakaka | `SA-12` |
| `al-qurayyat` | القريات | Al-Qurayyat | `SA-12` |
| `abha` | أبها | Abha | `SA-14` |
| `khamis-mushait` | خميس مشيط | Khamis Mushait | `SA-14` |
| `bisha` | بيشة | Bisha | `SA-14` |

### Gender

| ID | Arabic | English | ICAO (passport MRZ) |
|---|---|---|---|
| `male` | ذكر | Male | M |
| `female` | أنثى | Female | F |

### Nationalities

ISO 3166-1 alpha-2 as the ID, with GASTAT's country code. Country names follow GASTAT's National Code of Countries and Nationalities (2017) except deliberate short forms: Arabic إندونيسيا, إثيوبيا, سريلانكا, المملكة المتحدة; English Syria, Türkiye, United States, Palestine, United Kingdom. The nationality adjectives are curated: no official Saudi list was found. Take names from this list, not a runtime display-name API. Those vary by engine and give "Palestinian Territories" where GASTAT says دولة فلسطين / Palestine.

| ID | Alpha-3 | GASTAT | Country (Arabic) | Country (English) | Nationality (m / f) | Nationality (English) |
|---|---|---|---|---|---|---|
| `SA` | SAU | 1 | المملكة العربية السعودية | Saudi Arabia | سعودي / سعودية | Saudi |
| `BH` | BHR | 2 | مملكة البحرين | Bahrain | بحريني / بحرينية | Bahraini |
| `KW` | KWT | 3 | الكويت | Kuwait | كويتي / كويتية | Kuwaiti |
| `OM` | OMN | 4 | سلطنة عمان | Oman | عماني / عمانية | Omani |
| `QA` | QAT | 5 | قطر | Qatar | قطري / قطرية | Qatari |
| `AE` | ARE | 6 | الإمارات العربية المتحدة | United Arab Emirates | إماراتي / إماراتية | Emirati |
| `DZ` | DZA | 7 | الجزائر | Algeria | جزائري / جزائرية | Algerian |
| `KM` | COM | 8 | جزر القمر | Comoros | قمري / قمرية | Comorian |
| `DJ` | DJI | 9 | جيبوتي | Djibouti | جيبوتي / جيبوتية | Djiboutian |
| `EG` | EGY | 10 | مصر | Egypt | مصري / مصرية | Egyptian |
| `IQ` | IRQ | 11 | العراق | Iraq | عراقي / عراقية | Iraqi |
| `JO` | JOR | 12 | الأردن | Jordan | أردني / أردنية | Jordanian |
| `LB` | LBN | 13 | لبنان | Lebanon | لبناني / لبنانية | Lebanese |
| `LY` | LBY | 14 | ليبيا | Libya | ليبي / ليبية | Libyan |
| `MR` | MRT | 15 | موريتانيا | Mauritania | موريتاني / موريتانية | Mauritanian |
| `MA` | MAR | 16 | المغرب | Morocco | مغربي / مغربية | Moroccan |
| `PS` | PSE | 17 | دولة فلسطين | Palestine | فلسطيني / فلسطينية | Palestinian |
| `SO` | SOM | 18 | الصومال | Somalia | صومالي / صومالية | Somali |
| `SD` | SDN | 19 | السودان | Sudan | سوداني / سودانية | Sudanese |
| `SY` | SYR | 20 | الجمهورية العربية السورية | Syria | سوري / سورية | Syrian |
| `TN` | TUN | 21 | تونس | Tunisia | تونسي / تونسية | Tunisian |
| `YE` | YEM | 22 | اليمن | Yemen | يمني / يمنية | Yemeni |
| `AF` | AFG | 23 | أفغانستان | Afghanistan | أفغاني / أفغانية | Afghan |
| `BD` | BGD | 26 | بنغلاديش | Bangladesh | بنغلاديشي / بنغلاديشية | Bangladeshi |
| `ID` | IDN | 37 | إندونيسيا | Indonesia | إندونيسي / إندونيسية | Indonesian |
| `IR` | IRN | 38 | إيران | Iran | إيراني / إيرانية | Iranian |
| `MY` | MYS | 41 | ماليزيا | Malaysia | ماليزي / ماليزية | Malaysian |
| `NG` | NGA | 46 | نيجيريا | Nigeria | نيجيري / نيجيرية | Nigerian |
| `PK` | PAK | 47 | باكستان | Pakistan | باكستاني / باكستانية | Pakistani |
| `TR` | TUR | 53 | تركيا | Türkiye | تركي / تركية | Turkish |
| `UG` | UGA | 55 | أوغندا | Uganda | أوغندي / أوغندية | Ugandan |
| `CN` | CHN | 61 | الصين | China | صيني / صينية | Chinese |
| `IN` | IND | 64 | الهند | India | هندي / هندية | Indian |
| `NP` | NPL | 72 | نيبال | Nepal | نيبالي / نيبالية | Nepali |
| `PH` | PHL | 73 | الفلبين | Philippines | فلبيني / فلبينية | Filipino |
| `LK` | LKA | 75 | سريلانكا | Sri Lanka | سريلانكي / سريلانكية | Sri Lankan |
| `TH` | THA | 77 | تايلاند | Thailand | تايلاندي / تايلاندية | Thai |
| `ER` | ERI | 88 | إريتريا | Eritrea | إريتري / إريترية | Eritrean |
| `ET` | ETH | 89 | إثيوبيا | Ethiopia | إثيوبي / إثيوبية | Ethiopian |
| `KE` | KEN | 91 | كينيا | Kenya | كيني / كينية | Kenyan |
| `FR` | FRA | 119 | فرنسا | France | فرنسي / فرنسية | French |
| `GB` | GBR | 137 | المملكة المتحدة | United Kingdom | بريطاني / بريطانية | British |
| `CA` | CAN | 167 | كندا | Canada | كندي / كندية | Canadian |
| `US` | USA | 197 | الولايات المتحدة الأمريكية | United States | أمريكي / أمريكية | American |

### NPHIES patient identifier types

The NPHIES ValueSet `http://nphies.sa/terminology/ValueSet/patient-identifier-type` version 1.0.0 (Healthcare Financial Services IG, Edition 1, v1.0.0 STU) has exactly these seven codes. Send the `system` with the `code`. Check the IG version the payer's NPHIES environment runs before upgrading. Member ID and policy number limits: `sector-records.md`.

| Code | System | Arabic | English (ValueSet display) |
|---|---|---|---|
| `NI` | `http://terminology.hl7.org/CodeSystem/v2-0203` | هوية وطنية | National unique individual identifier |
| `PRC` | `http://terminology.hl7.org/CodeSystem/v2-0203` | إقامة | Permanent Resident Card Number (Iqama) |
| `PPN` | `http://terminology.hl7.org/CodeSystem/v2-0203` | جواز سفر | Passport number |
| `VP` | `http://terminology.hl7.org/CodeSystem/v2-0203` | تصريح زيارة | Visitor Permit |
| `MR` | `http://terminology.hl7.org/CodeSystem/v2-0203` | رقم الملف الطبي | Medical record number |
| `BN` | `http://nphies.sa/terminology/CodeSystem/patient-identifier-type` | رقم الحدود | Border Number |
| `DP` | `http://nphies.sa/terminology/CodeSystem/patient-identifier-type` | نازح | Displaced person |

The Arabic labels are translations made here, not ValueSet displays. ZATCA buyer and seller ID schemes (`TIN`, `CRN`, `NAT`, `IQA`, `PAS`, `OTH`…) are a different list for invoices, not patient identifiers: `../../compliance/tax-einvoicing.md`.

### University grades

Unified Undergraduate Study and Examinations Regulation (Council of Universities Affairs, 1444/9/1), Art. 38 and Annex 1. Each university picks the 5- or 4-point scale: store the scale with the GPA. A percentage gets the first grade whose minimum it reaches.

| Code | Arabic code | Arabic label | English label | Min % | 5-point | 4-point |
|---|---|---|---|---|---|---|
| A+ | أ+ | ممتاز مرتفع | Exceptional | 95 | 5.0 | 4.0 |
| A | أ | ممتاز | Excellent | 90 | 4.75 | 3.75 |
| B+ | ب+ | جيد جدًا مرتفع | Superior | 85 | 4.5 | 3.5 |
| B | ب | جيد جدًا | Very Good | 80 | 4.0 | 3.0 |
| C+ | ج+ | جيد مرتفع | Above Average | 75 | 3.5 | 2.5 |
| C | ج | جيد | Good | 70 | 3.0 | 2.0 |
| D+ | د+ | مقبول مرتفع | High Pass | 65 | 2.5 | 1.5 |
| D | د | مقبول | Pass | 60 | 2.0 | 1.0 |
| F | هـ | راسب | Fail | 0 | 1.0 | 0 |

The F row's Arabic code is heh with a tatweel, the shape Saudi transcripts print for a fail grade. Keep the code as the document shows it, and do not read it as the Hijri-year abbreviation, which uses the same glyph (`../../language/glossary.md`). Tatweel is otherwise logos and display art only (`../../language/copywriting.md`); a verbatim document code is the exception.

Graduation classification (Art. 37), lower bounds inclusive:

| Classification | 5-point GPA | 4-point GPA |
|---|---|---|
| ممتاز / Excellent | 4.50 | 3.50 |
| جيد جدًا / Very Good | 3.75 | 2.75 |
| جيد / Good | 2.75 | 1.75 |
| مقبول / Pass | 2.00 | 1.00 |
| دون الحد الأدنى / Below the minimum | below 2.00 | below 1.00 |

## Check before delivering

- [ ] The city list is treated as a curated starter.

## Sources

Extend these lists from the issuing source: SPL (cities, districts), GASTAT (countries), the NPHIES ValueSet.

- ISO 3166-2:SA; GASTAT National Code of Countries and Nationalities (2017).
- NPHIES ValueSet `patient-identifier-type` 1.0.0: https://portal.nphies.sa/ig/ValueSet-patient-identifier-type.html
- Unified Undergraduate Study and Examinations Regulation (1444), Art. 37–38 and Annex 1.
- Full record: `research/sources-and-research.md`.
