# Fields: nationalities

Bilingual country and nationality list for Saudi forms. See also [lists](lists.md).

## Defaults

- Store ISO 3166-1 alpha-2 as the country ID. Keep GASTAT’s classification code and edition separately. The 44 examples cover only part of the register.
- Arabic nationality labels agree with the person's gender when known (`سعودي` / `سعودية`).
- Use the names in this list. Some runtime display-name APIs return "Palestinian Territories"
  where GASTAT uses `دولة فلسطين` / Palestine.

## Core knowledge

Country names follow GASTAT's National Code of Countries and Nationalities (2017) except short
forms: Arabic `إندونيسيا`, `إثيوبيا`, `سريلانكا`, `المملكة المتحدة`; English Syria, Türkiye,
United States, Palestine, United Kingdom. We found no official Saudi list of nationality adjectives. The adjective pairs here are editorial choices.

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

## Sources

[Sources for this guide](../../citations/localization/fields/nationalities.md)
