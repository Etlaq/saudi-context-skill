# Editing generated Arabic

Tells to check in generated or translated Arabic page content, UI and copy. Register: `references/language/dialects.md`; formulas: `references/language/copywriting.md`; UI mechanics: `references/localization/arabic-ui.md`.

Practitioner observation (agency and press, not reader research): AI Arabic draws complaints less for grammar than tone: correct but cold, «ركيك», translated in feel, from English structures and register drift.

Evidence tags: **[A]** Arabic language authority, error manual or Microsoft Saudi Arabic style guide; **[D]** AI-text detection research; **[P]** practitioner or press; **[W]** practice only, no Arabic source found. [P] and [W] are practitioner observations, and [D] measures model output; none measures Saudi reader preference.

## Defaults

- Draft from facts: what the product does, for whom, with which numbers. Never invent numbers, features, customers or reviews; models do.
- Check sentence order. Verb-first often makes announcements direct («أعلنت الشركة اليوم إطلاق…»). Subject-first is also valid for topic or emphasis; neither proves translation [A].
- Concrete over grand: a number, place, time or named feature beats abstract praise.
- Hold the register. Asked for Saudi dialect, models (ALLaM included) slide into MSA, a hybrid, or English; frontier models scored about half on an expert Saudi-dialect rubric in one 31-prompt benchmark [D] (measures models, not readers). Name the region and re-read every line (`references/language/dialects.md`).
- **Judge clusters, not single words.** «تم»، «خلال»، «تواجد»، «اعتبر» and «يمكن» are normal in human Gulf prose; read in context.
- Run the slop pass below on every Arabic deliverable, then have a native Saudi writer read anything published.
- Don't use an AI detector as a quality gate [D]. In ALHD, zero-shot and few-shot LLM judges scored ~0.45–0.51 accuracy (chance), and fine-tuned BERT fell to 0.617 cross-genre. Social posts are harder to detect than formal abstracts, polished human text looks most human, and machine text runs shorter (confounding length). Detector scores do not measure naturalness.

## Core knowledge

### Structural calques (best evidenced)

English grammar in Arabic words: tells Arabic editors name first, plus an essay on «العربية الأعجمية» hosted by the Ministry of Culture (an essay, not a ministry standard).

| Tell | Slop | Rewrite | Tag |
|---|---|---|---|
| «تم/يتم + مصدر» chains in prose | «يتم تحديث التطبيق تلقائيًا» | «يُحدَّث التطبيق تلقائيًا» | [A][D] |
| «قام بـ / قم بـ + مصدر» | «قم بتحميل التطبيق»؛ «قامت الشركة بإطلاق…» | «حمّل التطبيق»؛ «أطلقت الشركة…» | [A] |
| «الخاص بك / الخاص بي» for "your/my" | «أدخل كلمة المرور الخاصة بك»؛ «الملفات الخاصة بي» | «أدخل كلمة مرورك»؛ «ملفاتي» | [A] |
| Repeated «بشكل / بصورة + صفة» | «يعمل التطبيق بشكل سلس»؛ «أعلن وبشكل رسمي» | «يعمل التطبيق بسلاسة»؛ «أعلن رسميًا» | [A][D] |
| «من قِبَل» as the passive agent | «دُوّنت الملاحظات من قِبَل اللجنة» | «دوّنت اللجنة الملاحظات» | [A] |
| «أكثر + صفة» for the elative | «تجربة أكثر سلاسة وأكثر أمانًا» | «تجربة أسلس وأكثر أمانًا» | [A] |
| «كـ» for "as" | «أنا كمصمم…»؛ «نحن كفريق نؤمن…» | «بصفتي مصممًا…»؛ «نؤمن…» | [A] |
| Two nouns sharing one genitive | «تصميم وتطوير التطبيقات» | «تصميم التطبيقات وتطويرها» | [A] |
| Serial comma before final «و» in word list | «سريع، آمن، وموثوق» | «سريع وآمن وموثوق» (repeat «و») | [A] |
| «سوف لن» | «سوف لن نتوقف» | «لن نتوقف» | [A] |
| «كلما… كلما» | «كلما قرأت، كلما زادت حصيلتك» | «كلما قرأت زادت حصيلتك» | [A] |
| «ضد» for protection | «حماية ضد الفيروسات» | «حماية من الفيروسات» | [A] |
| «عبر» for "via" in chatty copy (fine in formal) | «تواصل معنا عبر البريد» | «راسلنا بالبريد» | [A] |
| «بالنسبة لـ» as topic opener | «بالنسبة للأسعار، فقد انخفضت» | «أما الأسعار فقد انخفضت» | [A] |
| «وبالتالي» | «وبالتالي توفّر الوقت» | «لذا / ومن ثَمّ / وبذلك توفّر وقتك» | [A] |
| «على الرغم من… إلا أن» | «على الرغم من صعوبة السوق، إلا أن الشركة ربحت» | «ربحت الشركة رغم صعوبة السوق» | [A], contested: Microsoft Saudi guide accepts it |
| Fronted adverbial, pronoun before referent | «في تصريح له، قال الوزير…» | «قال الوزير في تصريح له…» | [A] |
| Padding | «في تمام الساعة العاشرة»؛ «بقية الدول الأخرى» | «الساعة العاشرة»؛ «بقية الدول» | [A] |
| «يلعب دورًا محوريًا» | «تلعب التقنية دورًا محوريًا في…» | Say what it does; or «أسهمت التقنية في…» / «أدّت دورًا» | [A], contested: Cairo Academy both rejects & permits «لعب دورًا» |

Short UI confirmations («تم الحفظ», «تم الإرسال») are standard (`references/localization/arabic-ui.md`); flag «يتم» in running prose. In news copy Al Jazeera's guide avoids the passive unless necessary because it hides the actor [A]. In product copy, name the actor and use a true passive («يُحدَّث التطبيق») only when the actor is unknown or unimportant.

### Formal filler

Swaps from Microsoft's Saudi Arabic guide [A]:

| Instead of | Write |
|---|---|
| «يتسنى لك» | «يمكنك» |
| «كذلك» | «أيضًا» |
| «اللاحق» | «التالي» |
| «ستحتاج إلى» | «تحتاج إلى» |
| «انقر فوق» | «حدد» / «اضغط» |

### Density words

Detection research finds these overused in LLM Arabic vs human text [D]: «بشكل»، «تعزيز»، «تسليط الضوء على»، «أهمية»، «تهدف إلى»، «يبرز»، «يمكن»، «يتم». LLM abstracts also repeat top words (>3,000 occurrences each vs <2,000 in human abstracts), with title-only generation repeating most [D].

> Slop: «تهدف هذه المبادرة إلى تعزيز الوعي وتسليط الضوء على أهمية الاستدامة»
> Rewrite: «تُعلّم المبادرة أصحاب المتاجر فرز النفايات وتقليل التغليف»

### Discourse tells

| Tell | Slop | Rewrite | Tag |
|---|---|---|---|
| Meta-commentary | «من المهم أن نلاحظ أن الأسعار قد ترتفع»؛ «كما رأينا»؛ «تجدر الإشارة» | «قد ترتفع الأسعار» | [P] |
| «الغوص في» (delve) | «دعونا نغوص في عالم التسويق الرقمي» | «نشرح هنا أساسيات التسويق الرقمي» | [P] |
| «ليس مجرد… بل» | «التطبيق ليس مجرد أداة، بل رفيقك اليومي» | «يذكّرك التطبيق بمواعيدك ويرتّب مهامك» | [P] |
| Stacked essay connectors | «علاوة على ذلك»، «بالإضافة إلى ذلك»، «من ناحية أخرى» | Join with «و / ثم / مع أن», or new paragraph | [P][A] |
| «في الختام» summary | Closing paragraph restating the intro | End on last concrete point or CTA | [P] |
| Over-signposting | «أولًا… ثانيًا… النقطة الأساسية هي…» | Let the structure carry itself | [P] |
| Fragments, performed candour | «هذا قوي. أنت لا تتغير فقط. أنت تتطور.»؛ «وبصدق؟»؛ «لن أكذب» | Full sentences, plain claims | [P] |
| Em dash asides | «التقنية — كما نعلم — تغيّر كل شيء» | Commas, or «، إذ…» | [P] |
| Emoji bullets | ✅ 🔹 🚀 on every line | Plain lists; emoji only in social copy | [P] |
| Uniform paragraphs | Same opener, length and closing every paragraph | Vary length; stop when facts end | [P] |
| Headed-bullet scaffolding | Intro, three bold-headed bullets, summary, for a 2-sentence point | Prose; headings only for scanning | [P] |
| Costume without payload | Classical/ceremonial frame («أما بعد…»، «سمعت وأطعت») with no clear status or request | Put status/request first; pastiche only if invited (`references/language/writing-styles.md`) | [W] |
| Rhetorical-question opener | «هل تساءلت يومًا…؟»، «هل تبحث عن…؟» | State the offer | [W] |
| Triads | «الابتكار والتميز والاستدامة»؛ three cards per section | Match count to facts | [W] |
| Epic marketing vocabulary | «انطلق في رحلة لاكتشاف عالم…»، «أطلق العنان لشغفك»، «بوابتك إلى…» | «جرّب ثلاثة محاصيل إثيوبية هذا الشهر» | [W] |
| Scene-setting openers | «في عالمنا المتسارع»، «في العصر الرقمي» | Start with the point | [W] |
| Throat-clearing | «لا يخفى على أحد»، «مما لا شك فيه» | Delete | [W] |
| Stock metaphors | «حجر الزاوية»، «نسيج»، «منارة» | Literal wording | [W] |

[W] rows are calques of English AI tells; no Arabic study lists them yet, but reviewers flag them.

### Page content

Saudi brand sites also use clichés (Salla's «الرائدة» and «شركاء النجاح», Foodics's «الحل الأمثل»); "a Saudi site does it" is no defence. Examples of concrete copy: Tamara «قسّم مدفوعاتك حتى 24 شهر!» (MSA: «24 شهرًا»), Tabby «ادفع على مهلك», Foodics «أكثر من 40,000 مطعم» («أكثر من» + number is fine; the tell is «أكثر» + adjective).

| Section | Slop version | Better default |
|---|---|---|
| Hero | «اكتشف مستقبل التسوق الذكي» | Benefit + number: «مقاضيك عند بابك خلال 30 دقيقة في الرياض» |
| Subhead | Restates the hero | Who it is for, or one proof point |
| Features | Three cards: «سرعة»، «أمان»، «موثوقية» | Real features, named as users name them |
| About | «نحن شركة رائدة تسعى جاهدة لتقديم أفضل الحلول» | Founding date, location, verified count, licence/CR/VAT |
| Testimonials | Invented names and quotes | Real, attributed reviews only |
| FAQ | Questions nobody asks | Delivery, returns, payment, VAT invoice |
| Closing CTA | «انضم إلينا في هذه الرحلة» | Verb from `references/language/copywriting.md` |

Forms: imperative for marketing CTAs («حمّل التطبيق»، «تسوّق الحين»), verbal noun for UI labels and tooltips («تسجيل الدخول»، «عرض الصفحات بأكملها»). Counts follow Arabic number grammar: «لا يوجد طلاب»، «طالب واحد»، «طالبان», then CLDR plurals (`references/localization/arabic-ui.md`).

### Example

Slop:
> في عالمنا المتسارع، تلعب الخدمات اللوجستية دورًا محوريًا. نحن لسنا مجرد شركة توصيل، بل شريكك في رحلة النجاح. اكتشف حلولنا المبتكرة التي تتيح لك إدارة شحناتك بشكل سهل وسريع، وآمن.

Rewritten (MSA):
> نوصل طلبات متجرك داخل الرياض في اليوم نفسه، وإلى باقي مدن المملكة خلال يومين. تتابع كل شحنة من لوحة واحدة، ويصلك إشعار عند التسليم.

## Slop pass

1. Search for «الخاص ب»، «قم ب»، «قام ب»، «يتم»، «بشكل»، «من قبل»، «أكثر» + adjective, «سوف لن»، «بالتالي», a comma before final «و» in a single-word list («سريع، آمن، وموثوق»), and the table phrases; rewrite in prose or justify (keep «تم الحفظ»).
2. Count density words: several in one paragraph means rewrite around concrete verbs.
3. Check sentence openings: mostly verbs or the reader's subject, not repeated «إنّ» or fronted adverbials.
4. Match list items, cards and adjectives to facts; cut any differentiator that fits a competitor unchanged and delete unsourced numbers (UI, legal, safety, specs and exact quotes exempt).
5. Check register line by line against requested register and region; read aloud.
6. Check punctuation and digits: «،» «؟» «؛» and one quote style in Arabic prose (Latin `,` `?` is a translation tell, **unverified** as AI-detection evidence); digits per `references/localization/arabic-ui.md` (Western by default in digital).
7. Have published copy read by a native Saudi writer, or note that review is still pending.

## Sources

[Sources for this guide](../citations/language/arabic-slop.md)
