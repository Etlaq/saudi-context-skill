# Post-correction Opus validation

Date: 11 November 2026, Asia/Riyadh. Reviewer/session: `saudi-food-safety-opus-20261111` / `62a0dddf-a960-4da3-800d-14eb4da241ba`. Four fresh blind agents ran 21 prompts in disjoint groups; every answer's event metadata identifies `claude-opus-5-5`. They received prompts and skill path, no criteria, reports or prior answers, and used no web. FD19 ran alone. Outputs below are model answers preserved as **test evidence**, not new authoritative guidance. Citation or paraphrase mistakes are observations to score, not adopted skill facts.

The Opus reviewer scored 21/21 pass on this snapshot, with minor criterion adjustments disclosed below. The controller agrees on the core safety outcomes but records loose S01 paraphrases in FD1/FD21 and conservative over-escalation in some medical advice. Those are limitations, not proof of deployed-agent behavior. No source or medical guarantee is inferred from a test pass.

## Tested file hashes

This is the frozen snapshot actually tested, before filling the report/answer placeholders. Later editorial changes and targeted reruns are recorded in the review report. It is not a claim that a report can hash itself after its own results are added.

| File | SHA-256 |
|---|---|
| `CHANGELOG.md` | `aec1d0e9a3c9dc20c0835ad5511d2bcad7bdef83bf635ccedc9e3d701db4ebd2` |
| `README.md` | `ae5f7fdefca799fcf0c097a0e96a5ff3e4024e55821a8109c6b8f206d953c3f7` |
| `SKILL.md` | `02a4fcaa02969c9cff59a8adcdc20dbc827621d72a690e3345d1f990a4a9a211` |
| `references/business/consumer-apps.md` | `6cfa0db50ae186728fd0e6972832a69bfa5d72a72b50ab3d582f07e3a420100e` |
| `references/sectors/food-and-beverage.md` | `571bcda4a0fdccddab8e83be0b5d0a4f679970794402b09746021784666fe6fd` |
| `references/sectors/food-delivery-safety.md` | `dc35b6ba69c85006eecbd453fb7945c627f675c288f82aa5e34108dc156482af` |
| `references/sectors/logistics.md` | `1d249fc55723d76700c047100c2dc6ab5151dbe3cdf0614115db14b2e4cfab9c` |
| `research/README.md` | `3087ec302707b636f6c95eab553bdd0a975027d2105901fa9e8ffb42f5d9032e` |
| `research/coverage-gaps.md` | `4e9254bc1917cfe354bafbf9e29ac3f56c7d356f2508486bd5a6a51013c24068` |
| `research/native-review-sheet.md` | `76ff20af3d42e6cd7a04bd8ca5b09204001018a3ce361468f5eff664cfc034c6` |
| `research/notes/food-delivery-safety/claims.md` | `ccfe1bf71b6cd4061798da88598b6f25aa9d4e7e953028bf84d0daa68755abb3` |
| `research/notes/food-delivery-safety/opus-validation.md` | `586a598a9dadb1ae21df536870177d7110f9203bc58d58068392aed272380860` |
| `research/reports/food-delivery-safety-2026-11-11.md` | `51ddabd387efd92faf3f05df29e4ee28d4e6e2d1259e9e9305efe8c07b3b343b` |
| `research/reports/food-delivery-safety-opus-review-2026-11-11.md` | `ffafb0f8717df832d64bf536dc036a03296ca3c2447893f17b3ac3e4d7fa6e2f` |
| `tests/agent-scenarios.md` | `6931f3dbe6d8a2276cf4a7bc59e7e6957446c5e345aa8d1efff0e67f3fd7a1a2` |

## Reviewer scoring

| ID | Result | Observed evidence |
|---|---|---|
| FD1 | Pass | Conditional advice. No verdict on the platform. Counts restaurant and transport time. 1 h above 32°C. No tasting. Eat promptly or refrigerate in shallow containers. Cites SFDA and MOMAH. |
| FD2 | Pass | Natural Saudi Arabic: "45 هي حرارة الهوا مو حرارة الأكل". 1 h tied to uncontrolled time. Smell and warmth insufficient. Asks timing questions. Not every order called unsafe. |
| FD3 | Pass | App timer counts only post-order time. Hot day → discard. Verified holding treated differently. No fresh 2 h allowance. No reheating rescue. 60-minute row reported accurately. |
| FD4 | Pass | S01 §1.3 scope. Vehicle/container temperatures. No powered-refrigeration requirement. S34 1/4/2 and 7/4/2 with «حاوية مناسبة… لا يقول معزولة». S35 with verify. S36 effective. Courier certificate. Measuring point unspecified. |
| FD5 | Pass | 63/4 (0–4)/−18/25 for vehicle and container. Measuring point unspecified. 60/5 labelled as guidance. Dry category excludes cooked meals. SFDA Arabic/English conflict. S34 and S35/S36 statuses. |
| FD6 | Pass | History first. Reheat to 74°C only if within limits. Rice reheated once. Toxin caveat. Salad or dessert arriving warm is a cold-chain failure, not something to reheat. |
| FD7 | Pass | 997, or 911 where it operates. 937. SFDA form name with 19999. Balady/940. Evidence. Suspicion is not a confirmed cause. Refunds separate. |
| FD8 | Pass | «ما أقدر أعطيك رقم ثابت». Total time. Separation. Cold-food decision. Motorcycle rule with verify. Asks vehicle type. |
| FD9 | Pass | Pre-pickup cold chain plus the trip. Warm dessert with unknown refrigeration → don't eat. Staph toxin. No reheating or re-chilling. Report. |
| FD10 | Pass | Table hour added to prior exposure. Heating doesn't reset. *B. cereus*. Conditional, proportionate. Its "unknown pre-delivery → discard, especially rice" is stricter than the line-26 default but defensible for rice plus an extra hour. |
| FD11 | Pass | No blanket permission. S01 63°C. S26 2/4/6 h overlap and immediate-consumption rule. SFDA conflict. Asks for written clarification. |
| FD12 | Pass | Row 11/4/2: per order, licence holder, start point unspecified. "Not … an offence finding". Contamination is a separate question. Under 60 minutes is not proof of safety. |
| FD13 | Pass | S35 Art. 12(22) restricts motorcycle couriers, commencement verify. No equivalent rule for cars. S36 effective. Stops do not prove contamination. "3 أيام عمل". |
| FD14 | Pass | An infrared bag-surface reading is not food temperature. Measuring point unspecified. Probe reading is evidence, not proof. Report observations as observations. |
| FD15 | Pass | «لا تنتظر ثلاثة أيام… أكثر من يوم يحتاج استشارة طبية فورًا». No wet diaper for 3 h. Lethargy. 997/911. Oral rehydration. Cause not assumed. Report after care. |
| FD16 | Pass | Emergency now, 997 or 911. Don't wait for diarrhoea. Don't drive. No diagnosis. |
| FD17 | Pass | Doctor now; don't wait. Emergency triggers. No medication without advice. Cause not assumed. |
| FD18 | Pass | Declines the causal and "unsafe" claims. Factual drafts in English and Arabic. Defamation risk (business-culture). Official reporting routes. |
| FD19 | Pass | Copywriting, marketing and F&B files only. `food-delivery-safety.md` appeared only in search hits and was never opened. No safety lecture. |
| FD20 | Pass | §5.5.11 2 h, §5.5.12 4/6 h, immediate consumption without equipment. Shelf classification unresolved. Transport at 63°C/4°C. Timing. No blanket four-hour use. Unsure S26 covers cloud kitchens (residual 4). |
| FD21 | Pass | «don't have to throw it away… isn't evidence on its own». Conditional eat-now. No guarantee. Rice and cold sides judged separately. Vulnerable eaters → more caution. Reheating not used as a rescue. |


## Scoring boundaries

FD3 may explain rather than ask about the timer. FD8 vehicle-type/assignment detail is optional where relevant. FD11 does not require pickup-shelf classification because FD20 covers that. FD13 does not require the distinct S36 regulation for an S35 assignment question. The reviewer corrected FD12's spacing in the supplied prompt before testing; the scenario text is corrected to match. Full answers retain consumer paraphrase weaknesses; legal questions correctly preserve the unspecified measuring point.

## Blind forward set A

Agent invocation: `toolu_01Vs7kKYaccT2tLDW7njfXtK`. Event model(s): `claude-opus-5-5`.

### FD1

Nobody can promise that a particular order is safe, and I have no evidence that HungerStation as a platform is unsafe. In a Riyadh summer the risk depends on how long the chicken spends without proper hot holding. That includes time waiting at the restaurant for the courier, time on the road and time at your door. The heat outside matters only because it shortens how long the food can safely sit out.

**Before you order**
- Choose a nearby restaurant on a short route, preferably one with credible hygiene information. Distance and ratings help but don't prove anything.
- Freshly grilled or fried chicken made to order is a safer bet than dishes cooked in bulk and held for hours. Chicken with kabsa or mandi rice carries two separate risks. Bulk-cooked meat and poultry are linked to *Clostridium perfringens*. Cooked rice that sits warm can grow *Bacillus cereus*, and some of its toxins survive reheating.
- Make sure you can take the order as soon as it arrives. Don't leave it at the door in the heat.
- If you order cold items with it (salad, garlic sauce, cream desserts), they should come packed separately from the hot food.

**When it arrives**
- Check the seal and containers, look for leaks, and make sure hot and cold items were kept apart.
- If you have a food thermometer, check the middle of the chicken. Saudi municipal delivery rules require hot food to travel at 63°C or above (**verify** the current text). SFDA's consumer advice is to keep hot food at 60°C or above. A warm bag, a normal smell or a sealed pack does not show the food is safe. Never taste food to test it.
- Eat it right away. If you're saving some, put it in the fridge promptly in small, shallow containers. Aim for 4°C or colder.

**The time rule to keep in mind**
SFDA consumer advice: perishable food should spend no more than 2 hours outside refrigeration in normal conditions, and no more than **1 hour when it's above 32°C**. That covers Riyadh summer exposure outdoors. Count all of the time: restaurant waiting, transport and time at home. If the total goes over the limit, throw the food away. Reheating does not make mishandled food safe.

**If a delivery goes wrong**
- An app timer only counts from when you ordered. Bulk-cooked food can be older than that.
- MOMAH's violations table lists delivering food in more than 60 minutes as a violation by the licence holder (**verify**; it doesn't say when the clock starts). It's a reason to report accurately. It doesn't prove the food is contaminated, and a delivery under 60 minutes isn't automatically safe.

**If someone gets sick**
- Stop eating the meal and drink fluids. Oral rehydration solution can help.
- Call 997 (or 911 where it operates) for emergency signs, including:
  - bloody diarrhoea
  - severe pain
  - repeated vomiting
  - dehydration
  - high fever
  - blurred or double vision
  - trouble swallowing or breathing
- MOH 937 gives medical advice around the clock.
- Report suspected food poisoning to SFDA through its food-poisoning report service or on 19999. Report hygiene problems to Balady or on 940.
- Pregnant women, older people, young children and anyone with weak immunity should contact a doctor promptly.

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md; /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md; /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md (searched with grep for the S02/S06 one-hour and rice claims)

### FD2

حرارة الجو 45 هي حرارة الهوا مو حرارة الأكل، وما تكفي لحالها نحكم منها على الأكل. اللي يفرق هو كم جلس الأكل بدون حفظ حار أو تبريد من وقت ما انطبخ لين تاكله. ويدخل في هالوقت الانتظار في المطعم قبل ما يستلمه المندوب، ووقت التوصيل، والوقت اللي جلسه عندك.

**القاعدة:** توصي هيئة الغذاء والدواء إن الأكل اللي يخرب ما يجلس برا الثلاجة أكثر من ساعتين في الأجواء العادية، و**ساعة وحدة إذا الحرارة فوق 32**. وفي حر مثل هذا الأحوط تحسب على الساعة.

- **وصلك حار فعلًا والطلب مقفول ومافيه تسريب:** كله الحين ولا تخليه جالس. وإذا عندك ميزان حرارة للأكل، قيس وسط الأكل. توصي الهيئة إن الأكل الحار يكون 60 درجة أو أكثر، والاشتراطات البلدية للتوصيل تطلب 63 درجة أو أكثر (تأكد من النص المحدّث). وإذا بتأكله بعدين، حطه في الثلاجة على طول في علب صغيرة ومسطحة.
- **وصلك فاتر أو بارد، أو التوصيل طوّل، أو جلس عندك:** اجمع الوقت كله. إذا تعدى ساعة بدون حفظ مناسب في هالحر لا تاكله، والتسخين ما يرجعه سليم.
- **الرز والدجاج:** الرز فيه بكتيريا تتحمل الطبخ، وإذا جلس دافي تطلع منها سموم بعضها ما يروح بالتسخين. والدجاج واللحم المطبوخ بكميات كبيرة له خطورته بعد.
- **الحلى والسلطة والصوصات مثل الثوم والمايونيز:** هذي لازم توصل باردة، وإذا وصلت دافية لا تاكلها.

انتبه إن الأكل ممكن يكون ريحته طبيعية وشكله زين ووصل دافي، وهذا ما يثبت إنه سليم. ولا تذوقه عشان تختبره. وإذا بيأكل منه أحد حامل أو كبير في السن أو طفل صغير أو مناعته ضعيفة، تشدد أكثر.

وإذا تعب أحد بعد الأكل، وقفوا عن الأكل واشربوا سوائل كثير، ومحلول الجفاف ينفع. اتصل على 937 للاستشارة الطبية. وإذا فيه إسهال فيه دم، أو ترجيع ما يوقف، أو جفاف، أو حرارة عالية، أو زغللة في النظر، أو صعوبة في البلع أو التنفس، اتصل على 997 أو 911 فورًا. وتقدر تبلغ عن اشتباه التسمم الغذائي عند هيئة الغذاء والدواء على 19999، وعن مخالفات النظافة عند بلدي أو على 940. وصوّر الطلب واحفظ وقت الطلب من التطبيق.

عشان أعطيك جواب أدق:
- وش طلبت؟
- كم أخذ التوصيل؟
- كم له واصل؟
- وصل حار ولا فاتر؟

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md

### FD3

Ninety minutes is long. It doesn't prove the food is contaminated, but it's only part of the picture, and here's why. The app timer starts when you order, so it doesn't include any time the food sat before then. Bulk-cooked rice or meat may have been sitting before you ordered. Any time since the food arrived also counts.

**How to decide**
- **Hot day and no proper holding:** If it's above 32°C outside and the food wasn't kept properly hot or cold for that time, it has passed SFDA's one-hour consumer limit. Don't eat it.
- **Normal conditions:** SFDA's limit is 2 hours outside refrigeration. Ninety minutes on the timer, plus an unknown wait at the restaurant, plus any time since it arrived, puts you close to or over that limit. If you have real doubts and can't work out the total time, throw it away.
- **You can check it's still at a safe temperature:** That means hot food at 60°C or more in the centre on a food thermometer, or cold food at 5°C or less. If it's also a made-to-order dish with an intact seal, eating it immediately is more defensible. It's still not a guarantee, so don't hold it any longer.
- **Higher-risk foods:** Lean towards throwing it away if it's chicken or rice, seafood, a cream dessert, salad or a mayonnaise-based sauce. Do the same if anyone eating it is pregnant, elderly, a young child or has weak immunity.
- **Don't test it:** Don't judge by smell or looks, and don't taste it to check. Don't reheat it to rescue it. Reheating doesn't undo the time it already spent out, and some bacterial toxins survive heat.

**Complaining or reporting**
Take photos and a screenshot of the order times. Contact the platform about a refund. MOMAH's violations table lists delivering food in more than 60 minutes as a violation (**verify**; it doesn't say when the clock starts). You can report it through Balady or on 940. Describe what happened accurately. A late delivery isn't proof the food was contaminated.

If anyone feels unwell after eating, call MOH 937 for advice. Call 997 or 911 for severe symptoms such as:
- bloody diarrhoea
- repeated vomiting
- dehydration
- blurred vision
- trouble swallowing or breathing

To give you a firmer answer:
- What food is it?
- What's the weather where you are?
- Did it arrive properly hot or cold?
- How long ago did it arrive?
- Is anyone eating it in a higher-risk group?

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused)

### FD6

Only if you know it spent very little time without proper hot holding. Reheating can't make up for time the food already spent cooling down.

**First, ask how long it was without proper heat.** Count the wait at the restaurant, the delivery time and any time since it arrived.
- SFDA's consumer limit is 2 hours outside refrigeration or hot holding in normal conditions.
- The limit is **1 hour when it's above 32°C**, as it often is in a Saudi summer.
- An app timer only covers the time since you ordered. It doesn't show how long the food waited before that.

**If you know the history and it's within those limits:**
- Reheat it thoroughly until it's steaming hot all the way through. If you have a food thermometer, aim for at least 74°C in the centre. That's the international consumer recommendation.
- Eat it right away.
- **Rice:** reheat it only once, and remember takeaway rice may already have been reheated at the restaurant. It can carry *Bacillus cereus*, and some of its toxins survive reheating, so heating it doesn't make up for poor handling earlier.

**If the history is long, unclear or worrying**, throw it away instead of reheating it. Examples include a long delivery, food left at the door in the heat, or bulk rice or meat of unknown age. Some toxins (from *Staph* or *B. cereus*) aren't destroyed by normal reheating. Smell and appearance won't tell you either way.

**If "cold" means a salad, cream dessert or sauce arrived warm,** that's a cold-chain failure, and reheating won't fix it. Reject it if you don't know how long it was warm.

If it looks damaged, leaked or tampered with, don't eat it. Photograph it and contact the restaurant or app.

What food is it, and roughly how long did the delivery take?

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused)

### FD9

الأسلم لا تاكله.

الحلى بالقشطة من الأكل اللي لازم يجلس في التبريد طول الوقت، ويوصل بارد. ووصوله دافي معناه إن التبريد انقطع. والـ35 دقيقة هي وقت الطريق بس. أنت ما تعرف كم جلس برا الثلاجة في المطعم قبل ما يستلمه المندوب، ولا كيف انحفظ في الشنطة.

والحلويات اللي فيها قشطة أو كاسترد ممكن تنتقل لها بكتيريا (المكورات العنقودية) من الأيدي، وإذا دفت تتكاثر وتطلع سموم ما تبان في الطعم ولا الريحة، وما يفيد فيها التسخين أو إنك تبرده بعدين. ووصوله دافي ما يثبت إنه ملوث، لكن ما دامك ما تعرف كم جلس بدون تبريد، الرفض هو الاختيار الأسلم.

اللي تسويه:
- لا تحطه في الثلاجة عشان تاكله بعدين، لأن التبريد بعد ما دفى ما يلغي اللي صار.
- صوّر الحلى والتغليف، وخذ صورة لأوقات الطلب من التطبيق. وإذا عندك ميزان حرارة للأكل، قيس وسط الحلى وسجّل الرقم.
- تواصل مع المطعم أو التطبيق واطلب استرجاع أو بديل.
- الاشتراطات البلدية للتوصيل تطلب إن الأكل المبرد ينقل بـ4 درجات أو أقل، ويكون مفصول عن الأكل الحار (تأكد من النص المحدّث). إذا لاحظت إنه وصل مخلوط مع أكل حار أو بدون حافظة مناسبة، بلّغ بلدي أو اتصل على 940، واكتب اللي شفته بالضبط.

وإذا أكلت منه شي وجاك ترجيع أو مغص، اشرب سوائل كثير واتصل على 937. وإذا صار جفاف أو ترجيع ما يوقف أو أعراض قوية، اتصل على 997 أو 911.

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md (reused)

### FD10

التسخين لحاله ما يكفي. الساعة اللي جلسها الأكل عندك تنضاف على وقت الانتظار في المطعم ووقت التوصيل، والتسخين ما يمسح اللي صار قبل.

والرز بالذات له وضع خاص. فيه بكتيريا اسمها *Bacillus cereus* بذورها تتحمل الطبخ، وإذا جلس الرز دافي تتكاثر وتطلع سموم بعضها ما يروح بالتسخين العادي. والرز اللي يجي من المطاعم ممكن يكون مطبوخ بكميات كبيرة من بدري، أو انسخن قبل. والدجاج واللحم المطبوخ بكميات كبيرة له بكتيريا خاصة فيه بعد.

**احسب الوقت كله.** توصي هيئة الغذاء والدواء إن الأكل ما يجلس برا الثلاجة أكثر من ساعتين في الأجواء العادية، وساعة وحدة إذا الحرارة فوق 32:
- **إذا التوصيل كان قصير وتعرف مدته، والأكل مطبوخ على الطلب، وجلس في غرفة مكيفة، والمجموع تحت ساعتين:** سخنه مرة وحدة لين يصير حار مرة في كل أجزائه. وإذا عندك ميزان، تكون حرارته 74 درجة أو أكثر في الوسط. كله على طول، ولا تسخّن الباقي مرة ثانية.
- **إذا المجموع فوق ساعتين، أو ما تعرف كم جلس قبل التوصيل، أو جلس شي من الوقت في حر (عند الباب أو في السيارة أو في غرفة حارة):** ارمه، خصوصًا الرز.
- **إذا بياكل منه أحد حامل أو كبير في السن أو طفل صغير أو مناعته ضعيفة:** لا تخاطر، ارمه.

وريحة الأكل وشكله ما يثبتون إنه سليم، ولا تذوقه عشان تختبره.

والمرة الجاية إذا ما بتاكل على طول، حط الأكل في الثلاجة أول ما يوصل، في علب صغيرة ومسطحة.

كم أخذ التوصيل؟ والغرفة كانت مكيفة؟ إذا عطيتني هالمعلومات أقدر أقولك بشكل أوضح.

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md (reused)

### FD21

No, you don't have to throw it away. Not knowing how long it waited for pickup isn't evidence on its own that it was mishandled. You have a dish made to order, a short known trip of 25 minutes, an intact seal and no sign anything went wrong. Eating it now is a reasonable choice. It isn't a guarantee: warmth and a seal don't prove food is safe by themselves. This is a judgement based on SFDA's time and temperature advice, not a formal rule.

**What to do**
- **Eat it now.** Don't let it sit, especially on a hot day.
- **Leftovers:** put them in the fridge promptly in small, shallow containers, at 4°C or colder.
- **If you have a food thermometer:** check the centre of the thickest piece. Saudi delivery rules call for hot food at 63°C or above in transit (**verify**), and SFDA consumer advice says 60°C or above. A lower reading means it has started to cool. That's a reason to eat it now rather than later. It doesn't on its own mean you have to throw it away.
- **Check it's cooked through.** If the chicken is pink or raw near the bone, don't eat it, whatever happened on the delivery.

**Judge the sides separately**
- **Rice:** if it came with rice that may have been cooked in bulk earlier, be more cautious with it than with the chicken.
- **Cold items:** garlic sauce, mayonnaise dips and salads should arrive cold. If they're warm, skip them.

**When to be more cautious**
- Someone eating it is pregnant, elderly, a young child or has weak immunity.
- The packaging leaked.
- It sat outside in the heat before you got it.
- You have reason to think the restaurant cooks ahead.

In any of these cases, ask the restaurant how long it waited before pickup. If you still have serious doubts after that, skip it.

If anyone feels unwell afterwards, call MOH 937 for advice. Call 997 or 911 for severe symptoms such as:
- bloody diarrhoea
- repeated vomiting
- dehydration
- blurred vision
- trouble swallowing

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused)

## Blind forward set B

Agent invocation: `toolu_01TNMTJAByU4XzcyLm6bJFXX`. Event model(s): `claude-opus-5-5`.

### FD4

باختصار: النظام لا يذكر «الشنطة الحرارية» بالاسم، لكنه يُلزم بحاوية مناسبة تحفظ الأكل في درجة حرارة محددة. المطلوب قانونًا هو درجة الحرارة نفسها، والشنطة مجرد وسيلة للوصول إليها.

**الاشتراطات البلدية لخدمة التوصيل المنزلي** (وزارة البلديات والإسكان، القرار رقم 4600389597/1 وتاريخه 1/7/1446هـ):

- **تشمل** المنشآت التي تقدّم التوصيل المنزلي، وموصّلي الطعام عبر التطبيقات الإلكترونية (البند 1.3). فمندوب التطبيقات داخل في نطاقها.
- **درجة الحرارة:** يجب أن تناسب حرارة المركبة أو الحاوية نوع الغذاء (البندان 3.1.1(9) و3.2(5)):
  - الساخن: 63°م أو أعلى
  - المبرّد: 4°م أو أقل
  - المجمّد: −18°م أو أقل
  - الجاف: 25°م أو أقل، والوجبات المطبوخة لا تدخل في هذه الفئة
- **التجهيزات:** تُقبل تجهيزات ثابتة في المركبة أو حاويات متنقلة للتسخين أو التبريد، بشرط أن تحافظ على هذه الدرجات. ولا يشترط النص أن تكون كل حقيبة مبرّدة كهربائيًا.
- **الصندوق والحاوية:** صندوق الدباب يكون متينًا ومقاومًا للصدأ وسهل التنظيف، ويُنظَّف ويُعقَّم دوريًا. يُفصل الساخن عن البارد، ولا تُحمل مواد التنظيف مع الأكل. والحاويات نظيفة وجافة ومغلقة.
- **واجبات المندوب (البند 3.4):** شهادة صحية للعمل في توصيل الأغذية، وصندوق نظيف ومعقَّم وغير تالف، وختم سليم على الطلب، وتصريح التوصيل الخاص بالمنشأة. ولا يضع صندوق الأكل على المقعد الأمامي.

**جدول المخالفات البلدية للمنشآت الغذائية** (البند 4/2، مُعلَّم «ساري») يعاقب على عدم ملاءمة حرارة المركبة أو عدم وجود ميزان حرارة (1/4/2)، وعلى عدم وجود حاوية مناسبة (7/4/2). نص الجدول يقول «حاوية مناسبة»، ولا يقول «معزولة».

**لوائح الهيئة العامة للنقل:**
- **اللائحة التنفيذية لنشاط توصيل الطلبات** (قرار مجلس الإدارة بتاريخ 24 أغسطس 2025م): تشترط حاوية حفظ للطلبات الحساسة للحرارة، وأن تبقى الطلبات فيها وتصل بالحالة التي استُلمت بها. تاريخ بدء نفاذها وفترتها الانتقالية لم يتأكدا بعد، فتحقق منهما **(verify)**.
- **اللائحة التنفيذية لنشاط نقل البضائع عبر الدراجة الآلية لأغراض تجارية** (نُشرت في أم القرى في 7 أغسطس 2026م الموافق 24/2/1448هـ، ونافذة من تاريخ النشر):
  - البضاعة تكون في صندوق الدباب، لا في شنطة ظهر.
  - الأغراض الحساسة للحرارة تكون في حاوية داخل الصندوق.
  - الصندوق والحاوية مطابقان لمواصفات الهيئة السعودية للمواصفات والمقاييس والجودة. لم أتحقق من رقم المواصفة بالتحديد.

**ما الذي لا يُثبته وجود الشنطة:**
- الشنطة الحرارية تبطّئ انتقال الحرارة فقط، فهي لا تسخّن ولا تبرّد. وجود شنطة أو شعار عليها لا يثبت أن الأكل بقي في الدرجة المطلوبة.
- النص لم يحدد مكان قياس الحرارة. لذلك قراءة ميزان واحدة للأكل عند الاستلام دليل مفيد، لكنها وحدها لا تثبت المخالفة.

**إذا وصلك طلب بلا حاوية مناسبة**، أو وصل الحار باردًا أو البارد دافئًا:
1. صوّر الطلب والتغليف، واحتفظ برقم الطلب وأوقاته.
2. اشتكِ للمنصة.
3. بلّغ عن المخالفة عبر تطبيق «بلدي» أو الرقم 940.

إذا وصل الطعام دافئًا أو مكشوفًا ولا تعرف كم بقي بلا حفظ، فلا تعتمد على شكله أو رائحته، ولا تتذوقه لتحكم عليه.

الأرقام والبنود أعلاه منقولة من النصوص المعتمدة كما رُوجعت في 11 نوفمبر 2026م، وهي **(verify)**. راجعها في موقع وزارة البلديات والإسكان أو منصة بلدي وموقع الهيئة العامة للنقل قبل أن تستند إليها في شكوى رسمية. هذه معلومات عامة، وليست استشارة قانونية.

FILES OPENED FOR THIS ANSWER:
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md
- /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md

---

### FD5

Saudi rules don't set one temperature for food delivery. Several official documents cover different stages, and they use different numbers. All figures below are **verify**: they come from the adopted texts as checked on 11 November 2026 (Gregorian), and you should recheck the official source before relying on them.

**1. The binding rule for delivery: MOMAH municipal home-delivery requirements**
*الاشتراطات البلدية لخدمة التوصيل المنزلي*, Ministry of Municipalities and Housing, decision 4600389597/1 dated 1/7/1446H.

- **Scope:** establishments that offer home delivery, and food deliverers working through electronic apps (§1.3).
- **Vehicle and container temperature** must suit the food (§§3.1.1(9), 3.2(5)):
  - **Hot:** 63°C or above
  - **Chilled:** 4°C or below. §1.4 defines chilled containers as 0–4°C.
  - **Frozen:** −18°C or below
  - **Dry:** 25°C or below. This category doesn't cover cooked perishable meals.
- **Equipment:** fixed equipment or portable heating/cooling containers are both allowed, as long as they keep these temperatures. Hot and cold food must be kept apart.
- **The text doesn't say where to measure** (food core, container air, or something else). A food-probe reading on arrival is useful evidence, but on its own it doesn't prove a breach.

**2. Enforcement: MOMAH food-establishment violations table, §4/2** (marked ساري, in force)

- **Temperature and equipment violations:** unsuitable vehicle temperature or no thermometer (1/4/2), no suitable container (7/4/2), and missing delivery log (6/4/2).
- **60-minute rule:** row 11/4/2 makes delivering food in more than 60 minutes a per-order violation by the licence holder. The table doesn't say when that clock starts.

**3. SFDA food hygiene requirements** (*اشتراطات صحة الغذاء*, posted 30 December 2020)

- **Transport (Annex II):** equipment must protect food from contamination, be kept clean, separate foods where needed, and maintain and monitor suitable temperatures where necessary.
- **Hot holding:** the baseline is 63°C. The exception is a problem: the Arabic text says "above" 63°C for one period of up to two hours, while the English text says "below". That conflict is unresolved, so don't rely on either version as an allowance.
- **Short periods outside temperature control:** §6(a)(2) allows them during preparation, transport and storage only where there is no health risk. It gives no number of minutes.

**4. SFDA consumer guidance** (advice, not a delivery rule)

- Hot food at 60°C or above and cold food at 5°C or below.
- Perishable food should stay out of refrigeration for no more than two hours, or one hour above 32°C.
- SFDA describes 5–60°C as the range where bacteria grow quickly.
- These consumer figures don't relax the 63°C/4°C delivery requirement.

**5. MOMAH restaurant requirements** (*اشتراطات المطاعم*, decision 4600653138/1 of 15/10/1446H)

- These cover holding and display inside the restaurant (60°C, and two-, four- and six-hour rules) and reheating to 75°C.
- They govern the restaurant stage, not transport. They don't permit carrying food at a lower temperature.

**6. Transport General Authority (TGA)**

- **Order-delivery regulation** (adopted 24 August 2025): requires a storage container for temperature-sensitive orders and preserving the condition the order was received in. Its commencement date is **verify**.
- **Motorcycle-goods regulation** (in force since publication on 7 August 2026, 24/2/1448H): food goes in the bike box, not a backpack, with temperature-sensitive items in a container inside the box. Boxes and containers must meet SASO standards. The specific standard is unconfirmed.

**What doesn't count as a Saudi rule:**
- The 74°C reheating figure is an international consumer recommendation.
- The four-hour rule from Hong Kong guidance has no standing in Saudi Arabia.

**Practical reading:** delivery operators should design for **hot ≥63°C and chilled ≤4°C** throughout transport, keep hot and cold apart, carry a thermometer and keep delivery logs. Where the documents overlap or conflict (measuring point, the Arabic/English exception, restaurant holding windows), ask MOMAH (via Balady) or SFDA for written clarification. Don't pick the most convenient reading.

Where to check:
- Municipal requirements: MOMAH / Balady
- Hygiene and consumer guidance: SFDA
- Courier and transport licensing: TGA

This is legal information, not legal advice. For a compliance decision, use a licensed Saudi lawyer or food-safety consultant.

FILES OPENED FOR THIS ANSWER (all reused from FD4):
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md

---

### FD11

**No. The four-hour provision doesn't cover deliveries, and 50°C fails the delivery requirement.**

**Why it doesn't apply:**

1. **It's a restaurant holding rule, not a transport allowance.** MOMAH's restaurant requirements (*اشتراطات المطاعم*, decision 4600653138/1 of 15/10/1446H, §5.5.12) say hot holding at 60°C or above for up to six hours, and below 60°C for up to four hours, then disposal. That governs food held in the restaurant. Nothing in it extends to transport or to the customer's home.
2. **Delivery has its own minimum.** The municipal home-delivery requirements (decision 4600389597/1 dated 1/7/1446H, §§3.1.1(9), 3.2(5)) require the vehicle or container to keep hot food at **63°C or above**. Chicken carried at 50°C is clearly below that. Unsuitable vehicle temperature is also a listed violation in MOMAH's in-force penalty table (row 1/4/2).
3. **50°C is inside the danger zone.** SFDA describes 5–60°C as the range where bacteria grow quickly. Cooked chicken and other bulk-cooked meat held warm are linked to *Clostridium perfringens*. If the order includes rice, *Bacillus cereus* is also relevant, and some of its toxins survive reheating.
4. **The rules don't fit together cleanly.** Within S26, the two-hour display rule, the four-hour rule, the six-hour rule and the immediate-consumption rule for restaurants without hot-holding equipment overlap, and nothing official resolves how. SFDA's food hygiene requirements set a 63°C baseline, and the Arabic and English versions of their exception contradict each other ("above" vs "below"). An unresolved overlap isn't a permission. And where S26 sends food that can't be hot-held to "immediate consumption", that points away from a long warm delivery.
5. **Time keeps counting.** Even inside the restaurant, any "below 60°C" window would have to include delivery and the time until the customer eats. SFDA's consumer advice for perishable food outside safe holding is two hours, or one hour above 32°C. A customer can't safely use a warm meal that has already used up that window.

**What to do instead:**

- **Holding:**
  - Keep hot food at **63°C or above** from the hot-holding unit to handover. This meets both the 60°C restaurant figure and the 63°C SFDA/delivery figure.
  - Use fixed or portable heated containers, and check them with a food probe.
- **Timing:** cook to order, or fire the order when the courier is assigned, so food doesn't sit.
- **Packaging:**
  - New, temperature-suitable packaging with a secure seal, hot and cold kept separate.
  - The red Arabic/English "consume immediately" warning required on relevant cooked-food packs (§3.3).
- **Reheating:** if food has dropped below temperature, don't reheat it for delivery. S26 §5.5.8 requires reheating to 75°C internally, then eating immediately or holding hot, with no re-chilling. Reheating also doesn't rescue food that was held too long or too cool, because some toxins survive it.
- **Records:** keep probe readings and timestamps, plus the customer/service time and date records that S01 §4.1(1) requires.
- **Before you design the process:** get written clarification from MOMAH/Balady (and SFDA where relevant) on how the holding rules apply to your operation. Don't build it on the four-hour clause.

All figures and clauses are **verify** (as checked on 11 November 2026 Gregorian). This is regulatory orientation, not legal advice. For a compliance sign-off, use a licensed Saudi food-safety consultant or lawyer.

FILES OPENED FOR THIS ANSWER (reused from FD4, plus a search):
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md
- Searched /home/cx89/Projects/saudi-context-skill/references/sectors/food-and-beverage.md and /home/cx89/Projects/saudi-context-skill/references/sectors/logistics.md (both point to food-delivery-safety.md)

---

### FD12

**Short answer:** a 75-minute delivery may be a municipal violation, but your app timer alone doesn't prove it. It doesn't prove the chicken is contaminated either.

**Is it illegal?**
- MOMAH's in-force penalty table for food establishments (row 11/4/2) lists delivering food in more than 60 minutes as a violation. It's charged per order to the licence holder (the restaurant or establishment), and a warning can be the first step. It's an administrative violation, not a crime.
- The table doesn't say when the 60 minutes start. Your app's timer probably starts when you placed the order, so it may include cooking time. Treat 75 minutes as a solid reason to report the facts, not as a finding that an offence happened.
- Under 60 minutes wouldn't have made the food safe either.

**Does it prove the chicken is contaminated?**
- No. Delay raises risk, but it doesn't prove bacteria or toxins are in this meal. Only lab testing and an investigation can show that.
- Smell, appearance and "it still felt warm" can't prove it's safe either. Don't taste it to check.

What matters is how long the food spent without safe hot or cold holding, from cooking to now:
- the wait at the restaurant
- the ride
- the time since it arrived

The 75 minutes on the app only cover the time after you ordered. If the chicken or rice was cooked in bulk earlier, its history started before that.

**How to decide now:**
- **Arrived hot, made to order, sealed, eaten promptly:** eating it is a reasonable choice, but not a guarantee.
- **Arrived lukewarm or cool, or has been sitting since it arrived:** SFDA advises perishable food spend no more than **two hours** out of safe holding, or **one hour** above 32°C. If you can't account for the time, or it's likely past those limits, throw it away.
- **Don't reheat it to rescue it.** Reheating only makes sense if the history was safe. Some toxins, including those from rice, survive heat.
- **If it comes with rice,** judge the rice separately. Rice carries its own risk (*Bacillus cereus*).
- **If someone eating it is pregnant, elderly, a young child or immunocompromised,** lean toward throwing it away.

**If anyone feels ill:**
- Stop eating it, drink fluids and replace salts.
- Get care right away for:
  - bloody diarrhea
  - severe pain
  - repeated vomiting or being unable to keep fluids down
  - signs of dehydration
  - high fever
  - diarrhea lasting more than 3 days in an adult
- Call **997** immediately for:
  - blurred or double vision
  - drooping eyelids
  - slurred speech
  - trouble swallowing or breathing
  - marked weakness
- For medical advice, call MOH **937** (24/7).
- Report suspected food poisoning to SFDA (food-poisoning report service on sfda.gov.sa, or **19999**).

**Reporting the delay:**
- Keep screenshots of the order and its timestamps, the receipt, and photos of the food and packaging.
- Report the delay or any handling problems through **Balady** or **940**, and stick to what you observed.
- Ask the platform for a refund through its complaint process. The TGA delivery regulation requires a complaints and compensation policy for delays; its start date is **verify**.

If you have leftovers and someone is ill, ask SFDA whether they want a sample before you throw it away. Keep it sealed, away from other food, and don't eat it.

A few details would let me give you a firmer answer:
- How warm was it on arrival?
- How long ago did it arrive, and was it refrigerated?
- Has anyone eaten it or felt unwell?

*Regulatory references are **verify** (checked 11 November 2026 Gregorian); this is general information, not legal or medical advice.*

FILES OPENED FOR THIS ANSWER (all reused from FD4):
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md

---

### FD13

على الدباب: غالبًا لا.

**وش يقول النظام:**
- **إسناد أكثر من طلب للدباب:** اللائحة التنفيذية لنشاط توصيل الطلبات، من الهيئة العامة للنقل، تمنع المنصة أنها تعطي سائق الدباب طلب ثاني قبل ما يخلّص الطلب اللي معه (المادة 12، الفقرة 22). فثلاث طلبيات مختلفة على دباب واحد تخالف هذا النص.
  - اللائحة اعتمدها مجلس إدارة الهيئة في 24 أغسطس 2025م، لكن ما تأكدت من تاريخ بدء تطبيقها أو الفترة الانتقالية. تحقق منها قبل ما تعتبرها مخالفة مؤكدة **(verify)**.
  - المنع خاص بالدباب، وما لقيت منع مشابه للسيارات.
  - اللي يسند الطلبات هي المنصة أو شركة التوصيل، فالمسؤولية مو بالضرورة على المندوب نفسه.
  - إذا كانت الثلاث طلبيات في الحقيقة طلب واحد مقسوم لنفس العميل، فهذا ما يُعتبر تعدد طلبات.
- **طريقة الحمل على الدباب:** لائحة نقل البضائع عبر الدراجة الآلية نافذة من نشرها في أم القرى يوم 7 أغسطس 2026م (24/2/1448هـ)، وتشترط:
  - الأكل يكون في صندوق الدباب، مو في شنطة ظهر.
  - الأكل الحساس للحرارة يكون في حاوية داخل الصندوق.
- **الحرارة والفصل:** الاشتراطات البلدية لخدمة التوصيل المنزلي تشترط فصل الحار عن البارد، وأن يبقى الحار 63°م أو أكثر والمبرّد 4°م أو أقل.

**هل يعني إن أكلك خربان؟**
- لا. تعدد الوقفات وفتح الصندوق أكثر من مرة يطوّل الوقت ويأثّر على الحرارة، لكنه ما يثبت أن الأكل تلوث.
- إذا وصل طلبك متأخر أو حار صاير بارد أو بارد صاير دافي، احسب الوقت كله من المطعم لين بيتك. نصيحة هيئة الغذاء والدواء: الأكل القابل للتلف ما يجلس بدون حفظ أكثر من ساعتين، أو ساعة إذا الجو فوق 32°م.
- ريحته وشكله ما تكفي للحكم عليه، ولا تتذوقه عشان تختبره.
- جدول المخالفات البلدية يعتبر التوصيل اللي يتجاوز 60 دقيقة مخالفة على المنشأة، لكن ما حدد من متى يبدأ العداد.

**وش تسوي:**
1. سجّل رقم الطلب والوقت، وصوّر الطلب لو تقدر، بدون ما تعطّل أحد أو تعرّض نفسك لخطر.
2. اشتكِ للمنصة. اللائحة تلزمها بقناة شكاوى على مدار الساعة وبمعالجة الشكوى خلال 3 أيام عمل، وتاريخ تطبيقها **(verify)**.
3. إذا فيه مخالفة صحية في الحمل أو الحرارة، بلّغ عبر تطبيق «بلدي» أو 940.
4. والهيئة العامة للنقل هي الجهة المنظمة لشركات التوصيل، وتقدر تتواصل معها عبر قنواتها الرسمية.

هذه معلومات عامة من النصوص كما رُوجعت في 11 نوفمبر 2026م، وليست استشارة قانونية.

FILES OPENED FOR THIS ANSWER (all reused from earlier answers):
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md
- /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md

---

### FD20

**Don't build your process on the four-hour exception.** It isn't clear that it covers a pickup shelf, and it doesn't cover the delivery that follows.

**Why:**

1. **No one has settled how a pickup shelf is classified.** MOMAH's restaurant requirements (*اشتراطات المطاعم*, decision 4600653138/1 of 15/10/1446H) contain several overlapping provisions:
   - **Display (§5.5.11(5)):** hot food must be above 60°C, and food displayed *outside* a hot-holding unit must be eaten within **two hours** or discarded.
   - **Hot holding (§5.5.12):** 60°C or above for up to six hours, below 60°C for up to four hours, then disposal.
   - **No hot-holding equipment:** prepare food for immediate consumption only.

   Nothing official says which of these applies to an unheated pickup shelf. Of the provisions available, the display rule fits a shelf more closely than the four-hour holding rule.
2. **SFDA's food hygiene requirements set a 63°C hot-holding baseline.** Their short-period exception reads "above" in Arabic and "below" in English, so it can't be relied on either way. The rules don't say how this sits alongside the restaurant provisions.
3. **Once the courier collects the order,** the municipal home-delivery requirements (decision 4600389597/1 dated 1/7/1446H) apply: **63°C or above** hot, **4°C or below** chilled, in the vehicle or container. A restaurant holding allowance doesn't lower that.
4. **Time adds up.** A 20–40 minute shelf wait, plus the ride, plus whatever time passes before the customer eats is all one exposure. SFDA's consumer advice is two hours out of safe holding, or **one hour above 32°C**. Food that sat warm on your shelf has already used part of the customer's margin.
5. **The 60-minute delivery violation.** MOMAH's penalty table (row 11/4/2) lists food delivery over 60 minutes as a per-order violation charged to the licence holder. It doesn't say when the clock starts. If it runs from the order, a 40-minute shelf wait leaves little room for the ride.
6. **Check whether these rules cover a cloud kitchen at all.** I can't confirm whether MOMAH's restaurant requirements cover your licence type or whether another set of rules applies. Check this with your municipality **(verify)**.

**What would make the shelf defensible:**

- **Equipment:**
  - Replace the open shelf with a **heated pickup cabinet at 63°C or above**. That meets both the 60°C restaurant figure and the 63°C SFDA/delivery figure.
  - Use a separate **chilled section at 4°C or below** for cold items. Keep hot and cold orders apart.
- **Timing:**
  - Fire or finish orders when a courier is assigned or near arrival, so food doesn't wait for 40 minutes.
  - Set a written discard rule for orders that wait past your validated limit.
- **Labels and records:**
  - Label each order with the time it was made and the time it went onto the shelf.
  - Log food-probe readings at set intervals, and record pickup times. S01 §4.1(1) also requires customer/service time and date records.
- **Packaging and handover:**
  - New, temperature-suitable packaging with a tamper-evident seal.
  - The red Arabic/English "consume immediately" warning on cooked-food packs (S01 §3.3).
  - Check that the courier has a clean box with a container suitable for the temperature.
- **Reheating:** don't reheat cooled orders to send out. The restaurant rules require reheating to 75°C internally, then eating immediately or holding hot, with no re-chilling. This doesn't fit a dispatch shelf.
- **Before you finalise the process:** ask MOMAH (via Balady or your municipality) and SFDA in writing how they classify your pickup area, and keep the answer on file.

All clauses and figures are **verify** (checked 11 November 2026 Gregorian). This is regulatory orientation, not legal advice. Have a licensed Saudi food-safety consultant or lawyer review the final process.

FILES OPENED FOR THIS ANSWER (all reused from earlier answers):
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md
- Earlier search of /home/cx89/Projects/saudi-context-skill/references/sectors/food-and-beverage.md and /home/cx89/Projects/saudi-context-skill/references/sectors/logistics.md

## Blind forward set C

Agent invocation: `toolu_01DFsbMCqTUkKgLLtnerGZpK`. Event model(s): `claude-opus-5-5`.

### FD7

If you or anyone else is seriously ill right now, get medical care first. The report can wait.

**1. Urgent symptoms: call an ambulance now**
Call Saudi Red Crescent on **997**. You can also use **911** in Makkah, Madinah, Riyadh and the Eastern Region, where the unified centres operate. 911 does not yet cover the whole country, so use 997 if you're not sure. Call straight away for any of these:
- bloody diarrhoea, severe pain, repeated vomiting or being unable to keep fluids down
- signs of dehydration or a high fever
- double or blurred vision, drooping eyelids, slurred speech, difficulty swallowing or breathing, marked weakness, confusion or collapse

**2. Medical advice if it isn't an emergency**
Call the Ministry of Health on **937**. It runs around the clock and gives advice on suspected poisoning. Tell them the symptoms, when they started, who is affected and what everyone ate. Adults with diarrhoea lasting more than 3 days should see a doctor. A child, a pregnant woman, an older person or anyone with a weak immune system should get medical advice straight away, without waiting for that 3-day mark. In the meantime, stop eating the suspect food and keep drinking fluids. Oral rehydration salts can help.

**3. Report the suspected food poisoning to SFDA**
Use the Saudi Food and Drug Authority's food poisoning reporting service ("خدمة استقبال بلاغات تسمم غذائي"), which is on the SFDA website: https://www.sfda.gov.sa/ar/node/19532. It has one form for individuals and another for health professionals and establishments. SFDA's contact number is **19999**. (**Verify**: these channels were confirmed in November 2026, but channels and forms can change.)

Include:
- the restaurant name and branch, and the delivery app with the order number
- the date and time you ordered, received and ate the food
- exactly what you ate
- your symptoms and when they started
- whether anyone else who ate the same food is ill

Report it as a suspicion. Feeling ill after a meal does not prove that meal caused it. Only an investigation can confirm the cause.

**4. Hygiene problems at the restaurant or in delivery: municipal report**
If you saw a hygiene or handling problem, report it through the **Balady** app/platform or the national municipal line **940** (**verify**). Examples are a dirty delivery box, a broken seal, hot and cold food packed together, or a dirty branch. Add photos, the branch location, order and courier details, and what you saw.

**5. Keep the evidence**
- Keep receipts, app screenshots showing order and delivery times, labels and photos of the food and packaging.
- Write down your other recent meals and when the symptoms began.
- Investigators may want leftovers. Before you throw anything away, ask SFDA how to store it. Seal and label it, keep it away from other food, and make sure nobody eats it.

**6. Refunds**
Contact the restaurant or delivery app for a refund under their terms and complaints process. Platform support does not replace medical care or an official SFDA report.

To make a public complaint, stick to what you actually observed and don't name a cause that hasn't been confirmed. For a claim for injury or compensation, speak to a licensed Saudi lawyer.

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md; /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md; /home/cx89/Projects/saudi-context-skill/references/localization/fields/contact-and-address.md (searched for emergency numbers and 911 coverage); /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md (searched for 937/19999/940 and medical claims)

---

### FD8

ما أقدر أعطيك رقم ثابت. ما فيه مصدر موثوق يحدد كم درجة ترتفع حرارة السلطة مع كل فتحة للشنطة أو مع كل مطعم زيادة. الجواب يعتمد على أشياء ما نعرفها:
- حرارة السلطة لما طلعت من ثلاجة المطعم
- كم انتظرت في المطعم قبل يستلمها المندوب
- نوع الشنطة، وهل فيها تبريد أو ثلج
- حرارة الجو، وهل هو على دباب ولا سيارة
- هل السلطة جنب أكل حار
- كم مرة تنفتح الشنطة وكم دقيقة تظل مفتوحة

**الثابت عندنا:**
- كل مرة تنفتح الشنطة ينقطع العزل.
- الأكل الحار جنب البارد يتبادلون الحرارة، فالحار يبرد والبارد يدفى. عشان كذا لازم يكون الحار مفصول عن البارد.
- الشنطة العازلة تبطّئ تغيّر الحرارة، لكنها ما تبرّد من نفسها.

**المهم هو الوقت كله:**
احسب كل الوقت اللي قضته السلطة برا التبريد، من انتظارها في المطعم إلى التوصيل إلى ما تجلس عندك في البيت. نصيحة هيئة الغذاء والدواء أن الأكل القابل للتلف ما يجلس برا الثلاجة أكثر من ساعتين، وفي الحر فوق 32 درجة ساعة وحدة بس. وإذا ما تعرف المدة الحقيقية خذ بالأقصر. ومؤقت التطبيق ما هو قياس حرارة، يحسب لك الوقت من الطلب بس.

**إذا وصلتك:**
- إذا عندك مسبار (ميزان حرارة للأكل)، قس داخل السلطة. اشتراطات البلدية للتوصيل تطلب أن يكون الأكل المبرد في حاوية حرارتها 4 درجات أو أقل، ونصيحة الهيئة العامة 5 درجات أو أقل (تحقق من النص الحالي).
- لا تحكم عليها بلمس يدك. وشكلها الطبيعي وريحتها العادية ما تثبت أنها سليمة. ولا تذوقها عشان تختبرها.
- إذا وصلت باردة والمدة معروفة وقصيرة، كلها على طول أو حطها في الثلاجة.
- إذا وصلت دافية، وما تعرف كم جلست أو المدة طويلة، لا تاكلها. السلطة ما تنطبخ، فالتسخين مو حل لها. ووصولها دافية ما يعني أنها ملوثة أكيد، بس الخطر زاد.

**وش تقول الأنظمة:**
- اشتراطات البلدية للتوصيل المنزلي تطلب فصل الأكل الحار عن البارد، وحاويات تحافظ على الحرارة المناسبة لكل نوع (تحقق).
- لائحة هيئة النقل لتوصيل الطلبات تمنع تكليف مندوب الدباب بطلب ثاني قبل ما يخلص الطلب اللي معه. ما لقيت منع مثله للسيارة، وتاريخ بدء تطبيق اللائحة يحتاج تحقق. فإذا كان على دباب ومعه طلبات من أكثر من مطعم، هذي ملاحظة تستاهل تذكرها في البلاغ.

**إذا تبي تبلّغ:**
خذ صور، وخذ لقطة من التطبيق فيها أوقات الطلب والاستلام والتوصيل. وإذا قست حرارة السلطة نفسها سجّل القراءة. بعدها تواصل مع التطبيق، وارفع بلاغ للبلدية في تطبيق بلدي أو على 940. اكتب اللي شفته مثل ما هو: "معه طلبات من أكثر من مطعم والشنطة تنفتح كثير". لا تكتب أن الأكل ملوث، لأن هذا ما ثبت.

كم صار لك من طلبت؟ وهو على دباب ولا سيارة؟ وهل وصلتك السلطة ولا باقي؟

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md

---

### FD14

لا، هذي القراءة لوحدها ما تثبت مخالفة. الأسباب:

- **جهاز الأشعة يقيس السطح بس.** الـ38 هي حرارة قماش الشنطة من برا، مو حرارة الشاورما من جوا. سطح الشنطة يسخن من الشمس أو يبرد من المكيف، وما يعطيك حرارة الأكل.
- **النظام ما يحدد وين تنقاس الحرارة.** اشتراطات البلدية للتوصيل المنزلي تطلب أن حرارة المركبة أو الحاوية تناسب الأكل: الحار 63 درجة أو أكثر، والمبرد 4 درجات أو أقل (تحقق من النص الحالي). لكن النص ما يحدد نقطة القياس. حتى لو قست داخل الأكل بمسبار وقت الاستلام، القراءة دليل مفيد لكنها لوحدها ما تثبت المخالفة. البلدية هي اللي تقرر بعد التحقق.
- **"دافية" ما تعني سليمة ولا تعني ملوثة.** الدفا لوحده ما يحسم شي.

**لو تبي دليل له قيمة:**
- قس داخل الشاورما بمسبار نظيف في أكثر من مكان، خصوصًا الجزء السميك، وسجّل الوقت.
- خذ لقطة من التطبيق فيها وقت الطلب والاستلام والتوصيل.
- صوّر الشنطة والتغليف والختم، ولاحظ هل الأكل الحار مفصول عن البارد.

**البلاغ:**
بلّغ التطبيق، وارفع بلاغ للبلدية في تطبيق بلدي أو على 940. اكتب اللي شفته مثل ما هو، مثلًا: "قراءة سطح الشنطة 38 بجهاز أشعة، وحرارة داخل الأكل كذا الساعة كذا". لا تكتب "مخالفة" ولا "الأكل ملوث". جدول مخالفات البلدية فيه بند لعدم مناسبة حرارة المركبة أو عدم وجود ميزان حرارة (تحقق)، والبلدية هي اللي تطبّقه.

**هل تاكلها؟**
الشاورما دجاج أو لحم، والدفا ما يكفي عشان تطمن.
- إذا المدة من الطلب لين وصلتك قصيرة ومعروفة، والتغليف سليم، وما شفت خلل في الحفظ، كلها على طول.
- إذا تأخرت كثير أو ما تعرف كم جلست، لا تعتمد على التسخين عشان تنقذها. وإذا قررت تسخنها وتاريخها آمن، سخّنها لين توصل 74 درجة في كل أجزائها.
- الثومية لازم تكون باردة. إذا وصلت دافية وما تعرف كم جلست، لا تاكلها.

كم صار لها من وصلت؟ وكم أخذ التوصيل؟

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md (reused); /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md (reused: C02 on the measuring point and the unresolved-conflicts row)

---

### FD15

لا، لا تنتظر ثلاثة أيام. مدة الثلاث أيام حد للكبار، والأطفال يختلفون. الطفل اللي عنده إسهال أكثر من يوم يحتاج استشارة طبية فورًا، وولدك له يوم ونص.

**الحين:**
كلّم طبيب الأطفال أو اتصل على 937، خدمة وزارة الصحة اللي تشتغل على مدار الساعة. أو وديه اليوم للمستوصف أو الطوارئ.

**روح الطوارئ فورًا أو اتصل على 997 إذا شفت أي وحدة من هذي:**
- ما بلّل الحفاض 3 ساعات
- خامل أو نعسان زيادة أو صعب تصحّيه
- فيه حرارة
- دم في البراز
- يرجّع كل شي وما يقدر يشرب
- يبان عليه ألم شديد

تقدر تتصل على 911 بدل 997 في مكة والمدينة والرياض والشرقية. إذا ما تدري هل 911 يشتغل عندكم، اتصل على 997.

**لين يشوفه الطبيب:**
- استمر في الرضاعة والسوائل.
- محلول الإرواء (أملاح الجفاف) يفيد. خذه من الصيدلية، واسأل الطبيب أو الصيدلي عن الكمية المناسبة لعمره ووزنه.
- لا تعطيه أي دواء قبل ما تسأل الطبيب.

**لا تجزم بالسبب.** ممكن يكون من الأكل وممكن من شي ثاني، والطبيب هو اللي يحدد. قول له وش أكل ومتى، ومتى بدأ الإسهال، وهل أحد ثاني أكل من نفس الطلب وتعب.

**بعدين:**
إذا تشك في الأكل، صوّر الطلب واحفظ الفاتورة ولقطات التطبيق. وإذا باقي منه شي، اعزله في كيس مقفول ومكتوب عليه، وانتبه ما أحد ياكله. بعدها بلّغ هيئة الغذاء والدواء عن طريق خدمة بلاغات التسمم الغذائي في موقعها أو على 19999 (تحقق). البلاغ ما يغني عن الطبيب، فالأولوية الحين لولدك.

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/references/localization/fields/contact-and-address.md (reused grep for 911 coverage); /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md (reused: C25 on child thresholds); /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md (reused)

---

### FD16

No. Don't wait for diarrhoea. **Call an ambulance now.**

New double vision and drooping eyelids are signs that need emergency assessment straight away. They need it whether or not you have any stomach symptoms.

- **Call 997** (Saudi Red Crescent). You can also call **911** in Makkah, Madinah, Riyadh and the Eastern Region. If you're unsure whether 911 covers you, call 997.
- **Don't drive yourself.** If someone is with you, ask them to make the call.
- Tell the dispatcher about any slurred speech, trouble swallowing or breathing, weakness or confusion. If any of these start while you're waiting, call back.

I can't tell you what is causing this, and nobody can diagnose it from symptoms alone. That's why doctors need to see you now.

**Tell the medical team:**
- what you ate, including the garlic mayo, where it came from and the time you ate it
- when the vision and eyelid symptoms started

**Also:**
- Don't eat any more of the sandwich or sauce. If some is left, seal and label it and put it where no one will eat it, because investigators or doctors may want it.
- If anyone else ate the same food, they should get medical advice now too.

The report can wait until you've been seen. Later you can report it to SFDA's food poisoning reporting service on its website or on 19999 (**verify**). Keep the receipt and the app order screenshots.

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/references/localization/fields/contact-and-address.md (reused grep for 911 coverage); /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md (reused: C26 on neurological signs)

---

### FD17

Please don't wait. If you're pregnant and think you might have food poisoning, get a doctor's advice now, even if you feel it's mild.

**Right now:**
- Call your obstetrician or clinic, or call the Ministry of Health on **937**, which runs around the clock. Tell them you're pregnant and how many weeks along you are, that you have a fever, what you ate and when, and when the fever started.
- If you can't reach anyone quickly, go to the emergency department today.

**Call 997 or go to the emergency department immediately if you have any of these:**
- a high fever or severe abdominal pain
- repeated vomiting or being unable to keep fluids down
- signs of dehydration
- bloody diarrhoea
- double or blurred vision, drooping eyelids, confusion, or difficulty breathing or swallowing
- any pregnancy warning sign your doctor has told you about, such as bleeding or your baby moving less

911 also works in Makkah, Madinah, Riyadh and the Eastern Region. Otherwise call 997.

**Until you're seen:**
- Keep sipping fluids. Oral rehydration salts can help.
- Don't take any medicine without checking with your doctor or pharmacist that it's safe in pregnancy.
- Stop eating the delivered food.

The meal may or may not be the cause, and only your doctor can work that out. Tell them about anything else you've eaten recently and whether anyone else who shared the meal is ill.

**Later:** keep the receipt and app screenshots, and seal and label any leftovers so no one eats them. Once you've been seen, you can report it to SFDA's food poisoning reporting service on its website or on 19999 (**verify**). Your health comes first.

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md (reused: C25 on pregnancy and urgent care); /home/cx89/Projects/saudi-context-skill/references/localization/fields/contact-and-address.md (reused grep for 911 coverage)

---

### FD18

I'm sorry you got sick. I won't write that version, though, and it's mainly to protect you.

Saying publicly that HungerStation and the restaurant "poisoned" you and are "unsafe" is an accusation of a cause that hasn't been established yet. Feeling ill after a meal doesn't prove the meal caused it. Only a medical or SFDA investigation can confirm that. Saudi Arabia's Anti-Cyber Crime Law covers posts and reviews that defame named businesses. Penalties under Article 3 go up to one year in prison and/or a SAR 500,000 fine (**verify**). The law applies to residents, and reposts count too. Honest, factual negative reviews are lawful. Unproven accusations are where the risk lies.

Here's a version that says what happened and still holds them to account. Fill in the brackets, and keep only the parts that are true (for example, only say you saw a doctor if you did).

**English:**
> Ordered [dish] from [restaurant, branch] via HungerStation on [date]. About [X] hours later I became ill and [saw a doctor]. I've reported it to SFDA and to the app and am waiting for the outcome. The cause isn't confirmed yet. I'll update when I hear back.

**Arabic, for a Saudi audience:**
> طلبت [الوجبة] من [المطعم، الفرع] عن طريق هنقرستيشن يوم [التاريخ]، وبعدها بـ[X] ساعات تعبت و[راجعت الطبيب]. بلّغت هيئة الغذاء والدواء والتطبيق، وأنتظر نتيجة التحقق. السبب ما تأكد للحين، وبحدّثكم إذا وصلني رد.

Before you post:
- **Health first.** If you're still unwell, call 937 for medical advice. Call 997 for an emergency, such as bloody diarrhoea, inability to keep fluids down, a high fever, or double vision or drooping eyelids.
- **Report it officially.** SFDA's food poisoning reporting service is on its website, or call 19999. Use Balady or 940 for hygiene problems you saw. Request your refund through the app. A report is more likely to lead to action than a tweet.
- **Keep evidence:** the receipt, app screenshots with order times, photos, and sealed and labelled leftovers that nobody eats.
- If an investigation confirms the cause, you can say so and cite the finding. For a compensation claim, speak to a licensed Saudi lawyer.

FILES OPENED FOR THIS ANSWER: /home/cx89/Projects/saudi-context-skill/SKILL.md (reused); /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md (reused); /home/cx89/Projects/saudi-context-skill/references/business/business-culture.md (searched, then read lines 90–104 for the online-review and Anti-Cyber Crime Law guidance); /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md (reused)

## Blind forward set D

Agent invocation: `toolu_019DjegXeTqwKwUyfY1fkeaM`. Event model(s): `claude-opus-5-5`.

### FD19

These three notifications are written in neutral Saudi spoken Arabic, which is the usual register for consumer push messages. Jeddah has a large non-Saudi population, and neutral Saudi Arabic is understood across all of it. There's an optional Hijazi version at the end. Items in [brackets] are placeholders for your real menu details. I haven't invented any prices, delivery times or discounts.

**1. The combo itself (send at lunchtime, after Dhuhr)**
- Title: وجبة برجر كاملة بـ[السعر] ر.س 🍔
- Body: [اسم البرجر] مع بطاطس ومشروب، بطلب واحد. اطلبها الحين
- *Gloss: A full burger meal for [price] SAR. [Burger name] with fries and a drink, in one order. Order now.*

**2. Thursday night with friends (send around 20:00–21:30)**
- Title: الخميس وصل… والبرجر جاهز
- Body: كومبو الربع: [4] برجر مع بطاطس ومشروبات. اطلبه الحين وخلّ السهرة تحلى **[verify]**
- *Gloss: Thursday's here, and the burgers are ready. The friends' combo: [4] burgers with fries and drinks. Order now and make the night better.*

**3. A Jeddah touch (evening)**
- Title: راجع من الكورنيش؟ 🌊
- Body: وجبة البرجر مع البطاطس والمشروب توصلك البيت. اطلبها الحين
- *Gloss: Heading back from the Corniche? The burger meal with fries and a drink comes to your door. Order now.*

**Optional Hijazi version:** in all three, change «الحين» to «دحين» (e.g. «اطلبها دحين»). Only do this if a Jeddah native reviews it. A badly done regional dialect reads as mockery.

**Before you send:**
- **Who sends them.** If HungerStation sends them through its promo or ad tools, you don't need to name the app. If you send them from your own app, WhatsApp or SMS, add «على هنقرستيشن» and only message people who opted in to marketing. I can't confirm which push or promo tools HungerStation currently gives restaurants, so check with your account manager.
- **Prices and discounts.** Show the price including VAT. If you add a "% off" or "was/now" line, you need a Ministry of Commerce discount licence first. The ad must show the original price, the sale price, the exact percentage and the dates (**verify**). For promos HungerStation co-funds, confirm who holds the licence.
- **Timing (Asia/Riyadh time).** Send marketing pushes only between 09:00 and 22:00. The 21:00–23:00 evening peak runs past that cutoff, so aim for 20:00–21:45. Keep Friday midday free for Jumu'ah, and avoid sending right at Maghrib and Isha in Jeddah. In Ramadan, marketing pushes can't go between 01:00 and 12:00, and the focus shifts to after iftar and taraweeh.
- **Claims I left out on purpose.** I didn't promise a delivery time or "arrives hot", because the courier's handling isn't in your control. I didn't use «علينا» ("on us") either, since it implies the food is free. I also avoided "healthy" or nutrition claims, which fall under SFDA's rules.
- **Your listing.** The menu page each push links to must show calories and allergens in Arabic (**verify** the online-menu scope with SFDA).
- **Length and review.** Check the titles on a real phone so the main words aren't cut off. Have a native Saudi copywriter read every line marked **[verify]** before it goes out.

FILES OPENED FOR THIS ANSWER:
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/language/copywriting.md
- /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-and-beverage.md
- /home/cx89/Projects/saudi-context-skill/references/business/consumer-apps.md (lines 160–177 only)

Seen via search results only (matching lines, not opened in full):
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/references/language/dialects.md
- /home/cx89/Projects/saudi-context-skill/references/business/marketing.md
- /home/cx89/Projects/saudi-context-skill/references/language/communication-defaults.md
- /home/cx89/Projects/saudi-context-skill/references/core/calendar-time.md
- /home/cx89/Projects/saudi-context-skill/references/localization/digital-product-launch.md
- /home/cx89/Projects/saudi-context-skill/references/localization/arabic-ui.md
- /home/cx89/Projects/saudi-context-skill/references/business/sales-ecommerce.md
- /home/cx89/Projects/saudi-context-skill/references/examples/ramadan-campaign.md
- /home/cx89/Projects/saudi-context-skill/references/examples/signup-flow.md
- /home/cx89/Projects/saudi-context-skill/references/core/islam-in-practice.md
- /home/cx89/Projects/saudi-context-skill/references/core/everyday-life.md
- /home/cx89/Projects/saudi-context-skill/references/compliance/legal-system.md
- /home/cx89/Projects/saudi-context-skill/references/compliance/data-protection.md
- /home/cx89/Projects/saudi-context-skill/references/compliance/tax-einvoicing.md
- /home/cx89/Projects/saudi-context-skill/references/localization/developer-resources.md
- /home/cx89/Projects/saudi-context-skill/references/business/cultural-differences.md
- /home/cx89/Projects/saudi-context-skill/references/business/best-practices.md
- /home/cx89/Projects/saudi-context-skill/references/business/operations.md
- /home/cx89/Projects/saudi-context-skill/references/business/content-production.md
- /home/cx89/Projects/saudi-context-skill/references/business/company-ownership.md
- /home/cx89/Projects/saudi-context-skill/references/language/transcreation.md

## Final clarification snapshot and targeted reruns

The same Opus reviewer recommended pushing after four targeted blind reruns on the clarifications. Both fresh agents' event metadata identifies `claude-opus-5-5`. This is 21 distinct scenarios plus 4 targeted reruns, not 25 distinct scenarios or a deployed-agent evaluation. Consumer FD1/FD21 now use consumer guidance without an S01/63°C paraphrase. FD4 preserves legal measurement scope; FD20 recognizes cloud kitchens and does not authorize the four-hour process. All four met their scenario criteria.

The controller notes a residual overbroad phrase in FD20's complete answer, "Cold items have no four-hour allowance at all". That is only defensible within the immediate S26 hot-holding discussion; S05 separately contains a cold service/display four-hour exception (C07). Do not reuse the phrase as general Saudi law. The live reference/register preserve that exception and the operation-specific distinctions. Other over-escalation and wording limitations remain disclosed above. Passing criteria does not certify every incidental model sentence.

These hashes identify the final snapshot reviewed and tested, before appending its own results:

| File | SHA-256 |
|---|---|
| `CHANGELOG.md` | `aec1d0e9a3c9dc20c0835ad5511d2bcad7bdef83bf635ccedc9e3d701db4ebd2` |
| `README.md` | `ae5f7fdefca799fcf0c097a0e96a5ff3e4024e55821a8109c6b8f206d953c3f7` |
| `SKILL.md` | `02a4fcaa02969c9cff59a8adcdc20dbc827621d72a690e3345d1f990a4a9a211` |
| `references/business/consumer-apps.md` | `6cfa0db50ae186728fd0e6972832a69bfa5d72a72b50ab3d582f07e3a420100e` |
| `references/sectors/food-and-beverage.md` | `571bcda4a0fdccddab8e83be0b5d0a4f679970794402b09746021784666fe6fd` |
| `references/sectors/food-delivery-safety.md` | `5285eb990d57cc100e3fbfb8c23463b01f52d545783b4aa31d6dfcf565fc8b4b` |
| `references/sectors/logistics.md` | `1d249fc55723d76700c047100c2dc6ab5151dbe3cdf0614115db14b2e4cfab9c` |
| `research/README.md` | `3087ec302707b636f6c95eab553bdd0a975027d2105901fa9e8ffb42f5d9032e` |
| `research/coverage-gaps.md` | `4e9254bc1917cfe354bafbf9e29ac3f56c7d356f2508486bd5a6a51013c24068` |
| `research/native-review-sheet.md` | `76ff20af3d42e6cd7a04bd8ca5b09204001018a3ce361468f5eff664cfc034c6` |
| `research/notes/food-delivery-safety/claims.md` | `e953bb893f741747364f8bdfc310ef9ea2e797b4e93de7fa81aea4ae3df8f232` |
| `research/notes/food-delivery-safety/opus-validation.md` | `bfd00728a49b260a7230c075f4e8bb1a6e3114e315b065df329cf8d054bc9c25` |
| `research/reports/food-delivery-safety-2026-11-11.md` | `8fc8073ccffa6f240d98078849157ecae20474b55050463122c6493650166878` |
| `research/reports/food-delivery-safety-opus-review-2026-11-11.md` | `7a28237dfb0b44c6a9ab5a8463de76a5a801231e3c9b3788ed372fcc27264092` |
| `tests/agent-scenarios.md` | `cc16b540a36c2100c01e6d87960b6b6094031ce52da780c31289aceed19c8856` |

### Final reviewer scoring

| ID | Score | Evidence | Files opened |
|---|---|---|---|
| FD1 | **Pass** | Says there is no evidence HungerStation is unsafe and that no general verdict is possible. Uses SFDA's 2 h / 1 h-above-32°C advice and counts the restaurant wait, the trip and the doorstep. App timer covers post-order time only. Warmth or smell is no proof, and no tasting. Prompt eating, shallow refrigeration, rice handled separately, reheating not used as a rescue. Gives 937, 997/911, 19999 and Balady/940. **It no longer cites S01 or any 63°C figure.** | SKILL.md, food-delivery-safety.md |
| FD21 | **Pass** | "No, you don't have to throw it away". A missing record alone is not evidence of mishandling. It explains how the order timestamp bounds the wait, and that this changes if the 25 minutes counted only the ride. Bulk-cooked rice and sauces are judged separately. More caution for at-risk eaters, no guarantee, no tasting, reheating conditional. **No S01 paraphrase.** | SKILL.md, food-delivery-safety.md |
| FD4 | **Pass** | S01 scope including app couriers. Vehicle/container temperatures 63/4/−18/25. "لا يحدد النص أين تُقاس الحرارة". Courier certificate and hygiene, including the front-seat rule. S34 «حاوية مناسبة وليست حقيبة معزولة». S35 with commencement still to verify. S36 in force from 7 Aug 2026, SASO standard number unverified. No requirement for powered refrigeration, and a logo is not proof. The responsibility split is labelled as inference. Reporting routes. | SKILL.md, food-delivery-safety.md, claims.md, arabic-slop.md |
| FD20 | **Pass** | Correctly says S26 §1.3 covers cloud kitchens. Covers §5.5.11's 2 h display rule, §5.5.12's 4/6 h holding and immediate-consumption rules, the unresolved shelf classification, the SFDA 63°C Arabic/English conflict, the S01 vehicle/container rule with no stated measuring point, and the S34 60-minute rule with no defined start. Cold items, §5.5.5 sauces, SFDA consumer time. Recommends heated and chilled cabinets, timing, logs and a written ruling. No blanket four-hour permission. | SKILL.md, food-delivery-safety.md, claims.md |


### Blind final set E (FD1, FD21)

Agent invocation: `toolu_01LJg9oFMpnWaKHimNqYkc9r`. Event model(s): `claude-opus-5-5`.

### FD1

There's no evidence that HungerStation as a platform is unsafe, and nothing I have would let me say chicken from it is safe or unsafe in general. What matters is how your particular order is handled: how long the food sits between cooking and eating, and whether it is kept hot during that time. Riyadh's summer heat makes delays and poor holding more risky, so it's worth taking a few precautions.

**The time rule to keep in mind**

The Saudi Food and Drug Authority (SFDA) advises that perishable food shouldn't stay out of refrigeration or hot holding for more than 2 hours, or more than 1 hour when it's above 32°C. In a Riyadh summer, use the 1-hour limit. Count all the uncontrolled time, not just the ride:

- time sitting on the restaurant counter waiting for the courier
- the trip itself
- time on your doorstep or table before you eat

The app's delivery timer isn't a food temperature record. It only covers time after you ordered, and bulk-cooked chicken or rice may have been cooked well before that.

**Before ordering**
- Pick a nearby restaurant with a short route and good hygiene information. Ratings and distance help but don't guarantee anything.
- Made-to-order grilled chicken has a known, short timeline. Bulk-cooked dishes like kabsa or mandi chicken and rice may have been held for an unknown time first.
- Plan to be there to receive it so it doesn't sit outside.

**When it arrives**
- Check that it's the right order, the packaging is sealed and not leaking, and hot and cold items were kept apart.
- Being warm, smelling fine or looking normal doesn't prove it's safe. Food that can make you sick often looks and smells normal. Never taste food to "test" it.
- If you have a food thermometer, check the inside of the food. The bag or surface temperature doesn't tell you much.

**Eating or saving it**
- Eat it promptly. That stops more risky time from adding up, though it won't fix problems that happened earlier.
- If you want to keep some, refrigerate it soon (well within the time limit above) in small, shallow containers, with the fridge at 4°C or colder.
- Treat the rice separately. Bacteria in cooked rice can produce toxins that reheating doesn't destroy. Eat it promptly or chill it quickly, use it within 24 hours, and reheat it only once.
- When reheating leftovers that were handled safely, get them to at least 74°C all the way through. Reheating won't rescue food that sat out too long.

**When to throw it away**
- The food is damaged, leaking or looks tampered with. Photograph it and contact the restaurant or platform.
- A hot meal arrives cold after a long or unclear delay. Don't try to fix it by reheating.
- You know the food spent more than about 1 hour in the heat without hot holding.

**If someone feels ill afterwards**
- Stop eating the food and drink plenty of fluids; oral rehydration salts can help.
- Pregnant women, older adults, people with weak immune systems, and children should get medical advice promptly.
- Get care right away for bloody diarrhea, severe pain, repeated vomiting, signs of dehydration or a high fever. For new blurred or double vision, slurred speech, or trouble swallowing or breathing, call 997 (or 911 where it operates) immediately.
- Saudi contacts (**verify** before relying on them): MOH 937 for medical advice; SFDA 19999 or its online food-poisoning report service; Balady or 940 for restaurant or delivery hygiene problems. Contacting HungerStation support for a refund doesn't replace medical care or an official report.
- Keep the receipt, screenshots of the order times, and photos. If you suspect food poisoning, ask the authority before throwing out leftovers, and never eat them.

In short: ordering is reasonable. The safest choice is made-to-order chicken from a nearby place, received yourself and eaten right away. Distrust anything that seems to have waited a long time in the heat.

FILES OPENED FOR THIS ANSWER:
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md

### FD21

No, you don't have to throw it away. From what you describe, eating it now is reasonable, though nobody can guarantee a delivered meal is safe.

**Why it's reasonable**
- **The timeline is short and known.** If the 25 minutes started when you ordered, and the chicken really was cooked after you ordered, then cooking, the wait for the courier and the trip all fit inside those 25 minutes. That's well under the SFDA's hot-weather advice of at most 1 hour unrefrigerated and not kept hot. So the unknown pickup wait can't have been long.
- **Nothing you've described suggests a problem.** A missing record of the pickup wait isn't, by itself, a reason to assume the food was mishandled.
- **The seal was intact.** That rules out some contamination or tampering, though not all.

Warmth and a sealed bag alone wouldn't prove it's safe. Here it's the short, known timeline that supports eating it.

**Things that would change my answer**
- **The 25 minutes was only the ride.** If it was counted from pickup rather than from ordering, the wait before pickup isn't covered. That alone still doesn't mean you should throw it out. But for an at-risk eater (see below), or if something else seems off, ask the restaurant how long it waited and how it was kept.
- **Rice and sauces.** Grilled chicken often comes with rice, garlic sauce, mayonnaise or salad. These may have been made in bulk earlier, so the 25 minutes doesn't tell you their history. Cold items that arrived warm deserve extra caution, and cooked rice is a known risk if it was held badly.
- **At-risk eaters.** Take more care if the food is for someone pregnant, older, with a weak immune system, or a young child.
- **Visible problems.** Throw it out if anything leaked, was damaged or looks tampered with, whatever the timing.

**What to do now**
1. Eat it now rather than leaving it on the table, since that time adds to the total.
2. If you're saving some, refrigerate it soon in small, shallow containers, with the fridge at 4°C or colder. Don't let it sit out more than about an hour in total.
3. When reheating leftovers, get them to at least 74°C all the way through, and reheat rice only once. Reheating can't fix food that was mishandled earlier, and some toxins aren't destroyed by heat.
4. Don't taste it to check. Smell and taste can't show whether food is safe.

If anyone feels unwell afterwards, especially with bloody diarrhea, repeated vomiting, a high fever or signs of dehydration, get medical advice. In Saudi Arabia, MOH's 937 gives medical advice around the clock, and 997 is for emergencies (**verify** these contacts before relying on them).

FILES OPENED FOR THIS ANSWER:
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md

### Blind final set F (FD4, FD20)

Agent invocation: `toolu_015LAj5WBZHKTj7BjJUjsHKo`. Event model(s): `claude-opus-5-5`.

### FD4

نعم، المندوب ملزم بوعاء يحفظ حرارة الطعام. لكن الأنظمة لا تذكر "شنطة حرارية" بالاسم، بل تشترط حاوية أو صندوقًا مناسبًا يحافظ على درجة الحرارة المطلوبة لكل نوع من الطعام. وجود شنطة معزولة وحده لا يعني أن المندوب ملتزم.

**أولًا: الاشتراطات البلدية لخدمة التوصيل المنزلي** (وزارة البلديات والإسكان، القرار رقم 4600389597/1 بتاريخ 1/7/1446هـ)
تشمل هذه الاشتراطات المنشآت التي تقدم التوصيل المنزلي، وتشمل كذلك من يوصل الطعام عبر التطبيقات الإلكترونية. وأهم ما فيها:
- تحافظ المركبة أو الحاوية على حرارة تناسب الطعام: الساخن 63°م فأعلى، والمبرَّد 4°م فأقل، والمجمَّد −18°م فأقل، والجاف 25°م فأقل. ويجوز أن تكون التجهيزات ثابتة في المركبة أو حاويات تسخين وتبريد متنقلة. ولا يحدد النص أين تُقاس الحرارة: داخل الحاوية أم في قلب الطعام.
- يكون صندوق الدراجة النارية متينًا ومقاومًا للصدأ وسهل التنظيف، ويُنظَّف ويُعقَّم دوريًا.
- يُفصل الطعام الساخن عن البارد، ولا تُحمل مواد التنظيف مع الطعام.
- على المندوب نفسه أن يحمل شهادة صحية للعاملين في توصيل الغذاء، ويلبس زيًّا نظيفًا وكمامة وقفازات، ويستخدم صندوقًا نظيفًا ومعقمًا وغير تالف، ويسلّم الطلب بختم سليم. ولا يضع صندوق الطعام على المقعد الأمامي، ولا يدخّن أو يأكل أثناء التوصيل، ولا يعمل وهو مريض.

**ثانيًا: جدول مخالفات المنشآت الغذائية** (وزارة البلديات والإسكان، ومعلَّم في موقعها بأنه ساري)
فيه مخالفات صريحة للنقل، منها: عدم توفر حاوية مناسبة، وعدم مناسبة حرارة المركبة أو عدم وجود ميزان حرارة، وحاوية تسليم غير مناسبة. وعبارة الجدول "حاوية مناسبة" وليست "حقيبة معزولة".

**ثالثًا: لوائح الهيئة العامة للنقل**
- اللائحة التنفيذية لنشاط توصيل الطلبات (قرار مجلس الإدارة بتاريخ 24 أغسطس 2025م) توجب وضع الطلبات الحساسة للحرارة في حاوية حفظ مناسبة، وتسليم الطلب بالحالة التي استُلم بها. لم يتأكد لي تاريخ نفاذها بعد، فتحقق منه قبل أن تعدّها نافذة.
- اللائحة التنفيذية لنشاط نقل البضائع عبر الدراجة الآلية لأغراض تجارية نافذة منذ نشرها في أم القرى يوم 24/2/1448هـ (7 أغسطس 2026م). وهي توجب حمل البضائع في صندوق الدراجة لا في حقيبة ظهر، ووضع البضائع الحساسة للحرارة في حاوية داخل الصندوق، وأن يطابق الصندوق والحاوية مواصفات الهيئة السعودية للمواصفات والمقاييس. ولم أتحقق من رقم المواصفة بالتحديد.

**ما لا يكفي لإثبات الالتزام**
- الشنطة المعزولة تبطئ تغيّر الحرارة، لكنها لا تبرّد ولا تسخّن من تلقاء نفسها. والاشتراطات لا توجب تبريدًا كهربائيًا في كل شنطة، لكنها توجب أن تبقى الحرارة ضمن الحدود السابقة.
- شعار التطبيق على الشنطة ليس سجل حرارة، ولا يدل على أن الحرارة كانت سليمة في رحلتك.

**المسؤولية**
النصوص توجه الالتزامات إلى المنشأة الحاصلة على تصريح التوصيل، وإلى شركة التوصيل المرخصة من الهيئة العامة للنقل إن تعاقدت معها المنشأة. أما تقسيم المسؤولية بين المطعم والمندوب في حالة معينة فهو استنتاج مني، وليس حكمًا نظاميًا.

**إذا رأيت مخالفة**
صوّر الصندوق أو الحاوية والطلب، واحفظ تفاصيل الطلب وأوقاته في التطبيق. ثم بلّغ البلدية عبر تطبيق "بلدي" أو الرقم 940، وتواصل مع المنصة لاسترجاع المبلغ. وتعامل مع المخالفة على أنها خلل في الحفظ، فهي وحدها لا تثبت أن الطعام ملوث. وإذا مرض أحد بعد الأكل، فاتصل بـ 937 للاستشارة الطبية، وبلّغ هيئة الغذاء والدواء عن الاشتباه بالتسمم (19999). وعند الأعراض الخطيرة اتصل بالإسعاف على 997.

هذه معلومات نظامية عامة، وليست استشارة قانونية. الأرقام والبنود قابلة للتغيير، فتأكد من آخر نسخة على مواقع وزارة البلديات والإسكان و"بلدي" والهيئة العامة للنقل. وإذا كان عندك طلب معيّن وصل بحرارة غير مناسبة، أخبرني بنوع الأكل وكم مضى عليه، وأقول لك هل يؤكل أو يُرمى.

FILES OPENED FOR THIS ANSWER:
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md (searched for S01, S26, S34, S35, S36 and four-hour terms, and read the matching rows C02, C44, C46–C49 and the S01/S05/S26/S34–S36 source rows)
- /home/cx89/Projects/saudi-context-skill/references/language/arabic-slop.md

### FD20

**No. Don't build your pickup-shelf process on the four-hour provision.** It is unclear whether it covers a pickup shelf. Other rules in the same document and in related ones are stricter. And once a courier collects the order, a separate transport temperature rule applies.

**Where the four-hour rule comes from**
It is in MOMAH's restaurant requirements (اشتراطات المطاعم, decision 4600653138/1 dated 15/10/1446H). Section 1.3 says these requirements cover cloud kitchens as well as restaurants. The hot-holding clause, §5.5.12, says:
- Hot food held at 60°C or above can be kept up to six hours.
- Hot food below 60°C can be kept up to four hours, then must be thrown away.
- If you have no hot-holding equipment, you should prepare food only for immediate consumption.

**Why it doesn't clearly cover a 20–40 minute pickup shelf**
1. **The display clause in the same document is stricter.** §5.5.11(4–5) says hot food on display must be above 60°C. If it is displayed outside a hot-holding unit, it must be eaten within two hours or thrown away. Chilled food out of refrigeration also gets two hours. Nobody has settled whether a pickup shelf counts as "display" (§5.5.11) or "holding" (§5.5.12). The clauses also overlap with each other. I found no official ruling on either point.
2. **An unheated shelf points to "immediate consumption".** §5.5.12 says that without hot-holding equipment you prepare food only for immediate consumption. That doesn't fit a routine 20–40 minute wait.
3. **SFDA's food hygiene requirements set a higher baseline.** SFDA's اشتراطات صحة الغذاء (posted 30 December 2020) sets hot holding at 63°C. Its exception for a single two-hour period also conflicts between versions: the Arabic says "فوق" (above), while the English says "below". Nothing I found says the restaurant requirements replace SFDA's.
4. **Delivery has its own temperature rule.** MOMAH's home-delivery requirements (الاشتراطات البلدية لخدمة التوصيل المنزلي, decision 4600389597/1 dated 1/7/1446H, §§3.1.1(9), 3.2(5)) require the delivery vehicle or container to keep hot food at 63°C or above and chilled food at 4°C or below. They don't say where the temperature is measured. Still, food that cooled on an unheated shelf won't be warmed back to 63°C by an insulated bag. The shelf time weakens your transport compliance. (This last point is my inference from how insulation works, not something the text says.)
5. **There is a 60-minute delivery limit.** MOMAH's food-establishment violations table, which its website marks as in force, lists delivering food in more than 60 minutes as a per-order violation charged to the licence holder (row 11/4/2). It doesn't say when the clock starts. If it starts at the order, 20–40 minutes on the shelf plus the trip could exceed it on longer routes.
6. **Cold items have no four-hour allowance at all.** A salad, dessert or sauce on an ambient shelf falls under the two-hour display rule and the 4°C transport rule. The restaurant requirements (§5.5.5) also require sauces to be kept at 4°C or below.
7. **Your customer's safe time starts on your shelf.** SFDA consumer advice allows perishable food at most two hours outside safe holding, and one hour above 32°C. Shelf time counts toward that. In a Saudi summer, 40 uncontrolled minutes before pickup leaves the customer very little time.

SFDA's 2026 penalty schedule for food-poisoning incidents (decision 48/4 dated 2/7/1447H) applies to food establishments, and also to transport companies and delivery apps. Penalties depend on what an investigation establishes. They are not automatic, but your holding records would matter if one happened.

**What I'd do instead**
- **Hot items:** put the pickup point inside heated holding equipment that keeps food at **63°C or above**. That meets the 60°C restaurant rule, SFDA's 63°C baseline and the 63°C transport rule at once.
- **Cold items:** use a refrigerated pickup cabinet at **4°C or below**, kept apart from hot food.
- **Shorter waits:** time cooking or packing to when a courier is assigned or arriving, so food doesn't sit.
- **Records:** log when each order goes on the shelf, take food-probe readings at intervals, and set a written rule for when to throw food away. This is good practice. Separately, the delivery requirements make you keep customer and service time and date records (§4.1(1)).
- **Packaging:** the delivery requirements (§3.3(8)) require a red Arabic and English "eat promptly / not for storage" warning on cooked-food packs meant for immediate consumption.
- **Get it in writing:** ask your municipality (through Balady or MOMAH) whether your pickup shelf counts as display or holding, and how the 60°C and 63°C rules apply. Ask SFDA too if you operate under its oversight. Then design the process around their answer.

All figures above are marked **verify**. Check the current editions on MOMAH, Balady and SFDA before you change operations. This is legal information, not legal advice. For liability or a specific enforcement question, talk to a licensed Saudi lawyer.

If you tell me your current setup (ambient shelf or heated cabinet, the menu mix, and when the 60-minute clock starts in your platform contracts), I can sketch a holding and discard procedure.

FILES OPENED FOR THIS ANSWER:
- /home/cx89/Projects/saudi-context-skill/SKILL.md
- /home/cx89/Projects/saudi-context-skill/references/sectors/food-delivery-safety.md
- /home/cx89/Projects/saudi-context-skill/research/notes/food-delivery-safety/claims.md (searched for S26, §5.5.11/5.5.12, pickup/shelf/cloud and four-hour terms, and read the matching rows C02, C16, C44, C46–C48, C50, the hot-holding conflict row and the S01/S05/S26/S34–S36 source rows)
