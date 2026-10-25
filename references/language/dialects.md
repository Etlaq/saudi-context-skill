# Saudi Arabic: registers and dialects

Dialect notes generalise: speech varies by city, background and generation, and younger Saudis level toward the Riyadh-centred neutral spoken norm.

## Defaults

- "Saudi Arabic" with no other information → MSA for documents; neutral Saudi spoken Arabic for conversational copy.
- Official, legal, binding, quotable or archived text (laws, contracts, T&Cs, privacy policies, letters, circulars) → MSA in Saudi administrative style throughout.
- Help-centre, government/bank/telecom body text, SMS/OTP → plain, short MSA with Saudi word choices («جوال»، «رمز التحقق»، «الهوية الوطنية»).
- App UI buttons and labels → MSA verbal nouns («تسجيل الدخول»، «متابعة»، «إرسال»). Warm microcopy (onboarding, empty states, success) may use neutral Saudi spoken Arabic if the brand voice is casual.
- National marketing, social posts, customer service, voice-over, anything personal or friendly → neutral Saudi spoken Arabic: warm, polite, understood everywhere.
- Regional targeting (Jeddah/Makkah, Eastern Province, the south) → the local dialect when a local writes or reviews it; otherwise neutral Saudi spoken Arabic. The Riyadh and Makkah regions are about half non-Saudi (census 2022, **verify**), so say whether a "Jeddah audience" means Saudis. Arab expats (Yemeni, Egyptian, Sudanese, Syrian) read Saudi spoken Arabic easily; writing in their own dialect signals targeting them, not Saudis (**inferred**; `../business/cultural-differences.md`).
- **One register per sentence.** Different registers across UI elements (an MSA button under a dialect headline) are fine.
- Gender: verbal nouns and impersonal wording for UI labels and system text; the generic masculine imperative for marketing CTAs, as Saudi brands use it (`copywriting.md`). Keep one gender throughout a message.
- Saudi terminology: «نظام» (not «قانون») for Saudi statutes, «جوال» (not «موبايل»), «الهوية الوطنية» (not «بطاقة») / «هوية مقيم». More admin terms and false friends: `glossary.md`.
- **Native Saudi review before launch** for customer-facing Arabic, with a reviewer familiar with the target region. Without a reviewer, say so in the delivery and list the lines that most need it.

## Decision guide

- Addressed to an official or institution → official letter format with the correct honorific (below).
- Customer already writing in a register → mirror it (MSA in, MSA out).

**Ask the user when:** the brand voice (formal vs playful) is unknown and the copy is customer-facing; a regional campaign is requested but no local reviewer exists; the recipient's exact title or rank is unknown (royal, minister vs deputy minister); or the audience gender for a targeted campaign is unclear.

## Core knowledge

### Saudi official written style

Official Saudi writing is fully standard MSA in grammar and spelling. It reads as Saudi (not Egyptian, Levantine or Emirati MSA) through administrative formulae and terms such as «إفادة»، «المشفوعات»، «حيال»، «ما يلزم».

#### Official letter skeleton (خطاب رسمي)
Follow the issuing body's own template where one exists.
```
                                         [شعار الجهة واسمها]
الرقم: ........
التاريخ: ../../1448هـ  الموافق ../../2026م
المرفقات: ........
الموضوع: ........

سعادة/ ........ مدير عام ........                  المحترم

السلام عليكم ورحمة الله وبركاته، وبعد:

فإشارةً إلى خطاب سعادتكم رقم (...) وتاريخ ../../....هـ بشأن ........،
نفيد سعادتكم بأنه ........

وعليه، نأمل التكرم بالاطلاع والإيعاز بما يلزم.

وتقبلوا سعادتكم خالص التحية والتقدير،،،

                                         [المسمى الوظيفي]
                                         [الاسم]
                                         [التوقيع]
```
- Use the title-based pronoun throughout («سعادتكم»، «معاليكم»، «سموكم») in place of a bare «أنتم».
- The institution usually speaks in the first-person plural («نفيدكم»).
- «وبعد:» and «،،،» are conventions; modern e-correspondence often drops «،،،».
- Dates: follow the issuing body's template. Traditionally Hijri first, then «الموافق» and Gregorian; many bodies now lead with Gregorian. Generate Hijri dates programmatically (see `../core/calendar-time.md`). Keep digits consistent within a document.

#### Standard formulae
| Function | Common phrases |
|---|---|
| Reference | «إشارةً إلى…»، «بناءً على…»، «إلحاقًا بخطابنا رقم…» |
| Informing | «نفيدكم بأن…»، «نحيطكم علمًا بأن…» |
| Requesting | «نأمل التكرم بـ…»، «نرجو التكرم بالاطلاع والإفادة» |
| Attaching | «تجدون برفقه…»، «مرفق طيه…» |
| Consequence | «وعليه…»، «وبناءً عليه…» |
| Closing | «وتقبلوا خالص التحية والتقدير»، «شاكرين ومقدرين تعاونكم» |

Style: impersonal and formal; prefer direct passives («يُعتمد»، «يُعمل به») over chains of «يتمّ + مصدر». Name the state in full («المملكة العربية السعودية») on first mention, then «المملكة». Legal instruments: «نظام»، «اللائحة التنفيذية»، «تعميم»، «قرار وزاري»، «أمر ملكي»، «مرسوم ملكي».

#### Honorifics (ألقاب)
| Recipient | Title | Pronoun / suffix |
|---|---|---|
| The King | «خادم الحرمين الشريفين الملك …» | «حفظه الله» |
| Sons and patrilineal grandsons of kings | «صاحب السمو الملكي الأمير» / «صاحبة السمو الملكي الأميرة» | «سموّكم» |
| Other members of the royal family | «صاحب السمو الأمير» / «صاحبة السمو الأميرة» | «سموّكم» |
| Ministers, officials of minister rank, and deputy ministers at the top civil-service grade (المرتبة الممتازة) | «معالي» | «معاليكم» |
| Senior officials below minister rank (directors general, many ambassadors) | «سعادة» | «سعادتكم» |
| The Grand Mufti, some senior scholars | «سماحة المفتي العام …»، «سماحة الشيخ …» | «سماحتكم» |
| Religious scholars, judges | «فضيلة الشيخ …» | «فضيلتكم» |
| Others (formal) | «الأستاذ/ة»، «الدكتور/ة»، «المهندس/ة» | «المحترم/ة» |
| Organisations | «السادة/ شركة … المحترمين» | — |

Royal titles follow genealogy, not office; «معالي» vs «سعادة» follows rank. When unsure, copy the title exactly as the recipient's own office or official media uses it, or ask. Use one suffix only: «حفظه الله» for the King, the Crown Prince and other royals; «المحترم» for ministers and officials («معالي وزير … المحترم»), unless the office's own correspondence uses «حفظه الله».

#### Personal names in address
Four-part name structure: `../localization/fields/identity.md`; title plus name, no «حضرتك»: `communication-defaults.md`. All **inferred**: women professionals take the same titles (الأستاذة، الدكتورة، المهندسة); mirror a kunya («أبو فلان») only when the customer uses it, never assign or guess one; never infer tribe from «آل» or a family name.

### Neutral Saudi spoken Arabic (educated Najdi base)

For a national conversational brief, start with widely understood urban Saudi wording and avoid imitating a regional accent. Najdi-influenced copy appears in campaigns and service channels, but institutions also use MSA and other registers. "Neutral Saudi spoken Arabic" is a product default rather than a codified linguistic category. Follow the client's voice guide and local reviewer. Saudi bodies sometimes publish in dialect themselves (NCVC's «دليل الكشتة»), which makes such guides a usable attested corpus, though not a standard.
- Use: future «بـ» («بنرسل لك»), «أبغى/تبغى» or «أبي/تبي» (both Saudi; a vendor pairs «تبي» with Riyadh and «تبغى» with Jeddah, secondary-only; pick one per brand and keep it), «وش»، «ليش»، «وين»، «الحين»، «مرّة» (very), negation «ما» (verbs) and «مو» (nouns/adjectives), service phrases «أبشر»، «حيّاك الله»، «يعطيك العافية»، «ولا يهمك».
- Replace with the forms above: kaskasa spellings («عليتس»), heavy Bedouin or local slang, «گ/ڨ» for ق (write ق), «أنتو» in formal channels.
- Keep MSA spelling for shared words (ق, ذ, ث, ظ, ـة) and the shadda where it disambiguates («مرّة» very vs «مرة» once).

Examples:
> حيّاك الله! سجّل برقم جوالك، وبنرسل لك رمز التحقق خلال ثواني.
> ما وصلك الرمز؟ اضغط «إعادة الإرسال».
> أبشر، تمّت الموافقة على طلبك، وبنبلغك أول ما يطلع للتوصيل.
> شكرًا لصبرك، المشكلة انحلّت، ولو احتجت شي ثاني إحنا بالخدمة.
- Benchmark for product copy: formal Saudi Arabic with a Najdi feel, as a Riyadh bank, Absher or STC writes it. On that scale «تبغى» reads too dialectal for most app screens (**product default** from a Saudi app's UX review).

### Regional dialects (orientation only)

- Najdi (Riyadh, Qassim, Ha'il and several Bedouin varieties): one influence on the national conversational default used here; avoid assigning social status to a speaker from their dialect.
- Hijazi (Jeddah, Makkah, Madinah, Taif): «إيش»، «فين»، «دحين»، future «حـ» («حنرسلك»), «كدا»، «برضو». These are genuinely Hijazi, not Egyptian; keep them in Hijazi copy. In Hijazi copy, ق is /g/ or [q], not a glottal stop, and negation is «مو», not Egyptian «مش».
- Eastern Province / Gulf: urban speech is close to Najdi with Gulf items («وايد»). Community-specific features (e.g. Qatifi) are not general Eastern Province markers.
- South and North: highly diverse. Use neutral Saudi spoken Arabic or MSA unless a local writer is involved; imitated regional dialect reads as mockery.

#### High-value vocabulary
Rows are common, well-attested usage; regional forms outside the table vary by speaker.

| Meaning | MSA | Neutral Saudi spoken / Najdi | Hijazi | Egyptian/Levantine (non-Saudi; replace) |
|---|---|---|---|---|
| what? | ماذا | وش | إيش | إيه / شو |
| where? | أين | وين | فين | — |
| now | الآن | الحين | دحين | دلوقتي / هلّق |
| I want | أريد | أبغى / أبي | أبغى | عايز / بدّي |
| very | جدًا | مرّة | مرّة | أوي / كتير |
| not (+ adj.) | ليس | مو | مو | مش |
| OK / good | حسنًا | زين / تمام | طيب / تمام | منيح |
| like this | هكذا | كذا | كدا | كده / هيك |
| because | لأنّ | عشان | عشان | علشان |
| future | سـ | بـ (بنرسل) | حـ (حنرسل) | هـ / رح |
| welcome | أهلًا وسهلًا | حيّاك / هلا | أهلين / حيّاك | — |
| thanks for your effort | شكرًا | يعطيك العافية | يعطيك العافية | — |

The same message in three registers ("Your request has been approved"):
- Official MSA: «نفيدكم بأنه تمّت الموافقة على طلبكم رقم (…).»
- Plain MSA (app/SMS): «تمّت الموافقة على طلبك.»
- Neutral Saudi spoken (service): «أبشر، طلبك انقبل.» (not Egyptian-style «اتقبل»)

## Check before delivering

- [ ] Saudi, not Egyptian: conversational copy uses the Neutral Saudi spoken or Hijazi columns of the vocabulary table; none of «عايز»، «دلوقتي»، «مش»، «أوي»، «إيه» (what), «حضرتك», or «اتـ» passives («اتقبل», «اتلغى»; Saudi «انقبل»).
- [ ] Saudi, not Levantine: none of «بدّي»، «هلّق»، «شو»، «هيك»، «منيح»، «عم + verb»، «رح».
- [ ] Saudi, not other Gulf: national copy has none of the Kuwaiti/Emirati «شلون»، «جذي»، «شحالك»; voice-over is checked by listening, not only by script (`../business/content-production.md`).
- [ ] Saudi terms from Defaults are used in documents.
- [ ] Register: legal, financial and official text is MSA throughout; each sentence holds one register.
- [ ] Greetings and idioms are Arabic originals («أهلًا أحمد» / «حيّاك الله يا أحمد» for «هاي أحمد!»), with no "Dear user" calques.
- [ ] Honorifics: one title and one suffix per recipient; royal and ministerial titles confirmed.
- [ ] Religious formulae appear only in letters and occasion greetings; UI and ad copy stay plain.
- [ ] Gender: one gender per message, neutral nouns where they work.

## Sources

Dialect usage is practice-based, not codified. Confirm official titles against the recipient's own office or the Saudi Press Agency, statute names against official legal databases, and letter format against the issuing body's template.

- Wikipedia, Najdi Arabic: https://en.wikipedia.org/wiki/Najdi_Arabic
- Wikipedia, Hejazi Arabic: https://en.wikipedia.org/wiki/Hejazi_Arabic
- Wikipedia, Gulf Arabic: https://en.wikipedia.org/wiki/Gulf_Arabic
- Wikipedia, House of Saud (royal styles): https://en.wikipedia.org/wiki/House_of_Saud
- Saudi administrative letter phrasing: https://tryadel.sa/blog/دليل-صياغة-الخطابات-والمكاتبات-الادارية-الاحترافية
- Ministry of Finance leadership page (title usage example): https://mof.gov.sa/en/about/Ministryleaders/Pages/default.aspx
- «تبي» / «تبغى» by city (vendor blog, HalaAI): https://halaai.sa/blog/ai-arabic-nlp-saudi ; NCVC camping guide in dialect: https://ncvc.gov.sa/ar/Documents/camping2025/CampingCaravanGuide2025.pdf
- Census 2022 by region and nationality (GLMM reproducing GASTAT): https://gulfmigration.grc.net/?p=9681 ; https://gulfmigration.grc.net/?p=9655
