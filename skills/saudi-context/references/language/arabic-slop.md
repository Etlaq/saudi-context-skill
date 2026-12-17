# Editing generated Arabic

Check generated or translated Arabic for awkward phrasing, unsupported claims and changes in register. For register, see `references/language/dialects.md`. For copy formulas and UI conventions, see `references/language/copywriting.md` and `references/localization/arabic-ui.md`.

Agencies and the press report more complaints about tone than grammar. English sentence structures and shifts in register can make grammatically correct Arabic sound cold, «ركيك» or translated. These are practitioner observations. They do not come from reader research.

Evidence tags: **[A]** Arabic language authority, error manual or Microsoft Saudi Arabic style guide; **[D]** AI-text detection research; **[P]** practitioner or press; **[W]** practice only, no Arabic source found. [P] and [W] are practitioner observations, and [D] measures model output; none measures Saudi reader preference.

## Defaults

- Start with what the product does, who uses it and which figures you can document. Never invent numbers, features, customers or reviews.
- Check sentence order. Verb-first often makes announcements direct («أعلنت الشركة اليوم إطلاق…»). Subject-first is also valid for topic or emphasis; neither proves translation [A].
- Replace broad praise with an established fact or a detail the reader can see. If the source has neither, cut the praise.
- Hold the register. Asked for Saudi dialect, models (ALLaM included) slide into MSA, a hybrid, or English; frontier models scored about half on an expert Saudi-dialect rubric in one 31-prompt benchmark [D] (measures models, not readers). Name the region and re-read every line (`references/language/dialects.md`).
- **Judge clusters, not single words.** «تم»، «خلال»، «تواجد»، «اعتبر» and «يمكن» are normal in human Gulf prose; read in context.
- Run the slop pass below on every Arabic deliverable, then have a native Saudi writer read anything published.
- Don't use an AI detector as a quality gate [D]. In ALHD, zero-shot and few-shot LLM judges scored ~0.45–0.51 accuracy (chance), and fine-tuned BERT fell to 0.617 cross-genre. Social posts are harder to detect than formal abstracts, polished human text looks most human, and machine text runs shorter (confounding length). Detector scores do not measure naturalness.

## What to look for in a draft

### Structural calques (best evidenced)

Arabic editors flag these cases where Arabic words follow English grammar. One source is an essay on «العربية الأعجمية» hosted by the Ministry of Culture. The essay does not set a ministry standard.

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
| «عبر» for "via" in chatty copy (fine in formal) | «تواصل معنا عبر البريد» | «راسلنا بالبريد الإلكتروني» | [A] |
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

### Words models repeat

Detection research finds these overused in LLM Arabic vs human text [D]: «بشكل»، «تعزيز»، «تسليط الضوء على»، «أهمية»، «تهدف إلى»، «يبرز»، «يمكن»، «يتم». LLM abstracts also repeat top words (>3,000 occurrences each vs <2,000 in human abstracts), with title-only generation repeating most [D].

> Slop: «تهدف هذه المبادرة إلى تعزيز الوعي وتسليط الضوء على أهمية الاستدامة»
> Rewrite: «تُعلّم المبادرة أصحاب المتاجر فرز النفايات وتقليل التغليف»

### Openings, transitions and repetition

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
| Question that delays the point | «هل تساءلت يومًا…؟»، «هل تبحث عن…؟» | Keep a question when the reader’s answer changes what comes next or the story genuinely explores it | [W] |
| Triads | «الابتكار والتميز والاستدامة»؛ three cards per section | Match count to facts | [W] |
| Epic marketing vocabulary | «انطلق في رحلة لاكتشاف عالم…»، «أطلق العنان لشغفك»، «بوابتك إلى…» | «جرّب ثلاثة محاصيل إثيوبية هذا الشهر» | [W] |
| Scene-setting openers | «في عالمنا المتسارع»، «في العصر الرقمي» | Start with the point | [W] |
| Throat-clearing | «لا يخفى على أحد»، «مما لا شك فيه» | Delete | [W] |
| Stock metaphors | «حجر الزاوية»، «نسيج»، «منارة» | Literal wording | [W] |

[W] rows are calques of English AI tells; no Arabic study lists them yet, but reviewers flag them.

### Page content

Saudi brand sites also use clichés (Salla's «الرائدة» and «شركاء النجاح», Foodics's «الحل الأمثل»); "a Saudi site does it" is no defence. Examples of concrete copy: Tamara «قسّم مدفوعاتك حتى 24 شهر!» (MSA: «24 شهرًا»), Tabby «ادفع على مهلك», Foodics «أكثر من 40,000 مطعم» («أكثر من» + number is fine; the tell is «أكثر» + adjective).

These are editing examples for existing sections. The page may need only one of them.

| Section | Weak draft | What to try |
|---|---|---|
| Hero | «اكتشف مستقبل التسوق الذكي» | Use «مقاضيك عند بابك خلال 30 دقيقة في الرياض» only where the shop actually guarantees it and states the conditions |
| Subhead | Restates the hero | Who it is for, or one proof point |
| Features | Three cards: «سرعة»، «أمان»، «موثوقية» | Real features, named as users name them |
| About | «نحن شركة رائدة تسعى جاهدة لتقديم أفضل الحلول» | Founding date, location, verified count, licence/CR/VAT |
| Testimonials | Invented names and quotes | Real, attributed reviews only |
| FAQ | Questions nobody asks | Start with real support questions. A store might cover delivery, returns, payment and invoices |
| Closing CTA | «انضم إلينا في هذه الرحلة» | Verb from `references/language/copywriting.md` |

For invitations and controls, see [calls to action](copywriting-formulas.md) and [UI labels](../localization/arabic-ui.md#labels-and-messages). Counts follow Arabic number grammar: «لا يوجد طلاب»، «طالب واحد»، «طالبان», then CLDR plurals (`references/localization/arabic-ui.md`).

### Delivery service copy before and after editing

Slop:
> في عالمنا المتسارع، تلعب الخدمات اللوجستية دورًا محوريًا. نحن لسنا مجرد شركة توصيل، بل شريكك في رحلة النجاح. اكتشف حلولنا المبتكرة التي تتيح لك إدارة شحناتك بشكل سهل وسريع، وآمن.

If all we know is that the service delivers orders, the draft supports a short line **[verify]**.

> نوصّل طلبات متجرك إلى عملائك.

If the brief also confirms that the dashboard lists every shipment and its status, give
readers something they can picture **[verify]**.

> افتح لوحة الشحنات لترى ما وصل إلى عملائك وما لا يزال في الطريق.

A rewrite cannot supply missing delivery times, coverage or notifications. Keep distinctive
language when it carries meaning. Read the line aloud before changing an unusual expression.

## Slop pass

1. Search for «الخاص ب»، «قم ب»، «قام ب»، «يتم»، «بشكل»، «من قبل»، «أكثر» + adjective, «سوف لن»، «بالتالي», a comma before final «و» in a single-word list («سريع، آمن، وموثوق»), and the table phrases; rewrite in prose or justify (keep «تم الحفظ»).
2. If several of the words models repeat appear in one paragraph, rewrite it around concrete verbs.
3. Check sentence openings: mostly verbs or the reader's subject, not repeated «إنّ» or fronted adverbials.
4. Match list items, cards and adjectives to facts; cut any differentiator that fits a competitor unchanged and delete unsourced numbers (UI, legal, safety, specs and exact quotes exempt).
5. Check register line by line against requested register and region; read aloud.
6. Check punctuation and digits: «،» «؟» «؛» and one quote style in Arabic prose (Latin `,` `?` is a translation tell, **unverified** as AI-detection evidence); digits per `references/localization/arabic-ui.md` (Western by default in digital).
7. Have published copy read by a native Saudi writer, or note that review is still pending.

## Sources

[Sources for this guide](../citations/language/arabic-slop.md)
