# Saudi glossary: administrative, business and false friends

When translating a Saudi document, check the administrative meaning first. In a statute title, «نظام» means a law. In procurement, «منافسة» means a tender.

The meanings, formulas and abbreviations here are stable. For programme names and authority mandates, consult `references/core/government-directory.md`. For everyday words, politeness formulas, cultural references and Arabizi, use `references/language/glossary-everyday.md`.

## Defaults

- Start with the administrative sense of terms such as «لائحة» (regulation) and «صك» (deed). Fall back to everyday MSA when that sense doesn't fit.
- In English output, gloss the Arabic term on first use and keep the Arabic beside it: "commercial registration (السجل التجاري, CR)".
- Transliteration here is a reading aid (` = ع, ' = ء, gh = غ, kh = خ, dh = ذ, doubled letter = shadda). For published English, copy the authority or brand's own spelling.
- No demeaning slang for workers: write «عاملة منزلية» not «خدّامة», and «سائق» not «دريول».
- Register tags: official (administrative MSA), professional (workplace speech), neutral spoken (understood across KSA).

## Where to look up related terms

| You need | Go to |
|---|---|
| Everyday words, politeness formulas, cultural references, Arabizi | `references/language/glossary-everyday.md` |
| Vocabulary table (وش، وين، الحين), honorifics, letter formulae | `references/language/dialects.md` |
| Product and UI terms (cart, checkout, OTP, refund) | `references/language/termbase-and-ui-strings.md` |
| Ministry and authority names, domains, platforms | `references/core/government-directory.md` |
| A term's legal effect (POA, deed, attestation) | `references/business/official-documents.md`, `references/compliance/legal-system.md` |

## Terms and abbreviations in Saudi documents

### Government and administrative terms

| Arabic | Translit. | Meaning | Usage note | Register |
|---|---|---|---|---|
| إقامة / هوية مقيم | iqama / hawiyyat muqim | Residence permit and ID of an expat | "Iqama" in speech; «هوية مقيم» on official screens; starts with 2 (`references/localization/fields/identity.md`) | official, neutral spoken |
| هوية وطنية | hawiyya wataniyya | National ID of a citizen | Not «بطاقة» alone; starts with 1 | official |
| سجل تجاري (س.ت) | sijill tijari | Commercial registration, CR | No expiry since 2025, confirmed annually (`references/localization/fields/business-and-money.md`) | official |
| الرقم الموحد | al-raqam al-muwahhad | (1) Entity UNN, starts with 7; (2) company hotline, often 920… | On a letterhead it is the UNN; in an ad it is the phone line. UNN length is **inferred** | official / neutral spoken |
| كفيل | kafil | Sponsor; historically employer under kafala | Heard in speech («كفيلي»). Official terms now «صاحب العمل» and «نقل خدمات» (2021 Labour Reform Initiative, `references/business/hr-and-workforce.md`) | neutral spoken (dated) |
| كفالة (برنامج) | kafala | Kafalah SME loan-guarantee programme | Unrelated to sponsorship; do not translate as "sponsorship" (`references/business/operations.md`) | official |
| نطاقات | nitaqat | Saudization banding programme | Proper noun, not "ranges" (`references/business/hr-and-workforce.md`) | official, professional |
| توطين / سعودة | tawtin / sa`wada | Saudization: reserving jobs for citizens | In business «توطين» means Saudization, not software localisation; «سعودة» is older | official / neutral spoken |
| مقيم / مواطن | muqim / muwatin | Resident (expat) / citizen | Forms and eligibility rules split on this | official |
| معقّب | mu`aqqib | Agent following up government paperwork | Not "follower"; not a lawyer, signs nothing without POA (`references/business/official-documents.md`). Licensing **unverified** | neutral spoken |
| تفويض | tafwid | Platform service delegation (Absher, Qiwa, Najiz) | Narrower than «وكالة» (POA, `references/business/official-documents.md`) | official |
| خطاب تعريف بالراتب | khitab ta`rif bil-ratib | Salary certificate from employer | Shape: `references/business/hr-and-workforce.md` | professional |
| شهادة الزكاة | shahadat al-zakat | ZATCA zakat/tax compliance certificate | Needed for tenders and Etimad (`references/business/b2b-b2g-sales.md`) | official |
| المرور | al-murur | Traffic police / department | Fines are «مخالفات»; licences and registration go through it | neutral spoken |
| الجوازات | al-jawazat | General Directorate of Passports | Expat residency, exit/re-entry, final exit; not only passports | neutral spoken |
| أمانة | amana | City/regional municipality («أمانة منطقة الرياض») | Not "trust" or "secretariat" here | official |
| بلدية | baladiyya | Smaller municipality under an أمانة | Licences via Balady (`references/core/government-directory.md`) | official |
| إمارة المنطقة | imarat al-mintaqa | Regional governorate, headed by the region's emir | Not "emirate" in the UAE sense | official |
| محافظة | muhafaza | Governorate inside a region (e.g. Jeddah) | Below «منطقة» (13 regions) and above «مركز» | official |
| هيئة | hay'a | Authority or commission (ZATCA, CMA) | Older speech used «الهيئة» for former religious police; avoid that sense | official |

English abbreviations used locally (full names and domains: `references/core/government-directory.md`):

| Abbr. | Stands for | Misread to avoid |
|---|---|---|
| CR | Commercial registration | Not "credit rating" |
| UNN | Unified National Number (700…) | Not a personal ID |
| GOSI | General Organization for Social Insurance | Also the contribution: "GOSI deduction" |
| WPS | Wage Protection System, run via Mudad | Not a generic payroll term |
| MISA | Ministry of Investment | Foreign-investor registration, not tourism |
| ZATCA | Zakat, Tax and Customs Authority | Fatoora is its e-invoicing platform |
| SAMA | Saudi Central Bank | Arabic name is «البنك المركزي السعودي» |
| CMA | Capital Market Authority | Not a marketing association |
| SDAIA | Saudi Data and AI Authority | PDPL regulator; runs Tawakkalna |
| جهة التحكم / جهة المعالجة | PDPL controller / processor | Statutory terms (PDPL Art. 1); not «المسؤول عن البيانات» (`references/compliance/data-protection.md`) |
| HRSD / MHRSD | Ministry of Human Resources and Social Development | Qiwa, Mudad and Musaned sit under it |
| MoC | Ministry of Commerce | Domain `moc.gov.sa` is Ministry of Culture; Commerce is `mc.gov.sa` |
| MOFA / MOI | Ministry of Foreign Affairs / Interior | MOFA attests documents; MOI runs Absher and Muqeem |

### Business and workplace terms

Procurement process and rules: `references/business/b2b-b2g-sales.md`.

| Arabic | Translit. | Meaning | Usage note | Register |
|---|---|---|---|---|
| دوام رسمي | dawam rasmi | Official working hours | Full-time vs «دوام جزئي» | professional |
| إجازة اضطرارية | ijaza idtirariyya | Emergency leave | Entitlement: `references/business/hr-and-workforce.md` | professional |
| مسيّر رواتب | musayyir rawatib | Monthly payroll sheet | Not "salary walker" | professional |
| بدل سكن / بدل نقل | badal sakan / naql | Housing / transport allowance | Package component, not reimbursement | professional |
| مكافأة نهاية الخدمة | mukafa'at nihayat al-khidma | End-of-service award | Not a performance bonus | official |
| إخلاء طرف / مخالصة | ikhla' taraf / mukhalasa | Exit clearance / final settlement | Signed on exit | professional |
| عرض سعر | `ard si`r | Quotation | CTA «اطلب عرض سعر» (`references/language/copywriting-formulas.md`) | professional |
| تعميد | ta`mid | Purchase order or go-ahead to supply | Local usage; not baptism | professional |
| مستخلص | mustakhlas | Progress-payment claim in contracting | Not "extract" | professional |
| منافسة (عامة) | munafasa | (Public) tender | Not "competition" in procurement | official |
| كراسة الشروط والمواصفات | kurrasat al-shurut | Tender booklet (RFP) | Terms and specifications | official |
| ترسية | tarsiya | Award of a tender | «خطاب الترسية» = award letter | official |
| ضمان ابتدائي / نهائي | daman ibtida'i / niha'i | Bid bond / performance bond | Bank guarantees in tenders | official |

### Abbreviations in writing

| Abbr. | Stands for | Note |
|---|---|---|
| هـ | هجري | After Hijri year: 1448هـ; tatweel keeps هـ standalone (`references/core/calendar-time.md`) |
| م | ميلادي | After Gregorian year: 2026م |
| م. | مهندس | Before a name: م. سارة. After a number, «م» is metres |
| ص / م | صباحًا / مساءً | After a time: 9 ص = 9 am (do not read م as ميلادي) |
| د. / أ. / أ.د. | دكتور / أستاذ / أستاذ دكتور | أ. is any formal Mr or Ms, not only a teacher; أ.د. is full professor |
| ص.ب | صندوق بريد | PO box; National Address is separate (`references/localization/fields/contact-and-address.md`) |
| ر.س | ريال سعودي | Plain-text currency; form and riyal sign: `references/localization/arabic-ui.md` |
| ج / ت / ف | جوال / هاتف / فاكس | On letterheads and cards: ج: 05… |
| س.ت / ذ.م.م | سجل تجاري / ذات مسؤولية محدودة | On letterheads/invoices; LLC follows company name |

Tatweel (ـ) outside these fixed forms: `references/language/copywriting.md` (Typography).

### False friends and common mistranslations

| Arabic | Wrong | Right in local usage |
|---|---|---|
| مؤسسة | foundation | Usually a sole establishment («مؤسسة فردية»); in GOSI («المؤسسة العامة للتأمينات الاجتماعية») it is a public institution |
| نظام | system | A statute («نظام العمل» = Labour Law); «قانون» is not the local term (`references/language/dialects.md`) |
| لائحة | list | Regulation or bylaws («اللائحة التنفيذية» = implementing regulations) |
| صك | cheque | Deed or court instrument («صك ملكية», «صك حكم»); a cheque is «شيك» |
| تعميم | generalisation | Official circular |
| معاملة | treatment | A government transaction or file being processed **[verify]** (`references/language/transcreation.md`) |
| مراجعة / مراجع | review / reviewer | Visiting an office («راجع الجوازات») / visitor at an office; online user is «المستفيد» (`references/language/communication-defaults.md`) |
| خطاب | speech | Official letter |
| بلاغ | statement | Report or complaint filed with police or an authority |
| حساب المواطن | citizen's bank account | Citizen Account cash-support programme |

## Sources

[Sources for this guide](../citations/language/glossary.md)
