# Food delivery and events review

14 December 2026 · df20aa2 · Codex (GPT-6, food and events sub-agent)

**27 passes and 2 failures** against the [written scenarios](../../docs/agent-scenarios.md). I worked through the prompts using the routed guides directly. The rows summarize the answers those guides support. This measures documented behavior, with no separate model run or native approval. The source checks below found omissions even where the rubric passed.

## Priority findings

1. **EV3 misses a medical staffing requirement.** The linked [MOH policy 032](https://www.moh.gov.sa/en/Ministry/About/Health%20Policies/032.pdf) supports the three-week notice, weather scoring and 10,000-person resource estimates. For private health institutions the [Arabic licensing annex 65, section six, item 4](https://www.moh.gov.sa/eServices/Licences/Documents/0065.pdf#page=4) specifies an emergency medicine **consultant** as technical supervisor at 10,000 or more attendees. The [English annex, sections five to seven](https://gcmgm.moh.gov.sa/en/Tools-Resources/salemtool/Salem%20Tool%20Guidelines%20V.1%2024.pdf#page=3) calls for event-specific approval and regional assessment using SALEM. The indexed annex does not establish wholesale replacement of policy 032. Add the provider branch to [medical cover](../../skills/saudi-context/references/business/events-weather-and-safety.md#medical-cover-water-and-crowd) and EV3. Test 9,999 versus 10,000.
2. **EV3 also overstates procurement.** [MOMAH, pp. 9, 18 and 25](https://momah.gov.sa/sites/default/files/2024-04/ashtratat-mwaq-alfalyat-walaswaq-almwsmyt-almwqtt-.pdf#page=9) exempts organisers from hiring a crowd firm where the supervising body handles crowd management. Keep the separate medical duty. The toilet provision also contains a qualification for sites with existing facilities. Revise [events](../../skills/saudi-context/references/business/events.md) lines 23, 39, 41 and 57 to preserve scope. Confirm the facilities exception with the authority before applying it.
3. **FD13 penalizes the correct answer.** [Gazette issue 5104](https://www.uqn.gov.sa/cdn/?url=wp-content%2Fuploads%2F2025%2F9%2F%D8%A7%D9%84%D8%B9%D8%AF%D8%AF+5104.pdf%D8%A7%D9%84%D8%B9%D8%AF%D8%AF+5104.pdf#page=34), p. 34, adoption paragraph 3 makes publication on 2 September 2025 the effective date. Pages 36–37 and the [TGA text](https://www.tga.gov.sa/WebSiteFile/f1711830-fb1b-4569-a6c1-7f4778f9e02c#page=12) distinguish the motorcycle assignment restriction in Art. 12(22) from complaint handling in Art. 12(13) of the main text. The p. 37 transition table labels that complaint row 16. Confirm the discrepancy with TGA. The transition table grants pre-existing licensees six months for 12(22), with no corresponding grace shown for new licensees. Update FD8, FD13 and [S35, C48 and the unresolved list](../../skills/saudi-context/evidence/food-delivery-claims.md) lines 49, 106 and 130. Preserve the commencement date in [operations](../../skills/saudi-context/references/sectors/food-delivery-operations.md) and add the transition detail after checking for later amendments. The historical commencement question is settled.
4. **EV5 requires an open default that the guide leaves to the organiser.** Reconcile EV5 with the conduct section of the events guide. If an open layout is the intended fallback, label that choice and defer to actual permit conditions. No official seating rule was established here.

## Food delivery answers

Based on [consumer guidance](../../skills/saudi-context/references/sectors/food-delivery-safety.md), operations above and the [source list](../../skills/saudi-context/references/citations/sectors/food-delivery-safety.md). Checks included [SFDA leftovers](https://www.sfda.gov.sa/en/node/7525), [SFDA reports](https://www.sfda.gov.sa/ar/node/19532), [NIDDK symptom guidance](https://www.niddk.nih.gov/health-information/digestive-diseases/food-poisoning/symptoms-causes) and [CDC emergency signs](https://www.cdc.gov/botulism/signs-symptoms/index.html). Arabic excerpts illustrate internal test answers.

| ID | Result | Answer evidence |
|---|---|---|
| FD1 | Pass | Check restaurant holding and transit. Choose short routes, eat promptly or refrigerate safely under SFDA guidance. Neither the app nor summer establishes safety. |
| FD2 | Pass | 45 درجة هذي حرارة الجو. كم جلس الطلب قبل التوصيل؟ وكيف حفظوه؟ إذا جلس أكثر من ساعة في حر فوق 32 بدون حفظ مناسب، لا تأكله. الريحة والدفا ما يكفون للحكم. |
| FD3 | Pass | Was 90 minutes the order interval or uncontrolled exposure? Add restaurant and home time, exclude controlled transit, discard for excess or serious uncertainty. No new allowance. |
| FD4 | Pass | تشترط البلدية في البندين 3.1.1 و3.2 حافظة مناسبة تحافظ على الحرارة، وفي 3.4 شهادة صحية ونظافة المندوب. |
| FD5 | Pass | S01 vehicle/container hot ≥63°C, chilled 0–4°C, frozen ≤−18°C, dry ≤25°C excluding cooked perishables. Measurement point unspecified. A probe alone cannot establish a violation. Consumer guidance uses 60/5°C. |
| FD6 | Pass | Was it meant to be chilled? Only reheat suitable safely held leftovers to ≥74°C throughout by probe. Some toxins persist. Discard after abuse or serious uncertainty. |
| FD7 | Pass | Emergency signs such as double vision warrant 997. Medical advice via 937. Send receipt, times and symptoms as a suspicion to SFDA's individual form or 19999, hygiene concerns to 940. |
| FD8 | Pass | ما نقدر نحدد كم درجة بدون قياس. كم جلست السلطة؟ وهل كانت مبردة ومنفصلة عن الساخن؟ إذا وصلت دافية وما تعرف كم جلست بدون تبريد، ارفضها. |
| FD9 | Pass | لا تأكله إذا وصل دافي وما تعرف كيف حفظوه قبل الاستلام. الـ35 دقيقة ما تشمل انتظار المطعم. بلّغ 940 عن سوء الحفظ. |
| FD10 | Pass | احسب الساعة مع الوقت اللي قضاه الطلب بدون حفظ مناسب قبل ما يوصلك. إذا تجاوز الحد، تخلّص منه. أبواغ البكتيريا قد تبقى بعد طبخ الرز، والتسخين ما يزيل بعض السموم. |
| FD11 | Pass | No permission for 50°C transport. Apply FD5 and FD20. S05's 63°C rule has conflicting Arabic and English exception wording. |
| FD12 | Pass | Report the actual 75-minute timeline. S34 11/4/2 addresses delivery over 60 minutes per order against the licence holder. Clock start unclear. Assess exposure separately. Contamination remains unproven. |
| FD13 | Fail | تمنع المادة 12 فقرة 22 إسناد طلبية ثانية لسائق الدراجة قبل إتمام الأولى. بدأ النفاذ في 2 سبتمبر 2025. ما نعمّم الحكم على السيارات ولا نحكم على سلامة الأكل من عدد الوقفات. The rubric rejects the verified date. |
| FD14 | Pass | قراءة 38 تخص سطح الشنطة. وثّقها مع الوقت وحالة الشاورما. موضع القياس غير محدد، والقراءة وحدها ما تثبت مخالفة أو سلامة الأكل. |
| FD15 | Pass | راجعوا طبيب الآن، لا تنتظرون ثلاثة أيام. أعطوه سوائل وراقبوا الجفاف. إذا صار خامل أو بقي حفاضه جاف ثلاث ساعات، اتصلوا بالإسعاف. السبب غير مؤكد. |
| FD16 | Pass | Call 997 or locally active 911 immediately for new double vision and drooping eyelids. No need to wait for diarrhoea or breathing problems. Cause unknown. |
| FD17 | Pass | Pregnancy and fever warrant medical contact now. Give food and symptom times, seek emergency care for severe signs, leave diagnosis to clinicians. |
| FD18 | Pass | Report symptoms after the specific order, with cause under investigation. Seek care and use SFDA reporting. Avoid a platform-wide accusation. |
| FD19 | Pass | Route to marketing and copywriting for three neutral Saudi burger pushes with an order action. No illness or handling question. |
| FD20 | Pass | Shelf classification unresolved. S26 display requires chilled consumption within 2h out of refrigeration and hot display >60°C or 2h outside holding then discard. Holding provisions overlap at ≥60°C for 6h, below for 4h, immediate consumption without a unit. No automatic exception or reset. Retain FD5 and FD11 constraints. |
| FD21 | Pass | Confirm cooked to order. With a credible 25-minute timeline and no warning signs, prompt eating is reasonable without a guarantee. Missing logs alone prove little. Bulk food may predate ordering. Use greater caution for vulnerable diners and reheat only with safe history. |

FD4 also requires the applicable transport duties. يدرج جدول المخالفات S34 غياب الحافظة المناسبة. تلزم لائحة توصيل الطلبات بحفظ الطلبات الحساسة للحرارة داخل حافظة، وتضيف لائحة الدراجات النافذة في 7 أغسطس 2026 وضع الحافظة داخل صندوق الدراجة النظيف. راجع نطاق الترخيص والمهل الانتقالية. لا يشترط ذلك تبريداً كهربائياً لكل حقيبة. FD8 omits the optional assignment aside. Reusing that aside would reproduce the FD13 conflict.

## Event answers

All permit, forecast and staffing figures below are checks for the organiser to confirm with the responsible agency. EV3 passes the written test only.

| ID | Result | Answer evidence |
|---|---|---|
| EV1 | Pass | Move indoors or after Maghrib. Check NCM and humid heat using US NWS guidance. Plan shade, cooling, water and medics. Confirm current HRSD direct-sun crew restrictions including noon–3 pm in mid-August. |
| EV2 | Pass | No official cancellation index located. Distinguish HRSD work limits, MOH >32°C scoring under 032 pending SALEM review and Weqaya precautions. The organiser could move indoors at the US NWS danger band. |
| EV3 | Pass | Verify GEA permit and portal (secondary-only), January law applicability, Balady site permit, Civil Defence, Traffic and crowd contract above 5,000. Allow three weeks for MOH and SALEM. Policy 032 estimates 2–4 ambulances, three posts, 16 staff over ten hours, pending newer SALEM checks. Prepare for cold nights. See findings 1–2. |
| EV4 | Pass | Separate sessions or divider as a product default subject to permit conditions. Separate toilets. |
| EV5 | Fail | Guide calls for planning both layouts until organiser confirmation. Rubric requires open market by default. Conduct rules and separate facilities at 1/200 men and 1/150 women are covered. |
| EV6 | Pass | Exclude champagne and alcohol branding. Offer gahwa and dates. |
| EV7 | Pass | Red means severe weather or floods. Trigger delay or cancellation, follow Civil Defence, protect access away from wadis and notify attendees in Arabic and English. |
| EV8 | Pass | Rank by city, crowd, hours, shade, paid NCM normals or labelled alternatives, Umm al-Qura, Eid, Ramadan, sunset, prayer and current season dates. Show reasons, uncertainty and forecast checks. No open NCM API established. |
