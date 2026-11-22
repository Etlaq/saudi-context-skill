# Saudi Arabic: registers and dialects

Speech varies within cities, families and generations. Choose a register for the audience and channel.

## Defaults

- Use Saudi administrative MSA for official, legal and binding text.
- Use plain MSA for help, bank messages and verification codes.
- Use verbal nouns for UI labels, such as «متابعة». Match conversational copy to the brand.
- Use widely understood Saudi wording for a national conversational brief.
- Use regional speech when someone familiar with that community writes or reviews it.
- Keep one register per sentence. A button can use a different register from a headline.
- Use neutral labels. Match gender and number to the person or group addressed.
- Use «نظام» in Saudi statute titles as issued, «جوال» for mobile and «الهوية الوطنية» or «هوية مقيم» as applicable.
- Keep [verify] on customer-facing Arabic awaiting native review.

## Decision guide

- Addressed to an official or institution → official letter format with the correct honorific (below).
- Customer already writing in a register → mirror it (MSA in, MSA out).

**Ask the user when:** the brand voice (formal vs playful) is unknown for customer-facing copy; a regional campaign has no local reviewer; the recipient's exact title or rank is unknown (royal, minister vs deputy minister); or a targeted campaign's audience gender is unclear.

## Core knowledge

### Saudi official written style

Official Saudi writing is standard MSA in grammar and spelling. What makes it read as Saudi (not Egyptian, Levantine or Emirati MSA) is its administrative formulae and terms, such as «إفادة»، «المشفوعات»، «حيال»، «ما يلزم».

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
- Use the title-based pronoun throughout («سعادتكم»، «معاليكم»، «سموكم»), not a bare «أنتم».
- The institution usually speaks in the first-person plural («نفيدكم»).
- Follow the office template for punctuation. A single full stop is sufficient in the closing.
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

Use the recipient's current official listing. For a deputy or ambassador, confirm rank and the office's own form of address. Match «المحترم» or «المحترمة» and any prayer formula to the recipient and the office template.

#### Personal names in address
Four-part name structure: `references/localization/fields/identity.md`; title plus name, no «حضرتك»: `references/language/communication-defaults.md`. All **inferred**: women professionals take the same titles (الأستاذة، الدكتورة، المهندسة); mirror a kunya («أبو فلان») only when the customer uses it, never assign or guess one; never infer tribe from «آل» or a family name.

### Widely understood Saudi conversational Arabic

For a national conversational brief, use widely understood urban Saudi wording and don't imitate a regional accent. Campaigns and service channels often sound Najdi, but institutions also use MSA and other registers. "Neutral Saudi spoken Arabic" is **product default**, not a codified linguistic category; the client's voice guide and local reviewer win. Saudi bodies sometimes publish in dialect themselves (NCVC's «دليل الكشتة»): attested usage, not a standard.
- Use: future «بـ» («بنرسل لك»), «أبغى/تبغى» or «أبي/تبي» (both Saudi; a vendor pairs «تبي» with Riyadh and «تبغى» with Jeddah, **secondary-only**; pick one per brand and keep it), «وش»، «ليش»، «وين»، «الحين»، «مرّة» (very), negation «ما» (verbs) and «مو» (nouns/adjectives), service phrases «أبشر» / «أبشري»، «حيّاك الله»، «يعطيك العافية»، «ولا يهمك». "We": «حنّا» sounds Najdi, «إحنا» Hijazi or urban; pick one per brand or drop the pronoun («بالخدمة»، «موجودين لك»).
- Replace with the forms above: kaskasa spellings («عليتس»), heavy Bedouin or local slang, «گ/ڨ» for ق (write ق), «أنتو» in formal channels.
- Write shared words in familiar Arabic spelling. «مرّة» can mean “very” or “once”. Context distinguishes the meanings.

Service examples awaiting native review:

- «حيّاك الله! سجّل برقم جوالك وبنرسل لك رمز التحقق.» [verify]
- ما وصلك الرمز؟ اضغط على «إعادة الإرسال». [verify]
- «طلبك انقبل. بنبلغك إذا طلع للتوصيل.» [verify]
- «يعطيك العافية على صبرك. انحلّت المشكلة. إذا احتجت شي ثاني، تواصل معنا.» [verify]

Use plain MSA for bank alerts and government transactions.

### Regional dialects (orientation only)

- Najdi (Riyadh, Qassim, Ha'il and several Bedouin varieties): one influence on the national conversational default used here. Don't read social status into a speaker's dialect.
- In urban Hijazi conversation, forms such as «إيش»، «فين» and «دحين» can be natural. «حنرسل لك» means “we'll send to you”. Shared words with Egyptian Arabic do not establish an Egyptian voice. [verify]
- Eastern Province speech varies within Al-Ahsa, Qatif and the Dammam area. A Gulf-shared word can be local to a speaker. Check the whole performance with a reviewer from the intended community. [verify]
- Jazan, Asir, Al-Bahah and Najran have distinct local varieties. A description of one community's sounds is insufficient for dialogue elsewhere. Keep local lines [verify].
- Hail, Tabuk, Al-Jawf, Northern Borders and AlUla also need place-specific review. For a broad audience use plain MSA or familiar Saudi conversational wording. Keep proposed regional forms [verify].

#### High-value vocabulary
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

Record whether local review is complete. Keep unresolved lines marked [verify].

## Check before delivering

- [ ] Check for Egyptian «عايز» or «دلوقتي», Levantine «شو» or «هلّق», and Emirati «شحالك» when the brief calls for Saudi speech.
- [ ] Assess shared forms in context. «شلون» occurs in Saudi varieties. Check voice-over by listening with a local reviewer.
- [ ] Register: Saudi terms from Defaults in documents; legal, financial and official text MSA throughout; each sentence holds one register.
- [ ] Use an idiomatic greeting, such as «أهلًا يا أحمد» or «حيّاك الله يا أحمد», when the channel calls for one. [verify]
- [ ] Honorifics: one title and one suffix per recipient; royal and ministerial titles confirmed. Gender: one per message, neutral nouns where they work.
- [ ] Greetings fit the channel. Everyday courtesies such as «حيّاك الله» can suit service conversations.

## Sources

[Sources for this guide](../citations/language/dialects.md)
