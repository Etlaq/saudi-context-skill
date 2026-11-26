# Example: proposal letter from a company to a minister

An unsolicited proposal to a minister, copied to the relevant deputy minister, with a bilingual cover email.

> **Pattern: adapt, don't copy.** «شركة مرقاة للحلول الرقمية» (Mirqat), its identifiers and the domain `mirqat.example` are invented; the ministry, programme and deputy ministry are placeholders. Confirm each against the ministry's own site or the Saudi Press Agency before sending, and use the ministry's own template or correspondence portal where it has one.

**Rules applied**
- Letter skeleton, formulae, honorifics, one suffix per recipient: [../language/dialects.md](../language/dialects.md) (Saudi official written style)
- B2G register, measured tone, context before evidence: [../language/copywriting.md](../language/copywriting.md), [../language/communication-defaults.md](../language/communication-defaults.md) (One-to-one business communication)
- Proposal outline, Etimad, no gifts, inquiry channels: [../business/b2b-b2g-sales.md](../business/b2b-b2g-sales.md)
- Hijri via Umm al-Qura, both calendars: [../core/calendar-time.md](../core/calendar-time.md)
- Hosting claims: [../compliance/data-protection.md](../compliance/data-protection.md); slop pass: [../language/arabic-slop.md](../language/arabic-slop.md)

**Before writing:** if the subject is already in an open tender on Etimad, don't write to the minister; use the tender's inquiry channel only. Add a programme and KPI line only when the entity's strategy or the request calls for it, and take both from the programme page. Official Arabic-only letters often use Arabic-Indic digits (`٠–٩`); this template uses Western `0–9` — match the entity's template or portal and keep one digit system throughout (`references/localization/arabic-ui.md`).

## Routing choice

| Situation | Address | Copy to |
|---|---|---|
| Proposal needs the minister's sponsorship (this example) | «معالي وزير [اسم الوزارة]» | The deputy minister for the sector |
| Operational proposal within one sector | «معالي / سعادة وكيل الوزارة لـ[القطاع]»: «معالي» only for the top civil-service grade, otherwise «سعادة» (confirm rank) | The sector's director general («سعادة») |

## Letter (Arabic, formal MSA)

```
[شعار الشركة]
شركة مرقاة للحلول الرقمية (شركة ذات مسؤولية محدودة)
الرقم الموحد: 7000000000 (مثال)    الرقم الضريبي: 300000000000003 (مثال)
الرياض، [العنوان الوطني]    هاتف: +966 11 XXX XXXX    info@mirqat.example

الرقم: م ر/خ/2026/045
التاريخ: 14/05/1448هـ الموافق 25/10/2026م
المرفقات: (3)
الموضوع: تقديم مقترح لتشغيل تجريبي لخدمة حجز مواعيد المستفيدين

معالي وزير [اسم الوزارة]                                        المحترم

السلام عليكم ورحمة الله وبركاته، وبعد:

فيسرّ شركة مرقاة للحلول الرقمية أن تتقدّم إلى معاليكم بمقترح لتشغيل منصة حجز
مواعيد المستفيدين تشغيلًا تجريبيًا في فرعين من فروع الوزارة، إسهامًا في تحقيق
(اختياري) مستهدف [اسم المستهدف ورقمه] ضمن [اسم البرنامج المعني من برامج تحقيق رؤية المملكة 2030].

ويتضمن المقترح ما يلي:
1. تشغيلًا تجريبيًا مدته ثلاثة أشهر في فرعين تحددهما الوزارة، وفق ما تقرره
   من ترتيبات نظامية.
2. استضافة البيانات كاملةً داخل المملكة لدى مزوّد خدمات سحابية مرخّص من هيئة
   الاتصالات والفضاء والتقنية.
3. قياس أثر التجربة بمؤشر تعتمده الوزارة، مثل متوسط مدة انتظار المستفيد في
   الفرع، مقارنةً بخط أساس يُرصد قبل بدء التشغيل.
4. فريق تنفيذ مقرّه الرياض، نسبة السعوديين فيه [fill]%.

وقد نفّذت الشركة خدمات مماثلة لدى [جهة مرجعية، بعد موافقتها على ذكر اسمها]،
ويُرفق طيّه المقترح الفني، وملخص الخبرات السابقة، والشهادات النظامية للشركة.

وعليه، نأمل التكرم بالاطلاع، والتوجيه بإحالة المقترح إلى الجهة المختصة لدراسته،
ونتشرف بعرضه على فريق الوزارة في الموعد الذي ترونه مناسبًا.

وتقبلوا معاليكم خالص التحية والتقدير،،،

                                              الرئيس التنفيذي
                                              [الاسم]
                                              [التوقيع]    [ختم الشركة]

نسخة مع التحية إلى: سعادة وكيل الوزارة لـ[القطاع المعني]    المحترم
```

Notes:
- **Date:** 14 Jumada al-Ula 1448 = Sunday 25 October 2026, computed with `islamic-umalqura`; a Sunday, so a working day. Traditional order is Hijri then «الموافق» Gregorian; follow the ministry's template if it leads with Gregorian. Digits are Western throughout; Arabic-Indic is fine if the whole letter uses them.
- **Suffix:** one per recipient. This example uses «المحترم»; many ministries' own correspondence uses «حفظه الله» for the minister [verify against the ministry's usage]. Never both.
- **Pronoun:** «معاليكم» throughout; the company speaks in the first-person plural («نأمل»، «نتشرف»).
- **Claims:** a reference customer only with its permission; an NCA or hosting claim only with a certificate in the attachments.
- **The copy line:** the deputy minister's title and rank are placeholders; «سعادة» is wrong for a deputy at the top grade (`references/language/dialects.md`).

## Cover email (bilingual, Arabic block first)

**To:** the minister's office address or the ministry's correspondence portal (placeholder: `minister-office@ministry.example`)
**Subject** (Arabic, the recipient's language): مقترح تشغيل تجريبي لحجز مواعيد المستفيدين | شركة مرقاة
(English gloss: Proposal: pilot of beneficiary appointment booking | Mirqat)

```
سعادة مدير مكتب معالي الوزير                                    المحترم

السلام عليكم ورحمة الله وبركاته،
أرجو أن تكونوا بخير.

نتشرف بأن نرفق لسعادتكم خطاب شركة مرقاة للحلول الرقمية الموجّه إلى معالي الوزير
بشأن مقترح تشغيل تجريبي لخدمة حجز مواعيد المستفيدين، ومرفقاته الثلاثة.

نأمل التكرم بعرضه على معاليه، ونحن على استعداد لتقديم أي إيضاح يحتاجه فريق الوزارة.

وتقبلوا خالص التحية والتقدير،
[الاسم]
الرئيس التنفيذي، شركة مرقاة للحلول الرقمية
جوال: +966 5X XXX XXXX
```

```
Dear [title] [name], Director of the Office of His Excellency the Minister,

Please find attached a letter from Mirqat Digital Solutions to His Excellency
the Minister, submitting a proposal to pilot a beneficiary appointment-booking
service, with its three attachments.

Please present it to His Excellency. We are
ready to provide any clarification the Ministry's team may need.

With best regards,
[Name]
Chief Executive Officer, Mirqat Digital Solutions
Mobile: +966 5X XXX XXXX
```

Notes: send in Riyadh business hours, Sunday to Thursday, outside Ramadan's last ten days and Eid; attach the signed letter as PDF with the Arabic font embedded. The office director's title («سعادة») is an assumption [verify]. Follow up by phone or email after about two weeks; a voice note is not a confirmation (`references/business/business-culture.md`).

## Slop and register pass

- Formulae are the `references/language/dialects.md` set («يسرّ… أن تتقدّم»، «نأمل التكرم بالاطلاع»، «وعليه»، «يُرفق طيّه»); no «يتم + مصدر» chains, no «بشكل», no «قام بـ».
- No sales superlatives, slang or emoji; evidence before the request.
- [verify] «والتوجيه بإحالة المقترح إلى الجهة المختصة» as the request formula; an alternative is «والإيعاز بما يلزم».
