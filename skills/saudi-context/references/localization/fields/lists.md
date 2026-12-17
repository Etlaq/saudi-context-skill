# Fields: lists

Bilingual option lists for Saudi forms (regions, cities, gender, NPHIES IDs, university grades).
Nationalities list: [nationalities](nationalities.md).

## Defaults

- Store the stable ID; display the label in the selected UI language.

## Core knowledge

### Regions and cities

Saudi Arabia has 13 administrative regions under ISO 3166-2:SA (no `SA-13`).
See [region descriptions](../../core/country-primer.md). Treat the first postal digit as an **unofficial** hint. Cities
below are a curated starter list (SPL/GASTAT spellings; fetch SPL's full list with an API
key). Al-Ahsa is a governorate. Keep its ID for older records and use the actual city for delivery.

| ID | Arabic | English | Capital | Postal | Starter cities (`id`: Arabic / English) |
|---|---|---|---|---|---|
| `SA-01` | الرياض | Riyadh | `riyadh` | 1 | `riyadh`: الرياض/Riyadh, `al-kharj`: الخرج/Al-Kharj, `ad-dawadmi`: الدوادمي/Ad-Dawadmi, `al-majmaah`: المجمعة/Al-Majmaah |
| `SA-02` | مكة المكرمة | Makkah | `makkah` | 2 | `makkah`: مكة المكرمة/Makkah, `jeddah`: جدة/Jeddah, `taif`: الطائف/Taif, `al-qunfudhah`: القنفذة/Al-Qunfudhah |
| `SA-03` | المدينة المنورة | Madinah | `madinah` | 4 | `madinah`: المدينة المنورة/Madinah, `yanbu`: ينبع/Yanbu, `al-ula`: العلا/AlUla |
| `SA-04` | الشرقية | Eastern Province | `dammam` | 3 | `dammam`: الدمام/Dammam, `khobar`: الخبر/Al-Khobar, `dhahran`: الظهران/Dhahran, `al-ahsa`: الأحساء/Al-Ahsa (gov.), `al-hofuf`: الهفوف/Al-Hofuf, `jubail`: الجبيل/Jubail, `qatif`: القطيف/Qatif, `hafar-al-batin`: حفر الباطن/Hafar Al-Batin |
| `SA-05` | القصيم | Al-Qassim | `buraydah` | 5 | `buraydah`: بريدة/Buraydah, `unaizah`: عنيزة/Unaizah, `ar-rass`: الرس/Ar-Rass |
| `SA-06` | حائل | Hail | `hail` | 5 | `hail`: حائل/Hail |
| `SA-07` | تبوك | Tabuk | `tabuk` | 4 | `tabuk`: تبوك/Tabuk, `duba`: ضباء/Duba, `umluj`: أملج/Umluj |
| `SA-08` | الحدود الشمالية | Northern Borders | `arar` | 7 | `arar`: عرعر/Arar, `rafha`: رفحاء/Rafha |
| `SA-09` | جازان | Jazan | `jazan` | 8 | `jazan`: جازان/Jazan, `sabya`: صبيا/Sabya, `abu-arish`: أبو عريش/Abu Arish, `samtah`: صامطة/Samtah |
| `SA-10` | نجران | Najran | `najran` | 6 | `najran`: نجران/Najran |
| `SA-11` | الباحة | Al-Bahah | `al-bahah` | 6 | `al-bahah`: الباحة/Al-Bahah |
| `SA-12` | الجوف | Al-Jawf | `sakaka` | 7 | `sakaka`: سكاكا/Sakaka, `al-qurayyat`: القريات/Al-Qurayyat, `tabarjal`: طبرجل/Tabarjal |
| `SA-14` | عسير | Asir | `abha` | 6 | `abha`: أبها/Abha, `khamis-mushait`: خميس مشيط/Khamis Mushait, `bisha`: بيشة/Bisha |

### Gender

| ID | Arabic | English | ICAO (passport MRZ) |
|---|---|---|---|
| `male` | ذكر | Male | M |
| `female` | أنثى | Female | F |

A TD3 passport may also record sex as unspecified (`<` in the MRZ). Preserve that document value separately from any self-declared field.

### Nationalities

44 curated country and nationality rows (ISO 3166-1 alpha-2, GASTAT 2017 codes and names,
gendered Arabic adjectives): see [nationalities](nationalities.md).

### NPHIES patient identifier types

NPHIES ValueSet `http://nphies.sa/terminology/ValueSet/patient-identifier-type` v1.0.0 (Healthcare
Financial Services IG, Edition 1, v1.0.0 STU) has these seven codes; send `system` with `code` and
verify payer IG version. Member ID/policy limits:
`references/localization/fields/sector-records.md`. Arabic labels below are translated here, not
ValueSet displays. ZATCA invoice schemes (`TIN`, `CRN`, `NAT`, `IQA`, `PAS`, `OTH`) are separate:
`references/compliance/tax-einvoicing.md`.

| Code | System | Arabic | English (ValueSet display) |
|---|---|---|---|
| `NI` | `http://terminology.hl7.org/CodeSystem/v2-0203` | هوية وطنية | National unique individual identifier |
| `PRC` | `http://terminology.hl7.org/CodeSystem/v2-0203` | إقامة | Permanent Resident Card Number (Iqama) |
| `PPN` | `http://terminology.hl7.org/CodeSystem/v2-0203` | جواز سفر | Passport number |
| `VP` | `http://terminology.hl7.org/CodeSystem/v2-0203` | تصريح زيارة | Visitor Permit |
| `MR` | `http://terminology.hl7.org/CodeSystem/v2-0203` | رقم الملف الطبي | Medical record number |
| `BN` | `http://nphies.sa/terminology/CodeSystem/patient-identifier-type` | رقم الحدود | Border Number |
| `DP` | `http://nphies.sa/terminology/CodeSystem/patient-identifier-type` | نازح | Displaced person |

### University grades

Unified Undergraduate Study and Examinations Regulation (Council of Universities Affairs, 1444),
Art. 38 and Annex 1. Store scale (`5` or `4`) with GPA; match first minimum reached. `F` uses `هـ`
(heh + tatweel) per transcripts: do not confuse with Hijri year (`references/language/glossary.md`);
verbatim codes are an exception to logos-only tatweel (`references/language/copywriting.md`).

| Code | Arabic | Arabic label | English label | Min % | 5-pt | 4-pt |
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

Graduation classification (Art. 37, lower bounds inclusive): `ممتاز / Excellent` 4.50 (5-pt) / 3.50
(4-pt); `جيد جدًا / Very Good` 3.75 / 2.75; `جيد / Good` 2.75 / 1.75; `مقبول / Pass` 2.00 / 1.00;
`دون الحد الأدنى / Below the minimum` below 2.00 / below 1.00.

## Sources

[Sources for this guide](../../citations/localization/fields/lists.md)
