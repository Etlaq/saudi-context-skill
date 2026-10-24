# Editing generated Arabic

Patterns to check in generated or translated Arabic page content, UI and copy. Register: `dialects.md`; formulas: `copywriting.md`; UI mechanics: `../localization/arabic-ui.md`.

Practitioner observation (a Saudi agency and a press columnist, not reader research): AI Arabic draws complaints less for grammar than for tone: correct but cold, «ركيك», translated in feel. Two likely causes are English structures carried into Arabic and register drift.

Evidence tags: **[A]** Arabic language authority, error manual or the Microsoft Saudi Arabic style guide; **[D]** measured in AI-text detection research; **[P]** practitioner or press; **[W]** practice only, no Arabic source found. [P] and [W] are practitioner observations, and [D] measures model output; none measures what Saudi readers prefer.

## Defaults

- Draft in Arabic from the facts: what the product does, for whom, with which numbers. Then write the Arabic sentence. Never invent numbers, features, customers or reviews to fill a template; models do this readily.
- Check sentence order. A verb-first sentence often makes an announcement direct: «أعلنت الشركة اليوم إطلاق…». Subject-first order is also valid when the subject is the topic or emphasis. Judge the sentence in context, rather than treating either order as proof of translation [A].
- Concrete over grand. A number, a place, a time or a named feature beats abstract praise.
- Hold the register. Asked for Saudi dialect, models (ALLaM included) slide into MSA, a formal MSA–dialect hybrid, or English, and frontier models scored about half marks on an expert Saudi-dialect rubric in one 31-prompt benchmark [D]; that measures models, not readers. Name the region, then re-read every line for register (`dialects.md`).
- **Judge clusters, not single words.** «تم»، «خلال»، «تواجد»، «اعتبر» and «يمكن» are normal in human Gulf prose. Review repeated patterns in context rather than rejecting a word on sight.
- Run the slop pass below on every Arabic page, screen or post, then have a native Saudi writer read anything published.

## Core knowledge

### Structural calques (best evidenced)

English grammar in Arabic words. These are the tells Arabic editors and a criticism essay on «العربية الأعجمية» hosted by the Ministry of Culture name first (an essay, not a ministry language standard).

| Tell | Slop | Rewrite | Tag |
|---|---|---|---|
| «تم/يتم + مصدر» chains in prose | «يتم تحديث التطبيق تلقائيًا» | «يُحدَّث التطبيق تلقائيًا» | [A][D] |
| «قام بـ / قم بـ + مصدر» | «قم بتحميل التطبيق»؛ «قامت الشركة بإطلاق…» | «حمّل التطبيق»؛ «أطلقت الشركة…» | [A] |
| «الخاص بك / الخاص بي» for "your/my" | «أدخل كلمة المرور الخاصة بك»؛ «الملفات الخاصة بي» | «أدخل كلمة مرورك»؛ «ملفاتي» | [A] |
| Repeated «بشكل / بصورة + صفة» | «يعمل التطبيق بشكل سلس»؛ «أعلن وبشكل رسمي» | «يعمل التطبيق بسلاسة»؛ «أعلن رسميًا» | [A][D] |
| «من قِبَل» as the passive agent | «دُوّنت الملاحظات من قِبَل اللجنة» | «دوّنت اللجنة الملاحظات» | [A] |
| «أكثر + صفة» for the elative | «تجربة أكثر سلاسة وأكثر أمانًا» | «تجربة أسلس وأكثر أمانًا» | [A] |
| «كـ» for "as" | «أنا كمصمم…»؛ «نحن كفريق نؤمن…» | «بصفتي مصممًا…»؛ «نؤمن…» | [A] |
| Two nouns sharing one genitive (common on service pages) | «تصميم وتطوير التطبيقات» | «تصميم التطبيقات وتطويرها» | [A] |
| Serial comma before the last «و» in a list of words | «سريع، آمن، وموثوق» | «سريع وآمن وموثوق» (repeat «و») | [A] |
| «سوف لن» | «سوف لن نتوقف» | «لن نتوقف» | [A] |
| «كلما… كلما» | «كلما قرأت، كلما زادت حصيلتك» | «كلما قرأت زادت حصيلتك» | [A] |
| «ضد» for protection | «حماية ضد الفيروسات» | «حماية من الفيروسات» | [A] |
| «عبر» for "via" in conversational copy (fine in formal text) | «تواصل معنا عبر البريد» | «راسلنا بالبريد» | [A] |
| «بالنسبة لـ» as a topic opener | «بالنسبة للأسعار، فقد انخفضت» | «أما الأسعار فقد انخفضت» | [A] |
| «وبالتالي» | «وبالتالي توفّر الوقت» | «لذا / ومن ثَمّ / وبذلك توفّر وقتك» | [A] |
| «على الرغم من… إلا أن» | «على الرغم من صعوبة السوق، إلا أن الشركة ربحت» | «ربحت الشركة رغم صعوبة السوق» / «مع أن السوق صعبة فقد ربحت الشركة» | [A], contested: Microsoft's Saudi guide accepts the form |
| Fronted adverbial, pronoun before its referent | «في تصريح له، قال الوزير…» | «قال الوزير في تصريح له…» | [A] |
| Padding | «في تمام الساعة العاشرة»؛ «بقية الدول الأخرى» | «الساعة العاشرة»؛ «بقية الدول» | [A] |
| «يلعب دورًا محوريًا» | «تلعب التقنية دورًا محوريًا في…» | Say what it does; or «أسهمت التقنية في…» / «أدّت دورًا» | [A], contested: the Cairo Academy is reported as both rejecting and permitting «لعب دورًا» |

Short UI status lines are not chains: «تم الحفظ» and «تم الإرسال» are the standard confirmation pattern (`../localization/arabic-ui.md`). Flag «يتم» in running prose.

### Formal filler

Words that make product copy sound like an official circular. Microsoft's Saudi Arabic guide swaps them [A]:

| Instead of | Write |
|---|---|
| «يتسنى لك» | «يمكنك» |
| «كذلك» | «أيضًا» |
| «اللاحق» | «التالي» |
| «ستحتاج إلى» | «تحتاج إلى» |
| «انقر فوق» | «حدد» / «اضغط» |

### Density words

Detection research finds these overused in LLM Arabic compared with human text [D]: «بشكل»، «تعزيز»، «تسليط الضوء على»، «أهمية»، «تهدف إلى»، «يبرز»، «يمكن»، «يتم». LLM Arabic also leans on its top few words and uses fewer rare ones.

> Slop: «تهدف هذه المبادرة إلى تعزيز الوعي وتسليط الضوء على أهمية الاستدامة»
> Rewrite: say who does what: «تُعلّم المبادرة أصحاب المتاجر فرز النفايات وتقليل التغليف»

### Discourse tells

| Tell | Slop | Rewrite | Tag |
|---|---|---|---|
| Meta-commentary | «من المهم أن نلاحظ أن الأسعار قد ترتفع»؛ «كما رأينا»؛ «تجدر الإشارة» | «قد ترتفع الأسعار» | [P] |
| «الغوص في» (delve) | «دعونا نغوص في عالم التسويق الرقمي» | «نشرح هنا أساسيات التسويق الرقمي» | [P] |
| «ليس مجرد… بل» | «التطبيق ليس مجرد أداة، بل رفيقك اليومي» | «يذكّرك التطبيق بمواعيدك ويرتّب مهامك» | [P] |
| Stacked essay connectors | «علاوة على ذلك»، «بالإضافة إلى ذلك»، «من ناحية أخرى» between short paragraphs | Join with «و / ثم / مع أن», or start a new paragraph | [P][A] |
| «في الختام» summary | A closing paragraph restating the intro | End on the last concrete point or the CTA | [P] |
| Over-signposting | «أولًا… ثانيًا… النقطة الأساسية هي…» | Let the structure carry itself | [P] |
| Fragments, performed candour | «هذا قوي. أنت لا تتغير فقط. أنت تتطور.»؛ «وبصدق؟»؛ «لن أكذب» | Full sentences, plain claims | [P] |
| Em dash asides | «التقنية — كما نعلم — تغيّر كل شيء» | Commas, or «، إذ…» | [P] |
| Emoji bullets | ✅ 🔹 🚀 on every line | Plain lists; emoji only in social copy | [P] |
| Uniform paragraphs | Same opener, length and closing line every paragraph | Vary length; stop when the fact ends | [P] |
| Rhetorical-question opener | «هل تساءلت يومًا…؟»، «هل تبحث عن…؟» | The offer itself | [W] |
| Triads | «الابتكار والتميز والاستدامة»؛ three cards per section | As many items as the facts give | [W] |
| Epic marketing vocabulary | «انطلق في رحلة لاكتشاف عالم…»، «أطلق العنان لشغفك»، «بوابتك إلى…» | «جرّب ثلاث محاصيل إثيوبية هذا الشهر» | [W] |
| Scene-setting openers | «في عالمنا المتسارع»، «في العصر الرقمي» | Start with the point | [W] |
| Throat-clearing | «لا يخفى على أحد»، «مما لا شك فيه» | Delete | [W] |
| Stock metaphors | «حجر الزاوية»، «نسيج»، «منارة» | Literal wording | [W] |

The [W] rows are calques of known English AI tells; no Arabic study lists them yet, but reviewers flag them in practice.

### Page content

Generated landing pages share a template. Saudi brand sites use the clichés too (Salla's «الرائدة» and «شركاء النجاح», Foodics's «الحل الأمثل»), so "a Saudi site does it" is no defence. For product copy, prefer a supported detail and a register that fits the audience. Examples include Tamara «قسّم مدفوعاتك حتى 24 شهر!» (MSA agreement would be «24 شهرًا»), Tabby «ادفع على مهلك», Foodics «أكثر من 40,000 مطعم» («أكثر من» with a number is fine; the tell is «أكثر» plus an adjective).

| Section | Slop version | Better default |
|---|---|---|
| Hero | «اكتشف مستقبل التسوق الذكي» | The benefit with a number: «مقاضيك عند بابك خلال 30 دقيقة في الرياض» |
| Subhead | A restatement of the hero | Who it is for, or the one proof point |
| Features | Three cards: «سرعة»، «أمان»، «موثوقية» with one line each | The real features, named as the user would name them |
| About | «نحن شركة رائدة تسعى جاهدة لتقديم أفضل الحلول» | Founding date, location, verified customer count and relevant registration or licence; CR and VAT numbers are identifiers |
| Testimonials | Invented names and quotes | Real, attributed reviews only |
| FAQ | Questions nobody asks | What support actually gets: delivery, returns, payment, VAT invoice |
| Closing CTA | «انضم إلينا في هذه الرحلة» | One verb from the CTA set in `copywriting.md` |

Forms: imperative for marketing CTAs («حمّل التطبيق»، «تسوّق الحين»), verbal noun for system labels, navigation and tooltips («تسجيل الدخول»، «عرض الصفحات بأكملها»). Counts follow Arabic number grammar: «لا يوجد طلاب»، «طالب واحد»، «طالبان», then CLDR plurals (`../localization/arabic-ui.md`).

### Example

Slop:
> في عالمنا المتسارع، تلعب الخدمات اللوجستية دورًا محوريًا. نحن لسنا مجرد شركة توصيل، بل شريكك في رحلة النجاح. اكتشف حلولنا المبتكرة التي تتيح لك إدارة شحناتك بشكل سهل وسريع، وآمن.

Rewritten (MSA):
> نوصل طلبات متجرك داخل الرياض في اليوم نفسه، وإلى باقي مدن المملكة خلال يومين. تتابع كل شحنة من لوحة واحدة، ويصلك إشعار عند التسليم.

## Slop pass

Run this on every Arabic deliverable:

1. Search for «الخاص ب»، «قم ب»، «قام ب»، «يتم»، «بشكل»، «من قبل»، «أكثر» + adjective, «سوف لن»، «بالتالي»، a comma before the last «و» in a list of single words («سريع، آمن، وموثوق»; a comma between clauses is fine) and the phrases in the tables. Rewrite each hit in prose or justify it; short UI status lines («تم الحفظ») stay.
2. Count the density words: several in one paragraph means rewrite the paragraph around concrete verbs.
3. Check sentence openings: mostly verbs or the subject the reader cares about, not a fronted adverbial or «إنّ» repeated.
4. Count list items, cards and adjectives: the count matches the facts.
5. Check register line by line against the requested register and region (`dialects.md`).
6. In differentiating marketing claims, rewrite or cut any sentence that would fit a competitor unchanged; delete every number you cannot source. Functional UI text, required disclosures, legal and safety wording, factual specs and exact quotations are exempt.
7. Read it aloud in the intended register. Conversational copy should sound natural to the audience; formal notices should remain formal.

## Check before delivering

- [ ] The slop pass ran; every remaining tell has a reason.
- [ ] Every claim is concrete and sourced: a number, place, time, feature or licence; nothing invented.
- [ ] The register is the one asked for, in every line.
- [ ] Digits follow `../localization/arabic-ui.md` (Western by default in digital).
- [ ] Gender and dialect follow `dialects.md`.
- [ ] Published copy has been read by a native Saudi writer, or the delivery says it still needs that review.

## Sources

The [A] calques rest on published Arabic usage guidance and the Microsoft Saudi guide; the [D] words on 2025 detection papers whose lists vary by model. Re-check the [W] items as Arabic sources appear. Full evidence: `research/reports/arabic-ai-slop-and-poetry.md`.

- «العربية الأعجمية.. خطيئة لغة الترجمة» (2023), criticism essay hosted on the Ministry of Culture's Saudi Criticism Lab: https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/
- Microsoft Arabic (Saudi Arabia) Style Guide: https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf
- Common-error manuals: https://saaid.org/Minute/89.htm ; https://www.diwanalarab.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9-10350.html
- «لعب دورًا» dispute: https://www.aleqt.com/2009/11/10/article_299441.html
- Al-Shaibani & Ahmed, Arabic AI-text detection (2025): https://arxiv.org/abs/2505.23276 ; Khairallah & Zubiaga, ALHD (2025): https://www.arxiv.org/pdf/2510.03502
- Saudi dialect evaluation: "Beyond Fluency" https://arxiv.org/abs/2608.29990v1 ; Absher benchmark https://arxiv.org/html/2507.10216v2
- Arabic press on AI writing tells: https://www.albayan.ae/technology/science-technology/artificial-intelligence/30879
- AI Arabic marketing tone (agency practitioner view): https://origami.sa/blog/generative-ai-arabic-marketing-content/ ; Okaz column: https://www.okaz.com.sa/articles/authors/2176377
- DGA 404 template: https://design.dga.gov.sa/guidelines/templates/page-not-found
