# Example: transactional messaging and UI states

Choose one language per WhatsApp message. For a bilingual email receipt, show Arabic first.
The UI examples cover empty orders, lost connections, a 404 and pending Nafath verification.

> Replace the fictional brand «مرساة» (Marsa), `marsa.example` and all identifiers
> with your own details. Check every Arabic line marked **[verify]** with a native reviewer before shipping.

**Rules applied**
- Transactional messaging, OTP content, separate language sends, email `dir="rtl"` order:
  [../language/communication-defaults.md](../language/communication-defaults.md)
- Honest states, bidi isolation, Western digits, plain-text `ر.س`:
  [../localization/arabic-ui.md](../localization/arabic-ui.md)
- Screen state inventory: [../localization/forms-validation-and-ux.md](../localization/forms-validation-and-ux.md)
- Product terms and named placeholders:
  [../language/termbase-and-ui-strings.md](../language/termbase-and-ui-strings.md)
- Receipt vs tax invoice terms: [../compliance/tax-einvoicing.md](../compliance/tax-einvoicing.md)
- Register (MSA for UI/service notices) and slop pass:
  [../language/dialects.md](../language/dialects.md),
  [../language/arabic-slop.md](../language/arabic-slop.md)

## WhatsApp templates (separate AR / EN sends)

Select one approved language variant per recipient. Isolate LTR values in rendered utility
messages where supported. Keep the values passed to the provider unchanged.

### Authentication (OTP)

For the [Twilio example](../language/communication-defaults.md#transactional-messaging), request
one Arabic and one English authentication template. Enable the safety warning, set the expiry
notice to match the server (e.g. 5 minutes), and choose the copy-code button with approved text.
Preview both versions and check their approval status. A pending template cannot go live.
Send only the approved version in the user's language, with the code as its variable.

For payment approval, put the merchant and amount on the provider's confirmation screen.
For editable SMS copy, use the [SMS example](../language/communication-defaults.md#transactional-messaging).

### Utility (order confirmed + out for delivery)

- **Order confirmed (AR) [verify]:**
  `أكّدنا طلبك رقم {order_id} بمبلغ {amount} ر.س. يمكنك متابعة حالة الطلب من التطبيق.`
- **Order confirmed (EN):**
  `Your order {order_id} for SAR {amount} is confirmed. Track status in the Marsa app.`
- **Out for delivery (AR) [verify]:**
  `طلبك {order_id} في الطريق إليك. سيصلك إشعار عند الوصول.`
- **Out for delivery (EN):**
  `Your order {order_id} is out for delivery. We will notify you on arrival.`

## Email receipt (bilingual, Arabic block first)

Use a plain receipt (`إيصال`) only when it is not a ZATCA tax invoice (`فاتورة ضريبية مبسطة`,
`references/compliance/tax-einvoicing.md`). Render the Arabic `dir="rtl"` block first, followed by
the English `dir="ltr"` block, and set the email subject in the user's primary language.

| Field | Arabic (`dir="rtl"`) [verify] | English (`dir="ltr"`) |
|---|---|---|
| Subject | `إيصال الدفع — الطلب {order_id}` | `Payment receipt — Order {order_id}` |
| Heading | `تم استلام الدفع` | `Payment received` |
| Body | `شكرًا لاستخدامك مرساة. استلمنا مبلغ {amount} ر.س للطلب {order_id} بتاريخ {date}.` | `Thank you for using Marsa. We received SAR {amount} for order {order_id} on {date}.` |
| Payment line | `وسيلة الدفع: البطاقة المنتهية بـ {last4}` | `Payment method: Card ending in {last4}` |
| Tax note | `هذا الإيصال لإثبات الدفع وليس فاتورة ضريبية.` | `This receipt confirms payment and is not a tax invoice.` |
| Support | `للمساعدة، تواصل مع خدمة العملاء: {support_url}` | `Need help? Contact support: {support_url}` |

In HTML receipts use `<bdi dir="ltr">{order_id}</bdi>`, `<bdi dir="ltr">{last4}</bdi>` and `<bdi dir="ltr">{support_url}</bdi>` for Latin identifiers and URLs. Test copied text in both directions using the [email guide](../localization/arabic-documents-and-email.md).

## UI states (plain MSA)

Keep labels as verbal nouns or neutral statements, avoid «قم بـ» and «الخاص بك», and reflect
only confirmed backend states (`references/localization/arabic-ui.md`).

| State | Arabic title [verify] | Arabic body & action [verify] | English equivalent |
|---|---|---|---|
| Empty (orders) | `لا توجد طلبات حتى الآن` | `ستظهر طلباتك هنا بعد إتمام أول طلب.` · CTA: `تصفّح الخدمات` | `No orders yet` / `Your orders will appear here after your first booking.` · `Browse services` |
| Offline | `لا يوجد اتصال بالإنترنت` | `تحقق من اتصالك بالشبكة ثم أعد المحاولة.` · CTA: `إعادة المحاولة` | `No internet connection` / `Check your network connection and try again.` · `Retry` |
| 404 (not found) | `الصفحة غير موجودة` | `تعذّر العثور على الصفحة المطلوبة أو ربما نُقلت.` · CTA: `العودة إلى الرئيسية` | `Page not found` / `The page could not be found or may have moved.` · `Back to home` |
| Nafath pending | `بانتظار تأكيد نفاذ` | `افتح تطبيق نفاذ واختر الرقم {nafath_num} لإتمام التحقق. لا تغلق هذه الصفحة.` · Secondary: `إلغاء` | `Waiting for Nafath confirmation` / `Open the Nafath app and select {nafath_num} to verify. Keep this page open.` · `Cancel` |
