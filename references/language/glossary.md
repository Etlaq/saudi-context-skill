# Saudi glossary: terms agents misread

Saudi administrative terms, everyday words, service formulas, abbreviations and false friends that machine translation and LLM drafts get wrong. Tables only define the word and its trap; the rule behind each term lives in the owner file the row points to.

How current is this: word meanings, politeness formulas, abbreviations and false friends are stable over years. Programme names, slogans and themed years change annually and carry a label; platform and authority mandates change with reorganisations (`../core/government-directory.md`). Colloquial rows tagged [verify] need a native Saudi reviewer, ideally from the target region.

## Defaults

- Read a Saudi document's terms in their Saudi administrative sense first («نظام» = statute, «لائحة» = regulation, «صك» = deed). The everyday MSA sense is the fallback.
- In English output, gloss the Arabic term on first use and keep the Arabic beside it: "commercial registration (السجل التجاري, CR)".
- Use colloquial words only in conversational copy (`dialects.md`). In official or legal text, use the MSA equivalent given in the usage note.
- Transliteration here is a reading aid only: ` = ع, ' = ء, gh = غ, kh = خ, dh = ذ, doubled letter = shadda. Use the spelling the authority or brand itself uses in English.
- Register tags: official (administrative MSA), professional (workplace and business speech), neutral spoken (understood across KSA), casual (friends, social), regional (named region).

## Decision guide

| You need | Go to |
|---|---|
| Vocabulary table (وش، وين، الحين), honorifics, letter formulae | `dialects.md` |
| Product and UI terms (cart, checkout, OTP, refund) | `transcreation.md`, Termbase |
| Religious and seasonal phrases, Arabizi usage rules | `copywriting.md` |
| Ministry and authority names, domains, platforms | `../core/government-directory.md` |
| A term's legal effect (POA, deed, attestation) | `../business/official-documents.md`, `../compliance/legal-system.md` |

## Core knowledge

### Government and administrative terms

| Arabic | Translit. | Meaning | Usage note | Register |
|---|---|---|---|---|
| إقامة / هوية مقيم | iqama / hawiyyat muqim | Residence permit and resident ID of an expat | "Iqama" in speech and English; «هوية مقيم» on official screens. Iqama number starts with 2 (`../localization/fields/identity.md`) | official, neutral spoken |
| هوية وطنية | hawiyya wataniyya | National ID of a Saudi citizen | Not «بطاقة» alone; number starts with 1 | official |
| سجل تجاري (س.ت) | sijill tijari | Commercial registration, CR | No expiry since 2025, confirmed annually (`../localization/fields/business-and-money.md`) | official |
| الرقم الموحد | al-raqam al-muwahhad | (1) Unified National Number of an entity, starts with 7; (2) a company's nationwide hotline, often 920… | Read the context: on a letterhead it is the UNN, in an ad it is the phone line. UNN length is **inferred** | official / neutral spoken |
| كفيل | kafil | Sponsor; historically the employer under kafala | Still heard in speech («كفيلي»). Official terms now «صاحب العمل» and «نقل خدمات»; transfers follow the 2021 Labour Reform Initiative (`../business/operations.md`). Kafala-era consent rules are history only | neutral spoken (dated) |
| كفالة (برنامج) | kafala | Kafalah, the government SME loan-guarantee programme | Unrelated to sponsorship. Do not translate it as "sponsorship" (`../business/operations.md`) | official |
| نطاقات | nitaqat | The Saudization banding programme | A proper noun, not "ranges" (`../business/operations.md`) | official, professional |
| توطين / سعودة | tawtin / sa`wada | Saudization: reserving jobs for Saudis | In Saudi business «توطين» usually means Saudization, not software localisation; «سعودة» is the older everyday word | official / neutral spoken |
| مقيم / مواطن | muqim / muwatin | Resident (expat) / citizen | Forms and eligibility rules split on this | official |
| معقّب | mu`aqqib | Agent who follows up government paperwork for a client | Not "follower" or "tracker"; not a lawyer, and signs nothing for the client without a power of attorney (`../business/official-documents.md`). Licensing **unverified** | neutral spoken |
| تفويض | tafwid | Delegation of a service right on a platform (Absher, Qiwa, Najiz) | Narrower than «وكالة» (power of attorney, `../business/official-documents.md`) | official |
| خطاب تعريف بالراتب | khitab ta`rif bil-ratib | Salary certificate letter from the employer | Shape: `../business/operations.md` | professional |
| شهادة الزكاة | shahadat al-zakat | ZATCA zakat (and tax) compliance certificate | Needed for tenders and Etimad (`../business/sales-ecommerce.md`) | official |
| المرور | al-murur | Traffic police / traffic department | Fines are «مخالفات»; licences and vehicle registration go through it | neutral spoken |
| الجوازات | al-jawazat | General Directorate of Passports | Handles expat residency, exit and re-entry, final exit; not only passports | neutral spoken |
| أمانة | amana | Municipality of a city or region («أمانة منطقة الرياض») | Not "trust" or "secretariat" in this sense | official |
| بلدية | baladiyya | Smaller municipality under an أمانة | Licences via Balady (`../core/government-directory.md`) | official |
| إمارة المنطقة | imarat al-mintaqa | Regional governorate, headed by the region's emir | Not "emirate" in the UAE sense | official |
| محافظة | muhafaza | Governorate inside a region (Jeddah is one) | Below «منطقة» (13 regions) and above «مركز» | official |
| هيئة | hay'a | Authority or commission (ZATCA, CMA) | Older speech used «الهيئة» for the former religious police; don't use it that way | official |

English abbreviations used locally (full names and domains: `../core/government-directory.md`):

| Abbr. | Stands for | Misread to avoid |
|---|---|---|
| CR | Commercial registration | Not "credit rating" |
| UNN | Unified National Number (700…) | Not a personal ID |
| GOSI | General Organization for Social Insurance | Also the contribution itself: "GOSI deduction" |
| WPS | Wage Protection System, run through Mudad | Not a generic payroll term |
| MISA | Ministry of Investment | Foreign-investor registration, not tourism |
| ZATCA | Zakat, Tax and Customs Authority | Fatoora is its e-invoicing platform |
| SAMA | Saudi Central Bank | Arabic name is now «البنك المركزي السعودي» |
| CMA | Capital Market Authority | Not a marketing association |
| SDAIA | Saudi Data and AI Authority | PDPL regulator; runs Tawakkalna |
| HRSD / MHRSD | Ministry of Human Resources and Social Development | Qiwa, Mudad and Musaned sit under it |
| MoC | Ministry of Commerce | The domain moc.gov.sa belongs to the Ministry of Culture; Commerce is mc.gov.sa |
| MOFA / MOI | Ministry of Foreign Affairs / Interior | MOFA attests documents; MOI runs Absher and Muqeem |

### Everyday words in life and business

| Arabic | Translit. | Meaning | Usage note | Register |
|---|---|---|---|---|
| دوام | dawam | Working hours, a shift, being at work | «عندي دوام» = I'm working; «بعد الدوام» = after work | neutral spoken, professional |
| مشوار | mishwar | An errand or short trip | «عندي مشوار» = I have to run somewhere | neutral spoken |
| واسطة | wasta | Using connections to get something done | Negative in public talk; never a marketing angle | neutral spoken |
| بقالة / تموينات | baqala / tamwinat | Neighbourhood grocery shop | «تموينات» is common on shop signs; «بقالة» is pan-Saudi | neutral spoken |
| مقاضي | maqadi | Grocery or household shopping | «مقاضي البيت»; MSA «مشتريات». MoH titled its 2026 Ramadan shopping guide «مقاضي رمضان»; don't treat it as Najdi only | neutral spoken |
| مكيّف | mukayyif | Air conditioner | Not «تكييف» in speech | neutral spoken |
| استراحة | istiraha | A rented or private rest house with a yard for gatherings | Not a highway rest stop | neutral spoken |
| كشتة | kashta | Outing to the desert or countryside, often a picnic or camp; not necessarily overnight | Current and widely understood; NCVC's 2025 camping guide «دليل الكشتة» uses it. Regional origin [verify] | casual |
| طلعة | tal`a | An outing; going out with friends | «طلعة بر» = desert outing | casual |
| سالفة / سواليف | salfa / sawalif | A story, the matter / chatting | «وش السالفة؟» = what's going on? | casual |
| فزعة | faz`a | Rallying to help someone in need | Positive community value | neutral spoken |
| مقلب | maqlab | A prank | Not a dump («مكبّ») | casual |
| هياط | hiyat | Showy boasting, wasteful display | Negative; use only to criticise it | casual |
| فلّة / شقة / عمارة | filla / shaqqa / `imara | Villa / flat / apartment building | «عمارة» here is a building, not architecture; MSA spells «فيلا» | neutral spoken |
| عزيمة | `azima | An invitation to a meal, a feast | «عزومة» is also attested; a Hijazi/Najdi split is **unverified**. In MSA «عزيمة» also means resolve | neutral spoken |
| عيدية | `idiyya | Eid money gift, mainly to children | Copy rules: `copywriting.md` (Seasonal copy) | neutral spoken |
| قطّة | qatta | Pooling money, splitting the bill | «نسوّي قطّة» | casual |
| جمعية | jam`iyya | (1) Rotating savings circle among friends or colleagues; (2) a registered association or co-op | Context decides; not always a charity | neutral spoken / official |
| ربع / خوي | rab` / khawi | Friends / a buddy | «ربعك» appears in CTAs (`copywriting.md`) | casual |
| وايت | wayt | Water tanker truck | Not the colour. GASTAT writes «صهريج (وايت)»; in service copy say «وايت مياه» or «صهريج مياه» | neutral spoken |

### Politeness and service formulas

Already in `dialects.md`: أبشر، حيّاك الله، يعطيك العافية، ولا يهمك.

| Arabic | Translit. | Meaning | When it is natural | Register |
|---|---|---|---|---|
| الله يعافيك | allah y`afik | Reply to «يعطيك العافية»; also a soft "please" before a request | «الله يعافيك، أبغى أعدّل الطلب» | neutral spoken |
| تسلم / تسلمين | tislam / tislamin | Thanks (to a man / a woman) | After a favour or service | neutral spoken |
| ما قصّرت | ma qassart | Thank you, you did all you could | Closing a service chat; reply «ما سوّينا شي» | neutral spoken |
| الله يسعدك | allah yis`idak | Thanks, or a warm softener | Thanks or a polite request | neutral spoken |
| على راسي | `ala rasi | Gladly, consider it done | Agent accepting a request; warm, not for formal email | neutral spoken |
| سمّ / سمّ طال عمرك | samm | Yes? At your service (when called) | Spoken reply; too personal for written support | neutral spoken |
| هلا والله | hala walla | Warm hello | Greeting a known customer; not on official channels | casual |
| تفضّل / تفضّلي | tafaddal | Please, go ahead, here you are, come in | Works in every register | all |
| طال عمرك | tal `umrak | Respectful address to an elder or senior | Speech; letters use titles (`dialects.md`) | neutral spoken |

### Business and workplace terms

Procurement process and rules: `../business/sales-ecommerce.md`.

| Arabic | Translit. | Meaning | Usage note | Register |
|---|---|---|---|---|
| دوام رسمي | dawam rasmi | Official working hours | Also full-time vs «دوام جزئي» | professional |
| إجازة اضطرارية | ijaza idtirariyya | Emergency leave | Entitlement: `../business/operations.md` | professional |
| مسيّر رواتب | musayyir rawatib | Payroll sheet for the month | Not "salary walker" | professional |
| بدل سكن / بدل نقل | badal sakan / naql | Housing / transport allowance | Part of the package, not reimbursement | professional |
| مكافأة نهاية الخدمة | mukafa'at nihayat al-khidma | End-of-service award | Not a performance bonus | official |
| إخلاء طرف / مخالصة | ikhla' taraf / mukhalasa | Exit clearance / final settlement | Signed when leaving a job | professional |
| عرض سعر | `ard si`r | Quotation | CTA «اطلب عرض سعر» (`copywriting.md`) | professional |
| تعميد | ta`mid | Purchase order or go-ahead to supply | Saudi usage; not baptism | professional |
| مستخلص | mustakhlas | Progress-payment claim in contracting | Not "extract" | professional |
| منافسة (عامة) | munafasa | A (public) tender | Not "competition" in procurement text | official |
| كراسة الشروط والمواصفات | kurrasat al-shurut | Tender booklet: terms and specifications | The RFP document | official |
| ترسية | tarsiya | Award of a tender | «خطاب الترسية» = award letter | official |
| ضمان ابتدائي / نهائي | daman ibtida'i / niha'i | Bid bond / performance bond | Bank guarantees in tenders | official |

### Abbreviations in writing

| Abbr. | Stands for | Note |
|---|---|---|
| هـ | هجري | After a Hijri year: 1448هـ; tatweel keeps هـ standalone. Calendar rules: `../core/calendar-time.md` |
| م | ميلادي | After a Gregorian year: 2026م |
| م. | مهندس | Before a name: م. سارة. After a number, «م» is metres |
| ص / م | صباحًا / مساءً | After a time: 9 ص = 9 am. Do not read م here as ميلادي |
| د. / أ. / أ.د. | دكتور / أستاذ / أستاذ دكتور | أ. is any formal Mr or Ms, not only a teacher; أ.د. is a full professor |
| ص.ب | صندوق بريد | PO box; the National Address is a separate field (`../localization/fields/contact-and-address.md`) |
| ر.س | ريال سعودي | Plain-text currency; form and the riyal sign: `../localization/arabic-ui.md` |
| ج / ت / ف | جوال / هاتف / فاكس | On letterheads and cards: ج: 05… |
| س.ت | سجل تجاري | On letterheads and invoices |
| ذ.م.م | ذات مسؤولية محدودة | LLC; follows the company name |

Tatweel (ـ) outside these fixed forms: `copywriting.md` (Typography).

### Cultural references agents miss

| Reference | Meaning | Note |
|---|---|---|
| «يوم بدينا» | Founding Day identity, 22 Feb | Not National Day (`copywriting.md`) |
| «عزّنا بطبعنا» | National Day identity used in 2025–2026 | Renewed periodically; use GEA's current one (`copywriting.md`) |
| «همة حتى القمة» | National Day identity for the 89th National Day (2019, GEA), also used in 2020 | A past identity, not an evergreen or Vision 2030 slogan; don't use as current |
| صنع في السعودية / Saudi Made | Local-product programme and logo | Members only (`../business/marketing.md`) |
| «المملكة» | Saudi Arabia, after first mention | Also a brand and tower name in Riyadh; context decides |
| موسم الرياض / Riyadh Season | GEA's entertainment season, roughly Oct–Mar | Not religious; dates from the organiser (`../sectors/tourism-hospitality.md`) |
| القهوة السعودية | Saudi coffee: light roast with cardamom, from a dallah | 2022 was the Year of Saudi Coffee (Saudipedia); say «القهوة السعودية» rather than "Arabic coffee"; MoC directed businesses to use it in product naming since 2022, but not as a trade name (`../business/business-culture.md`). Shaking the cup signals "enough" |
| الإبل / الصقور | Camels / falcons | Heritage and sport, not props; 2024 was the Year of Camels (Saudipedia). Imagery: `../business/business-culture.md` |
| البر، المخيّم، الربيع | Desert outings, camps, the spring season | Winter camping is ordinary leisure (see كشتة) |
| البلد | Historic Jeddah (Al-Balad) | Elsewhere «البلد» means town or country |

### Arabizi digit-letters

Usage rules (where it is allowed): `copywriting.md`; keyword variants: `../localization/search-and-discovery.md`.

| Digit | Letter | Example | Note |
|---|---|---|---|
| 2 | ء / أ | so2al (سؤال) | Pan-Arab |
| 3 | ع | 3ndna (عندنا) | Pan-Arab; 3' = غ in some writers |
| 5 | خ | 5alas (خلاص) | Gulf and Saudi; Levantine writers use kh |
| 6 | ط | ta6beeq (تطبيق) | Gulf and Saudi (secondary-only); 6' = ظ |
| 7 | ح | 7ayak (حيّاك) | Pan-Arab |
| 8 | ق said /g/, or غ | 8al (قال) | Writers differ: a Saudi corpus study records 8 for ق said /g/ and 3' for غ (secondary-only). Accept both readings in search |
| 9 | ص | 9a7 (صح) | Gulf and Saudi (secondary-only); 9' = ض |

Where it appears: usernames, hashtags, gaming, youth chat and search queries. Never in UI, customer service or official text.

### False friends and common mistranslations

| Arabic | Wrong | Right in Saudi usage |
|---|---|---|
| مؤسسة | foundation | Usually a sole establishment («مؤسسة فردية»), the one-owner business form. In «المؤسسة العامة للتأمينات الاجتماعية» it is a public institution |
| نظام | system | A statute («نظام العمل» = the Labour Law); «قانون» is not the Saudi term (`dialects.md`) |
| لائحة | list | Regulation or bylaws («اللائحة التنفيذية» = implementing regulations) |
| صك | cheque | Deed or court instrument («صك ملكية», «صك حكم»); a cheque is «شيك» |
| تعميم | generalisation | Official circular |
| معاملة | treatment | A government transaction or file being processed [verify] (`transcreation.md`) |
| مراجعة | review | Visiting an office in person («راجع الجوازات»); also audit or review in other contexts |
| مراجع | reviewer, reference | A visitor or customer at a government office; online the user is «المستفيد» (`communication-defaults.md`) |
| خطاب | speech | Official letter |
| بلاغ | statement | A report or complaint filed with police or an authority |
| حساب المواطن | citizen's bank account | The Citizen Account cash-support programme |

### Common mistakes

- Treating «كفيل» as a current legal role or translating the SME programme «كفالة» as sponsorship.
- Reading «الرقم الموحد» in an ad as a company ID, or a letterhead UNN as a phone number.
- Reading «م» after a time as ميلادي, or «م.» before a name as a date.
- Rendering «منافسة» as competition, «نظام» as system, «مؤسسة» as foundation in contracts and summaries.
- Calling Saudi coffee "Arabic coffee" in Saudi-facing copy, or mixing Founding Day and National Day slogans.
- Using demeaning words for workers: write «عاملة منزلية» not «خدّامة», and «سائق» not «دريول».
- Turning «واسطة» or «هياط» into playful marketing hooks.
- Writing Arabizi in UI or official copy.

## Check before delivering

- [ ] Every administrative term has its Saudi sense (statute, deed, tender, circular), not the dictionary one.
- [ ] Ambiguous abbreviations (م، ص، الرقم الموحد) are read from position and context.
- [ ] Colloquial words appear only in conversational copy, and regional words only for that region; [verify] rows were reviewed by a native Saudi speaker or listed for review.
- [ ] كفيل appears only as history or quoted speech; current transfer rules come from `../business/operations.md`.
- [ ] Slogans and themed years are the current ones from their owner; «همة حتى القمة» appears only as a past National Day identity.
- [ ] No offensive or demeaning slang.

## Sources

Word meanings are **general knowledge** from Saudi usage; regional and slang rows need native review. Check authority names against `../core/government-directory.md` and statute names against uqn.gov.sa.

- Saudi themed years, including 2022 Year of Saudi Coffee and 2024 Year of Camels (fetched 24 Oct 2026): https://saudipedia.com/en/the-saudi-cultural-years-list
- «همة حتى القمة» as the 89th National Day identity (SPA, 2019; read 25 Oct 2026): https://www.spa.gov.sa/1969388 ; 2020 use (HRSD): https://www.hrsd.gov.sa/sites/default/files/2022-09/hrsd61.pdf
- Attested usage: «مقاضي رمضان» (MoH, 17 Feb 2026; read 25 Oct 2026) https://www.moh.gov.sa/ministry/mediacenter/news/pages/news-2026-02-17-001.aspx ; «دليل الكشتة» (NCVC 2025) https://ncvc.gov.sa/ar/Documents/camping2025/CampingCaravanGuide2025.pdf ; «صهريج (وايت)» (GASTAT Household Environment Survey 2019) https://www.stats.gov.sa/sites/default/files/Household%20Environment%20Survey%202019%20AR.pdf ; «عزومة» (Al-Jazirah, 2010) https://www.al-jazirah.com/2010/20100909/cu12.htm ; معقّب as a paperwork service (vendor) https://www.mueaqib.com.sa/
- Arabizi in Saudi usage: Al-Ageel (2016), *Requesting Behaviour of Saudi Arabian Women*, table 7.1, https://core.ac.uk/download/pdf/43495175.pdf (not retrievable on 25 Oct 2026)
- Labour Reform Initiative, Nitaqat and Kafalah: sources in `../business/operations.md`. Procurement terms: `../business/sales-ecommerce.md`.
