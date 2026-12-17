# Saudi Arabic: registers and dialects

Speech varies within cities, families and generations, so pick the register from the audience and the channel.

## Defaults

- Use Saudi administrative MSA for official, legal and binding text. Switch to plain MSA for help, bank messages and verification codes.
- UI labels use verbal nouns such as «متابعة». Match conversational copy to the brand.
- For a national audience, choose widely understood Saudi expressions. Have someone familiar with the community write or review regional speech.
- Keep one register per sentence. A button can use a different register from a headline.
- Keep labels gender-neutral. Where a noun or verb must agree, match the gender and number of the person or group addressed.
- Write «نظام» in Saudi statute titles as issued, «جوال» for mobile, and «الهوية الوطنية» or «هوية مقيم» depending on the holder.
- Keep [verify] on customer-facing Arabic awaiting native review, and record whether local review is complete.

## Decision guide

- Addressed to an official or institution → official letter format with the correct honorific (below).
- Customer already writing in a register → mirror it (MSA in, MSA out).

Ask the user if you lack the brand voice for customer copy, the recipient's exact title or rank, or the intended audience's gender for a targeted campaign. Also ask if a regional campaign has no local reviewer.

## Official letters and conversational Arabic

### Saudi official written style

Official Saudi writing is standard MSA in grammar and spelling. It reads as Saudi (not Egyptian, Levantine or Emirati MSA) because of its administrative formulae and terms, such as «إفادة»، «المشفوعات»، «حيال»، «ما يلزم».

#### Official letter skeleton (خطاب رسمي)
Follow the issuing body's own template where one exists.
```
                                         [شعار الجهة واسمها]
الرقم: ........
التاريخ: ../../1448هـ  الموافق ../../2026م
المرفقات: ........
الموضوع: ........

سعادة مدير عام [اسم الجهة] المحترم

السلام عليكم ورحمة الله وبركاته، وبعد:

فإشارةً إلى خطاب سعادتكم رقم (...) وتاريخ ../../....هـ بشأن ........،
نفيد سعادتكم بأنه ........

وعليه، نأمل التكرم بالاطلاع والإيعاز بما يلزم.

وتفضلوا بقبول خالص التحية والتقدير.

                                         [المسمى الوظيفي]
                                         [الاسم]
                                         [التوقيع]
```
- Address the recipient by the title-based pronoun throughout («سعادتكم»، «معاليكم»، «سموكم»). A bare «أنتم» is wrong here.
- The institution usually speaks in the first-person plural («نفيدكم»).
- Punctuation follows the office template; a single full stop is enough in the closing.
- Dates: follow the issuing body's template. Traditionally Hijri first, then «الموافق» and Gregorian; many bodies now lead with Gregorian. Generate Hijri dates in code (`references/core/calendar-time.md`). Keep digits consistent within a document.

#### Standard formulae
| Function | Common phrases |
|---|---|
| Reference | «إشارةً إلى…»، «بناءً على…»، «إلحاقًا بخطابنا رقم…» |
| Informing | «نفيدكم بأن…»، «نحيطكم علمًا بأن…» |
| Requesting | «نأمل التكرم بـ…»، «نرجو التكرم بالاطلاع والإفادة» |
| Attaching | «تجدون برفقه…»، «مرفق طيه…» |
| Consequence | «وعليه…»، «وبناءً عليه…» |
| Closing | «وتقبلوا خالص التحية والتقدير»، «شاكرين ومقدرين تعاونكم» |

Style: impersonal and formal; prefer direct passives («يُعتمد»، «يُعمل به») over chains of «يتمّ + مصدر». Name the state in full («المملكة العربية السعودية» / "the Kingdom of Saudi Arabia") on first mention, then «المملكة» / "the Kingdom". Legal instruments: «نظام»، «اللائحة التنفيذية»، «تعميم»، «قرار وزاري»، «أمر ملكي»، «مرسوم ملكي».

#### Honorifics (ألقاب)
| Recipient | Title | Pronoun / suffix |
|---|---|---|
| The King | «خادم الحرمين الشريفين الملك …» | «حفظه الله» |
| Royal recipient | Copy the full published style, including «الملكي» and gender where applicable | «سموكم» |
| Minister or official styled «معالي» by the office | «معالي» | «معاليكم» |
| Director general, ambassador or other official styled «سعادة» by the office | «سعادة» | «سعادتكم» |
| The Grand Mufti, some senior scholars | «سماحة المفتي العام …»، «سماحة الشيخ …» | «سماحتكم» |
| Religious scholars, judges | «فضيلة الشيخ …» | «فضيلتكم» |
| Others (formal) | «الأستاذ/ة»، «الدكتور/ة»، «المهندس/ة» | «المحترم/ة» |
| Organisation | «السادة في [اسم الجهة]» | «المحترمون» when used in a heading |

Take the title from the recipient's current official listing. For a deputy or an ambassador, confirm the rank and the office's own form of address. «المحترم» or «المحترمة» and any prayer formula follow the recipient and the office template.

#### Personal names in address
For four-part names, see `references/localization/fields/identity.md`. Use title plus name and avoid «حضرتك» (`references/language/communication-defaults.md`).

All the following conventions are **inferred**. Use the same professional titles for women (الأستاذة، الدكتورة، المهندسة). Mirror a kunya («أبو فلان») only when the customer uses it and never assign or guess one. When reading «آل» or a family name, never infer tribe.

### Widely understood Saudi conversational Arabic

For a national conversational brief, write widely understood urban Saudi wording and skip regional accent. Campaigns and service channels often sound Najdi, but institutions also use MSA and other registers. "Neutral Saudi spoken Arabic" is **product default**, not a codified linguistic category; the client's voice guide and local reviewer win. Saudi bodies sometimes publish in dialect themselves (NCVC's «دليل الكشتة»): attested usage, not a standard.
- Safe forms: future «بـ» («بنرسل لك»), «أبغى/تبغى» or «أبي/تبي» (both Saudi; a vendor pairs «تبي» with Riyadh and «تبغى» with Jeddah, **secondary-only**; pick one per brand and stay with it), «وش»، «ليش»، «وين»، «الحين»، «مرّة» (very), negation «ما» (verbs) and «مو» (nouns/adjectives), service phrases «أبشر» / «أبشري»، «حيّاك الله»، «يعطيك العافية»، «ولا يهمك». "We": «حنّا» sounds Najdi, «إحنا» Hijazi or urban; pick one per brand or drop the pronoun («بالخدمة»، «موجودين لك»).
- Replace with the forms above: kaskasa spellings («عليتس»), heavy Bedouin or local slang, «گ/ڨ» for ق (write ق), «أنتو» in formal channels.
- Spell shared words the familiar way. «مرّة» can mean “very” or “once”; context tells them apart.

Service examples awaiting native review:

- «حيّاك الله! سجّل برقم جوالك وبنرسل لك رمز التحقق.» [verify]
- ما وصلك الرمز؟ اضغط على «إعادة الإرسال». [verify]
- «طلبك انقبل. بنبلغك إذا طلع للتوصيل.» [verify]
- «يعطيك العافية على صبرك. انحلّت المشكلة. إذا احتجت شي ثاني، تواصل معنا.» [verify]

Bank alerts and government transactions stay in plain MSA.

### Regional dialects

- Najdi (Riyadh, Qassim, Ha'il and several Bedouin varieties): one influence on the national conversational default used here. Do not read social status into a speaker's dialect.
- In urban Hijazi conversation, forms such as «إيش»، «فين» and «دحين» can be natural. «حنرسل لك» means “we'll send to you”. Shared words with Egyptian Arabic do not establish an Egyptian voice. [verify]
- Eastern Province speech varies within Al-Ahsa, Qatif and the Dammam area. A Gulf-shared word can be local to a speaker. Check the whole performance with a reviewer from the intended community. [verify]
- Jazan, Asir, Al-Bahah and Najran have distinct local varieties. One community's sounds do not carry over to dialogue elsewhere. Keep local lines [verify].
- Hail, Tabuk, Al-Jawf, Northern Borders and AlUla also need place-specific review. For a broad audience, plain MSA or familiar Saudi conversational wording works. Keep proposed regional forms [verify].

#### Common words by region and register
Common, well-attested usage; regional forms outside the table vary by speaker.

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
- Saudi conversational service reply «طلبك انقبل.» [verify]

## Check before delivering

- [ ] Check for Egyptian «عايز» or «دلوقتي», Levantine «شو» or «هلّق», and Emirati «شحالك» when the brief calls for Saudi speech.
- [ ] Judge shared forms in context; «شلون» occurs in Saudi varieties. For voice-over, listen with a local reviewer.
- [ ] Where the channel calls for a greeting, use an idiomatic one such as «أهلًا يا أحمد» or «حيّاك الله يا أحمد». [verify]
- [ ] Honorifics: one title and one suffix per recipient; royal and ministerial titles confirmed. Gender: one per message, neutral nouns where they work.

For ministerial salutations use the [B2G example](../examples/b2g-letter.md). Follow the entity template and use one closing honorific.

## Sources

[Sources for this guide](../citations/language/dialects.md)
