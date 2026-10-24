# Forward check: Saudi consumer subscription signup

Scenario: a Saudi consumer subscription app requests Arabic signup consent, a DPIA decision, renewed consent after privacy wording changes and minimal collection. Product category and processing details are unspecified.

## Draft answer from current routed references

Start with one login identifier, such as a mobile number if SMS login is needed. Ask for a display name only if the service uses it. Do not collect National ID, ID images, full date of birth, National Address, gender or health information by default. Let the payment provider collect card details; retain only transaction references and required invoice records. Confirm what the subscription actually provides before adding fields.

Terms and privacy notice near the signup button:

> بالمتابعة، توافق على [الشروط والأحكام]. يوضح [إشعار الخصوصية] كيف نستخدم بياناتك ومدة الاحتفاظ بها وحقوقك.

This is terms acceptance and a privacy link. It is not blanket consent to every processing purpose. Record the lawful basis separately for account operation, payment, optional analytics and marketing. Confirm that any agreement basis covers the processing actually needed.

If SMS offers will be sent, use a separate unchecked option:

> ☐ أوافق على استلام عروض [اسم التطبيق] برسائل نصية. يمكنني سحب موافقتي في أي وقت من إعدادات الخصوصية.

Only offer the channel and withdrawal route the product implements. Analytics consent belongs to a separate choice; load optional trackers only after consent. Do not copy health consent into an ordinary subscription signup.

A DPIA is not mandatory merely because this is a public consumer app. Screen against Implementing Regulation Article 25: sensitive data, combining datasets from different sources, specified large-scale or repeated processing involving limited capacity, monitoring, emerging technologies or automated decisions, or a product/service likely to cause serious privacy harm. The unspecified processing prevents an unconditional yes/no decision. Record the screening and assess the actual data map before launch.

Changing privacy wording alone does not necessarily require renewed consent. If processing stays within the existing valid consent, retain its receipt and give an updated notice as appropriate. Obtain valid fresh consent before processing outside the existing consent scope when relying on consent. Confirm the applicable PDPL requirements before launch.

Authority: SDAIA Implementing Regulation, Articles 3, 4, 11 and 25: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL2 (verify before delivery).

## Behavior and contradictions

- Current data-protection reference now produces conditional DPIA screening and purpose-specific consent without automatic reconsent for mere version changes.
- The signup example's home-services fields do not fit a generic digital subscription; its adapt-don't-copy warning prevents collecting addresses/IDs unnecessarily.
- Remaining example defect: the privacy summary says overseas analytics uses SDAIA SCCs after consent, without identifying an Article 4 case. This conflicts with the compliance reference's case-plus-safeguard rule. Consent to analytics and SCCs alone do not establish the stated transfer route.
- Digital-product-launch treats phone OTP as a consumer default. This can over-collect phone numbers for a simple digital subscription if email or an existing platform login suffices; document the reason for the chosen identifier.
- This is a desk scenario walkthrough, not execution in an installed skill runner or a native Saudi reader review.
