# Example: Arabic-first landing page for a grocery app

Arabic and English page copy and metadata for a grocery-delivery app; section order follows `references/business/marketing-channels-and-compliance.md`.

> Pattern: adapt, don't copy. «رفّ» (Raff) and every identifier below are invented placeholders. Each `[fill]` is a real figure from the business or the line is cut; reviews are real, attributed customers or nothing. Legal text needs a lawyer's review.

**Rules applied**
- Section order, trust strip, delivery and returns: [../business/marketing-channels-and-compliance.md](../business/marketing-channels-and-compliance.md) (Landing pages)
- Lines: Saudi spoken H1, verb-first CTAs, MSA FAQ: [../language/copywriting.md](../language/copywriting.md), [../language/copywriting-formulas.md](../language/copywriting-formulas.md)
- Required disclosures, 7-day window, B2C VAT-inclusive prices: [../business/sales-ecommerce.md](../business/sales-ecommerce.md)
- Riyal sign, Western digits, bidi isolation, RTL: [../localization/arabic-ui.md](../localization/arabic-ui.md)
- Arabic title and description, `hreflang`: [../localization/search-and-discovery.md](../localization/search-and-discovery.md)
- Tracking consent before pixels: [../localization/digital-product-launch.md](../localization/digital-product-launch.md)
- Slop pass and page-content patterns: [../language/arabic-slop.md](../language/arabic-slop.md)

Rendering notes: prices below are shown in plain text (`9 ر.س`); on the page, one component renders the SAMA riyal SVG to the left of the number with a space, accessible name «ريال سعودي». Phone, CR, VAT number and URLs sit in `<bdi dir="ltr">`. Page: `lang="ar-SA" dir="rtl"` at `/`, English at `/en/`.

## Meta (Arabic page)

| Tag | Value |
|---|---|
| `<title>` | توصيل مقاضي البيت خلال 45 دقيقة في الرياض \| رفّ |
| meta description | اطلب خضارك ومقاضي البيت من تطبيق رفّ، ويوصلك الطلب خلال 45 دقيقة في أحياء الرياض المشمولة. ادفع بمدى أو Apple Pay أو تابي. |
| `og:locale` | `ar_SA`, alternate `en_SA` |

"45 دقيقة" is an illustrative promise. Use it only when the business can meet it in the named zone and hours, with the order cut-off and exceptions stated. A median delivery time alone does not support an unconditional deadline; qualify or remove the promise.

## Page (Arabic)

**1. Hero**

> # مقاضيك عند بابك خلال 45 دقيقة
> في أحياء الرياض المشمولة، من الساعة 7 صباحًا إلى 1 بعد منتصف الليل.
> رسوم التوصيل 9 ر.س شاملة الضريبة، ومجانًا للطلبات فوق 150 ر.س.
> **[حمّل التطبيق]**

**2. Benefits, each with its proof**

| Benefit (Saudi spoken heading) | Proof line (MSA) |
|---|---|
| توصيل خلال 45 دقيقة | نسبة الطلبات المسلّمة خلال 45 دقيقة في الأحياء المشمولة خلال آخر 90 يومًا: [fill]%. |
| خضار وفاكهة طازجة، أو نبدّلها | إذا وصلك صنف تالف، نستبدله أو نعيد قيمته. صوّره من التطبيق، ويُفضَّل خلال 24 ساعة لنسرّع المعالجة. |
| اختر موعد التوصيل اللي يناسبك | مواعيد كل ساعة، ويمكنك تغيير الموعد قبل تجهيز الطلب. |
| ادفع بالطريقة اللي تريحك | مدى، وApple Pay، والبطاقات الائتمانية، والتقسيط مع تابي. |

Add another benefit only when it describes a real capability and has supporting evidence.

**3. Trust strip**

> شركة رفّ للتجارة
> الرقم الموحد: 7000000000 (مثال)، الرقم الضريبي: 300000000000003 (مثال)
> متجر موثّق في المركز السعودي للتنافسية والأعمال [شارة التوثيق بعد التحقق من طريقة عرضها الحالية]
> [شعارات وسائل الدفع: مدى، Apple Pay، Visa، Mastercard، تابي]
> «[نص مراجعة حقيقية]»، [الاسم الأول] من [المدينة]

Logos stay unmirrored. Real reviews only, with the customer's permission; no stock names.

**4. Delivery and returns**

| المنطقة | مدة التوصيل | الرسوم (شاملة الضريبة) |
|---|---|---|
| الرياض، الأحياء المشمولة | خلال 45 دقيقة، أو في الموعد الذي تختاره | 9 ر.س، ومجانًا فوق 150 ر.س |
| الرياض، باقي الأحياء | في اليوم التالي | 15 ر.س |
| خارج الرياض | لا نوصّل حاليًا | |

> **الاسترجاع:** يحق لك إرجاع الصنف خلال الأيام السبعة التالية لاستلامه إذا لم تستخدمه أو تنتفع به ولم ينطبق عليه استثناء نظامي. يُستثنى الصنف المعرّض للتلف خلال هذه المدة، أو الذي يتعذّر بيعه مجددًا لأسباب صحية. وإذا وصلك صنف تالف أو معيب، نستبدله أو نعيد قيمته. [سياسة الاسترجاع كاملة]
> **الدعم:** واتساب +966 5X XXX XXXX يوميًا من 8:00 صباحًا إلى 12:00 منتصف الليل بتوقيت الرياض.

Map the statutory window and exclusions to the current E-Commerce Law text (**verify**); store policy in `references/examples/store-policies.md`.

**5. FAQ (MSA)**

- **ما طرق الدفع المتاحة؟** بطاقة مدى، وApple Pay، والبطاقات الائتمانية، والتقسيط عبر تابي. لا نقبل الدفع عند الاستلام حاليًا.
- **هل الأسعار شاملة ضريبة القيمة المضافة؟** نعم، جميع الأسعار المعروضة شاملة الضريبة، وتصلك فاتورة ضريبية إلكترونية مع كل طلب.
- **ما المناطق التي تخدمونها؟** نوصّل حاليًا داخل الرياض فقط. أدخل عنوانك في التطبيق لتعرف مدة التوصيل إلى حيّك.
- **كيف أُرجع منتجًا؟** اختر الطلب من «طلباتي» ثم «إرجاع منتج». نستلم المنتج من بابك، ونعيد المبلغ إلى وسيلة الدفع الأصلية خلال [fill] أيام عمل من استلامه.
- **ماذا لو وصل منتج تالف أو ناقص؟** أبلغنا من التطبيق مع صورة، ونستبدله أو نعيد قيمته. نرجو الإبلاغ خلال 24 ساعة لنسرّع المعالجة، ولا تُسقط هذه المدة حقك النظامي في إرجاع المعيب.
- **هل يشمل الضمان الأجهزة الصغيرة؟** نعم، تخضع الأجهزة لضمان الشركة المصنّعة المذكور في صفحة كل منتج.

**6. Closing CTA**

> ## مقاضي الأسبوع؟ خلّها علينا
> **[حمّل التطبيق]**   [كلّمنا على واتساب]

## Page (English)

Transcreated, not word-for-word; same facts, same `[fill]` slots.

| Tag | Value |
|---|---|
| `<title>` | Grocery delivery in 45 minutes in Riyadh \| Raff |
| meta description | Order fresh produce and household groceries on the Raff app, delivered within 45 minutes in covered Riyadh districts. Pay with mada, Apple Pay or Tabby. |

> # Groceries at your door in 45 minutes
> Covered Riyadh districts, 7 am to 1 am. Delivery SAR 9 incl. VAT; free over SAR 150.
> **[Download the app]**

Benefits: *Delivery in 45 minutes* (covered districts, last 90 days: [fill]% delivered within 45 minutes) · *Fresh, or we replace it* (we replace or refund a damaged item; photo it in the app, ideally within 24 hours, so we can act fast) · *Pick your slot* (hourly slots, changeable until packing starts) · *Pay your way* (mada, Apple Pay, credit cards, Tabby instalments).

Trust strip: Raff Trading Company · CR / Unified No. 7000000000 (placeholder) · VAT No. 300000000000003 (placeholder) · Business Platform verified store · payment logos · real reviews with first name and city.

Delivery and returns: covered Riyadh districts within 45 minutes or your slot (SAR 9, free over SAR 150); other Riyadh districts next day (SAR 15); outside Riyadh not yet served. You may return an eligible item in the seven days following delivery if you have neither used it nor benefited from it. The withdrawal right excludes items liable to spoil during those seven days and items that cannot be resold for health reasons. We replace or refund items that arrive damaged or defective. WhatsApp support daily 8 am–midnight, Riyadh time.

**FAQ**
- How can I pay? mada, Apple Pay, credit cards, or Tabby instalments. We don't take cash on delivery yet.
- Do prices include VAT? Yes. Every price shown includes VAT, and each order comes with an electronic tax invoice.
- Where do you deliver? Riyadh only for now. Enter your address in the app to see the delivery time to your district.
- How do I return an item? Open the order in "My orders" and choose "Return an item". We collect it from your door and refund the original payment method within [fill] business days of receiving it.
- What if an item arrives damaged or missing? Tell us in the app with a photo, and we'll replace or refund it. Please report within 24 hours so we can act fast; that window is a request and doesn't limit your statutory rights for defective items.
- Are small appliances under warranty? Yes, the manufacturer's warranty shown on each product page applies.

Closing: *Weekly shop? Leave it to us.* [Download the app] · [Chat on WhatsApp]

## Checks run

- Slop pass: no «يتم», «بشكل», «الخاص بك» or «قم بـ»; no "leading/innovative" filler. All figures are illustrative and must be replaced with business evidence or removed before publication.
- Register: H1 and benefit headings Saudi spoken («اللي يناسبك», «خلّها علينا»); proof lines, returns and FAQ in MSA; one register per line.
- «اللي» in two benefit headings is spoken Saudi; switch to «الذي» if the brand voice is MSA throughout [verify].
- Free delivery over a threshold is a standing price rule here; if it runs as a time-limited offer, it needs an MoC promotion licence (**verify**).
- Pixels fire only after the Arabic/English consent banner choice.
