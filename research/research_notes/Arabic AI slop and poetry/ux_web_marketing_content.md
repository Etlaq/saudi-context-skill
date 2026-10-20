# Arabic UX writing, web content and marketing copy (Saudi focus), and clichés in generated Arabic landing pages

Scope note: about 25 tool calls. Primary sources actually read:
- the Microsoft Arabic (Saudi Arabia) Localization Style Guide PDF (full text extracted)
- the Saudi DGA "Platforms Code" design system (design.dga.gov.sa). Its sitemap was read, and its strings were extracted from the site's JS bundle because the site is a client-rendered SPA.
- live Arabic homepages of Tamara, Tabby, Foodics and Salla (headings and button/link labels scraped on 2026-10-20)
- an Origami.sa article on generative AI and Arabic marketing (June 2026)
- an AnkiWeb forum thread on Arabic button forms

Not reached: Thmanyah, Careem, STC, Jahez, Rasan, the Google and Apple Arabic guides, and the full text of the UAE TDRA guide. See Gaps.

## Q1. What do published Arabic content/UX style guides say (DGA, UAE, Microsoft, others)?

### Takeaway
The Microsoft Arabic (Saudi Arabia) style guide is the most detailed public rulebook. Its voice is clear, friendly and concise, it bans formal filler, it tells writers to rewrite rather than translate literally, and it sets concrete rules for numbers, punctuation, gender and errors. Saudi DGA's Platforms Code has component and template guidance, with small amounts of microcopy embedded in it. It has no standalone voice, tone or content-writing page.

### Cited Findings
**Microsoft Arabic (ara-SAU) Localization Style Guide.** © 2022; the PDF metadata shows it was modified in September 2024. Source: [Microsoft ara-sau StyleGuide PDF](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf)
- Voice (§2.1): "The general style should be clear, friendly and concise. Use language that resembles conversation observed in everyday settings as opposed to the formal, technical language that is often used for technical and commercial content."
- Translators may rewrite (§2.1.1 Flexibility). They should "understand the whole intention of the sentences, paragraphs, and pages, and then re-write just like you are writing the contents yourselves… Sometimes, you may need to remove any unnecessary content."
- Formal words to avoid (§2.1.2):
  - كذلك → أيضا
  - اللاحق → التالي
  - يتسنى لك → يمكنك
- Imperative (§2.1.3): use the plain imperative rather than قم + masdar, e.g. «افتح التطبيق» not «قم بفتح التطبيق».
- Possessives (§2.1.3):
  - Do not render "Your" as «الخاص بك». Use كاف الخطاب on first mention only, or drop it.
  - For "My", use ياء المتكلم: «ملفاتي», not «الملفات الخاصة بي».
  - Arabic sounds more natural with the definite article when the owner is obvious (§4.1.13).
- Literal translation (§2.1.4): "Strict word-to-word translation would make the tone stiff and unnatural." Writers may split sentences and drop descriptors "to make the text snappier."
- Sample microcopy (§2.2.1):
  - «هل تريد المتابعة؟»: direct second person
  - «مفتاح المنتج الذي أدخلته غير صحيح. يُرجى التحقق منه ثم إعادة المحاولة.»: casual, polite retry
  - "All ready to go" → «اكتمل الإعداد وأصبح النظام جاهزا للاستخدام»
- Idioms (§4.1.10): do not swap an English idiom for an Arabic one "unless it is a perfect and natural fit". Otherwise, translate the intended meaning.
- Gender, part 1 (§3.1), neutral nouns:
  - Use collective or neutral nouns: الحضور، فريق عمل، فريق المبيعات، القوى العاملة/طاقم العمل، الجهة المصنّعة.
  - Avoid: المشاركون/المشاركات، موظفون/موظفات، مندوب مبيعات، المصنّع.
  - Use plurals for generalisations (الأشخاص، الأفراد، الطلاب).
  - Name both genders for positions («معلم ومعلمة»).
- Gender, part 2 (§3.1), instructions:
  - "When writing instructions, avoid the imperative form. Instead, use a gerund [masdar] preceded by" the equivalent of "following the below steps".
  - Use يُرجى / يمكنك / يجب followed by a masdar. For example, write «لإنشاء مستند جديد، يمكنك اتّباع الخطوات التالية: تحديد ملف - تحديد جديد - اختيار مستند فارغ», not «حدد ملفا - حدد جديدا - اختر مستندا فارغا».
  - Another example: «للاتصال بأحد الأشخاص، يُرجى تحديد اسم هذا الشخص…».
  - The guide says gender-neutral language applies to new content; legacy material does not have to be updated.
- Tooltips (§3.1): "Use verbal nouns in tooltips." Arabic has no neuter "it", and an icon (أيقونة) is feminine while a button (زر) is masculine, so writers cannot choose between تعرض and يعرض. Use the masdar: "Displays full pages…" → «عرض الصفحات بأكملها…».
- Accessibility (§3.2):
  - Use device-neutral verbs: «حدد», not «انقر فوق».
  - Avoid pity words such as «مصاب بـ» and «يعاني».
  - Spell out & + ~ (e.g. «إضافة إلى», «تقريبا») because screen readers misread them.
  - Keep paragraphs short and sentences simple.
- Numbers (§4.1.12):
  - Zero is written as negation: "0 students" → «لا يوجد طلاب».
  - One is spelled out: «طالب واحد».
  - Two takes the dual: «طالبان».
  - Other numbers are digits.
  - "As a general rule, always use the Western Arabic Numbers (1, 2, 3…) which are becoming standard almost all over the Arab World."
  - English plurals need context: two arrows are «سهمان», not «أسهم» (§4.1.11).
- Punctuation (§4.1.14):
  - Use the Arabic comma «،».
  - Comma, colon and period: no space before, one space after.
  - Use the mirrored question mark «؟».
  - Mark UI names with straight quotes: «القائمة "ملف"».
  - Ellipses as in the source: «يتم الآن تنزيل البرنامج...».
  - Prefer kashida over the keyboard dash.
  - Write percentages with no space: 50%.
  - Use a non-breaking space between a number and its unit or currency (§4.1.15).
- Conjunctions (§4.1.6): Arabic prefers conjunctions such as و، ثم، كما أن، حيث إن، مع أن، من ثم when they correctly join short sentences into a longer one. The table's "modern use" column (preferred) joins sentences. Examples: «مع أنك تتمتع بامتيازات المسؤول، إلا أنه لا يمكنك تغيير نوع الملف» instead of «…ومع ذلك، لا يمكنك…»; «أنشئ ملفا جديدا ثم انسخه على الكمبيوتر» instead of two separate imperatives. This works against the English short-sentence habit, so it should not be read as licence to stack connectives in marketing copy.
- Verb tense (§4.1.16): prefer the "modern" ordering, which avoids سوف/سـ where the simple present works. Example: «تحتاج إلى الاتصال بمسؤول الشبكة في حالة حدوث هذا الخطأ مرة أخرى» rather than «…ستحتاج إلى…». Passive verbs take a ضمة on the first letter to avoid ambiguity.
- Error-message phrase bank (§5.4.1):
  - "Cannot/Could not…" → «تعذر…» («تعذر حذف الملف.»)
  - "Failed to…" → «فشل…»
  - "Cannot find" → «تعذر العثور على…»
  - "Not enough memory" → «الذاكرة غير كافية»
  - "…is unavailable" → «… غير متوفر»
  - Error text should be "more natural, empathetic and not robot-like".
  - Writers should find out what fills each placeholder (%s, %d) so the sentence stays grammatical.

**Saudi DGA Platforms Code (كود المنصات).** Sources: [design.dga.gov.sa](https://design.dga.gov.sa/) and its sitemap. The text below was extracted from the site's JS bundle.
- The sitemap lists foundations, templates and components, among them:
  - [404 template](https://design.dga.gov.sa/guidelines/templates/page-not-found)
  - [buttons](https://design.dga.gov.sa/guidelines/components/actions/buttons)
  - FAQs, help, cookie banner, service-page and chatbot templates
  - [assessment criteria](https://design.dga.gov.sa/AssessmentCriteria)

  It lists no voice/tone or content-writing page. The sitemap URL is https://design.dga.gov.sa/sitemap.xml.
- 404 page guidance ([page-not-found](https://design.dga.gov.sa/guidelines/templates/page-not-found)):
  - Heading «تجنب استخدام لغة تقنية معقدة». The page says «"404 - الصفحة غير موجودة" و"حدث خطأ ما" يعتبران رسائل مقبولة، ولكن إضافة رسالة ودية تساعد في تعزيز تجربة المستخدم».
  - Heading «استخدم رسالة ودية ومختصرة». Example: «عذرًا! لم نستطع إيجاد الصفحة التي تبحث عنها.»
  - Add a CTA such as «العودة إلى الصفحة الرئيسية» or «الرجوع للرئيسية». A second, optional CTA is «الرجوع للصفحة السابقة».
- Cookie banner template: the message example is «نستخدم ملفات تعريف الارتباط لتحسين تجربتك وتحليل استخدام الموقع.». Its actions are «قبول الكل», «رفض الكل» and «إدارة التفضيلات», and the confirmation offers «تراجع». Source: [design.dga.gov.sa templates](https://design.dga.gov.sa/guidelines/templates/cookies-banner)
- Alert component: «تأكد من استخدام لغة واضحة وموجزة في الإشعارات لتعزيز ثقة المستخدم». Its don'ts are unclear language and too many alerts. Source: [design.dga.gov.sa](https://design.dga.gov.sa/guidelines)
- Assessment criteria include «ضمان استراتيجية المحتوى باللغة العربية أولاً ولغة واضحة وموجزة للجمهور المستهدف» and «تأكد من شرح الأخطاء بوضوح». Source: [DGA AssessmentCriteria](https://design.dga.gov.sa/AssessmentCriteria)
- The button docs cover icon placement and grouping («تجميع الإجراءات ذات الصلة معًا»). They give no rule on label grammar. Source: [DGA buttons](https://design.dga.gov.sa/guidelines/components/actions/buttons)

**UAE.** The TDRA "الدليل الإرشادي للمحتوى الرقمي (الويب) لحكومة الإمارات", version 1 (June 2021), covers active voice, headings and short paragraphs for mobile, plus content strategy and audit. This is known only from a search snippet; the PDF link returned 404. Source: [u.ae PDF (dead link)](https://u.ae/-/media/Documents-2021/Content-Guidelines-version-1-Arabic.pdf). This item is WEAKLY SOURCED.

**Android.** Android 14's Grammatical Inflection API exists because "addressing women in masculine form" hurts engagement. Many gendered languages default to the masculine. The documentation lists three options: masculine, feminine, or neutral phrasing. Source: [Android developers (ar)](https://developer.android.com/about/versions/14/features/grammatical-inflection?hl=ar)

**X/Twitter (2021).** Twitter added «العربية (مؤنث)» as a display language and ran the campaign «أتحدث بالمؤنث». Source: [Jakarta Post](https://www.thejakartapost.com/life/2021/06/17/twitter-allows-arabic-users-to-be-addressed-in-the-feminine)

### Inferences
- The Microsoft guide pulls in two directions. §2.1.3 prefers the imperative over قم + masdar, but §3.1 says to avoid the imperative in instructions for gender-neutrality and to use يُرجى/يمكنك + masdar. A skill should state both rules: plain imperative when addressing the user conversationally; masdar for neutral instructions, tooltips, menus and settings.
- DGA's own example labels are all masdar: قبول الكل، رفض الكل، إدارة التفضيلات، العودة إلى الصفحة الرئيسية. Its 404 example also tolerates «عذرًا!» with an exclamation mark. For Saudi government-style UI, a masdar label plus a short, friendly apology message is the documented pattern.

### Gaps
- No Arabic DGA document dedicated to voice, tone or content writing (دليل المحتوى) was found. platformscode.dga.gov.sa did not resolve.
- The full text of the UAE TDRA guide is unavailable (404).
- The Google, Apple and Mozilla Arabic style guides were not fetched.
- The Arabic Wikipedia Manual of Style was not checked.

## Q2. Rules by dimension: buttons (مصدر vs أمر), errors, empty states, voice/tone, gender, numbers, punctuation, loanwords, sentence length

### Takeaway
Saudi products show a clear split in practice. System, account and legal actions use the masdar (تسجيل الدخول، إنشاء حساب). Marketing CTAs use the masculine-singular imperative, sometimes in Gulf dialect (حمّل التطبيق، أنشئ متجرك مجانًا، تسوق الحين). Error messages follow «تعذر…» plus a next step. Numbers are Western digits, except that 0, 1 and 2 are handled with words.

### Cited Findings
**Button labels from live Saudi sites**, scraped 2026-10-20 from the Arabic homepages:
- [Tamara](https://tamara.co/ar-SA):
  - Imperative CTAs: «حمّل تطبيق تمارا», «تسوّق الحين», «اكتشف العروض», «انضم إلى تمارا الآن», «اعرف أكثر», «انضم كتاجر»
  - Masdar for system and legal links: «تسجيل الدخول», «سياسة الخصوصية», «حماية المشتري», «الإبلاغ عن المخالفات»
- [Tabby](https://tabby.ai/ar-SA):
  - Imperative CTAs: «ادفع على مهلك», «احصل على بطاقتك المجانية», «اكسب على مشترياتك اليومية», «وسّع نطاق أعمالك», «اعرف المزيد»
  - Masdar for accounts: «إنشاء حساب», «تسجيل الدخول للشركاء»
- [Foodics](https://www.foodics.com/ar/): «اطلب عرض تجريبي», «جرب نظام فودكس», «كن شريكًا لنا», alongside «تسجيل الدخول»
- [Salla](https://salla.com/): «أنشئ متجرك مجانًا» and «انضم كشريك», alongside «تسجيل دخول» and «تجربة المنصة»

**Masdar vs imperative, community evidence** (WEAKLY SOURCED, forum): YouTube, Chrome, Google Play and Windows 10 mostly use the masdar (إضافة, not أضف). Arguments for the imperative: it feels natural and is usually shorter. One proposed rule:
- indefinite masdar on buttons
- definite masdar in menus and settings
- exceptions when the word is not a masdar (متوفر) or sits in an iḍāfa (حذف الملحوظات)

Source: [AnkiWeb forum](https://forums.ankiweb.net/t/arabic-buttons-nouns-vs-imperatives/63488)

**Errors.** Use «تعذر/فشل…» and add a retry instruction. Example: «كلمة المرور غير صحيحة. لذا رجاء حاول مرة أخرى…». Source: [Microsoft guide §5.4.1, §2.2.1](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf). For 404s, avoid technical language and give a friendly line plus a CTA ([DGA](https://design.dga.gov.sa/guidelines/templates/page-not-found)).

**Empty states and zero counts.** The 0-count rule («لا يوجد طلاب» rather than "0 طلاب") is the only documented guidance. Source: [Microsoft §4.1.12](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf)

**Voice and tone:**
- Conversational, not formal. Drop «يتسنى لك» and «كذلك». Source: [Microsoft §2.1](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf)
- Saudi marketing copy has «إيقاع خاص: مباشر، قريب من القارئ», using local market vocabulary without affectation. Source: [Origami.sa, June 2026](https://origami.sa/blog/generative-ai-arabic-marketing-content/)

**Gender.** Microsoft recommends neutral collectives and masdar instructions ([§3.1](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf)). Android and X offer feminine forms as an opt-in ([Android](https://developer.android.com/about/versions/14/features/grammatical-inflection?hl=ar), [Jakarta Post](https://www.thejakartapost.com/life/2021/06/17/twitter-allows-arabic-users-to-be-addressed-in-the-feminine)). Every Saudi marketing CTA scraped above is masculine singular.

**Numbers and punctuation.** Use Western digits, the Arabic comma «،», «؟», 50% with no space, and a non-breaking space before units or currency. Source: [Microsoft §4.1.12–4.1.15](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf). Saudi brands use Western digits in hero copy: «حتى 24 شهر», «كاش باك حتى 3%», «أكثر من 40,000 مطعم» ([Tamara](https://tamara.co/ar-SA), [Tabby](https://tabby.ai/ar-SA), [Foodics](https://www.foodics.com/ar/)).

**Loanwords.** Saudi brands keep English product and feature names in Latin script or transliterate them freely:
- «فودكس Pay», «إكتشف فودكس Pay» ([Foodics](https://www.foodics.com/ar/))
- «كاش باك» and «تمارا سمارت» ([Tamara](https://tamara.co/ar-SA))
- «مكتبة برومبتات» ([Salla](https://salla.com/))

Microsoft keeps keyboard key names in English when they appear in instructions. Source: [Microsoft §5.4.2](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf)

**Sentence length.** Keep paragraphs short and sentences simple, and read text aloud as a screen reader would. Source: [Microsoft §3.2](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf). The UAE guide stresses short paragraphs for mobile (snippet only).

### Inferences
- A workable rule for a Saudi skill:
  - Masdar for system, navigation, settings, auth and legal labels (تسجيل الدخول، إنشاء حساب، حفظ، إلغاء).
  - Masculine imperative, or a neutral masdar, for marketing CTAs (حمّل التطبيق، ابدأ مجانًا).
  - Pick one form per surface and keep it consistent.
- Real Saudi copy tolerates non-standard forms (observation, not a guideline):
  - Tamara writes «عملاءك» and «شركاءنا» (the standard spelling is عملائك/شركائنا), and «24 شهر» without tanween.
  - Foodics writes «إكتشف» with hamzat qaṭʿ, and «ل إدارة» with a stray space.

  Generated copy should not copy these errors, but it also does not need hyper-classical polish to sound Saudi.

### Gaps
- No published Arabic guide with explicit empty-state patterns was found.
- No Saudi company published a UX writing guide that was found (Careem, STC, Jahez, Tamara, Tabby, Rasan, Foodics). A Saudi "UX Writer (Tamheer)" job listing (attributed to Salla by a search snippet only; the company was not confirmed) shows the role exists but publishes no rules ([Workable](https://jobs.workable.com/jobs/25d0de39-2c75-4384-adc6-fe1db7517d06.md)).
- Sarah Dorra's bilingual Arabic UX writing checklist was seen only as a LinkedIn listing ([LinkedIn](https://eg.linkedin.com/in/sarahdorra)).

## Q3. Clichés in generated Arabic landing pages, and what good Saudi brand copy does instead

### Takeaway
The stock phrases also appear on real Saudi corporate pages, so "Saudi brands avoid clichés" is false:
- Salla uses «الرائدة» and «شركاء النجاح».
- Foodics uses «نصمم مستقبل…» and «الحل الأمثل».

The better Saudi copy (Tamara, Tabby) differs by making concrete, number-bearing claims, using Gulf-dialect verbs in CTAs and headlines, and stating local trust signals such as Sharia compliance.

### Cited Findings
**Observed cliché instances on Saudi sites:**
- [Salla](https://salla.com/): meta description «منصة التجارة الإلكترونية الرائدة في السعودية… وتوفر حلولًا متكاملة»; section title «شركاء النجاح»; «انطلق بتجارتك مهما كان قطاعك»; «سلة.. تجارة ذكيَّة وسهلة»
- [Foodics](https://www.foodics.com/ar/): «الحل الأمثل ل إدارة المطاعم و نقـاط البيع بفاعلية [sic]، معززًا بحلول دفع متقدمة تدعم سلاسة العمليات وتحسين تجربة العميل»; H2 «نصمم مستقبل نقـاط البيع و إدارة المطاعم» [sic]; «نجاح مطعمك يبدأ بالاختيار الصائب…»

**Concrete and dialect-led copy:**
- [Tamara](https://tamara.co/ar-SA):
  - «حلمك بيدك مع تمارا»
  - «عيش تجربة دفع مختلفة مع تمارا بثقة تريح بالك» (Gulf «عيش», «تريح بالك»)
  - «قسّم مدفوعاتك حتى 24 شهر!»
  - «قسّم الرسوم الدراسية على دفعات شهرية مرنة.»
  - «متوافقة مع الشريعة الإسلامية!»
  - CTA «تسوّق الحين»
  - careers line «نبحث عن أشخاص يؤمنون فينا»
- [Tabby](https://tabby.ai/ar-SA):
  - «ادفع على مهلك» (colloquial)
  - «احصل على كاش باك حتى 3%»
  - «أرسل الأموال بدون رسوم تحويل»
  - «اجعل أموالك تحت أمرك»
  - «ضَع تابي في محفظتك»
- [Foodics](https://www.foodics.com/ar/): social proof with a number, «شارك أكثر من 40,000 مطعم نجاحهم مع فودكس!»

**Origami.sa, a Saudi agency (June 2026),** on AI-generated Arabic marketing copy:
- It is «عربية صحيحة لكنها باردة ومترجمة الطابع، تكشف نفسها فورا».
- «المشكلة الحقيقية ليست في النحو بل في النبرة والسياق المحلي».
- Models «قد تخترع أرقاما أو وعودا أو خصائص منتجات غير موجودة».
- «إغراق القنوات بمحتوى مولد متشابه يضعف العلامة».
- Brands should keep a tone guide with «كلمات نستخدمها وكلمات نتجنبها».

The article gives no phrase list. Source: [Origami.sa](https://origami.sa/blog/generative-ai-arabic-marketing-content/)

**English-language advice** (not Arabic-specific): avoid any line that could belong to any company, and talk about customer pain points rather than the company itself. Source: [Skyword Content Standard](https://www.skyword.com/?p=39757); see also [HubSpot cliché taglines](https://blog.hubspot.com/marketing/cliche-marketing-taglines)

**An Arabic AI "humanizer" skill (practitioner, WEAKLY SOURCED)** flags hedging and formulaic language as the top Arabic AI tell. It claims AI hedges at three to four times the human rate, which makes text read as «bureaucratic, evasive». Source: [skillselion humanizer-ar-msa](https://skillselion.com/skills/othmanadi/humanizer-semitic/humanizer-ar-msa)

### Inferences
These are unsourced as an Arabic catalogue and come from the patterns above plus the task brief.

**Likely clichés in generated Arabic landing pages:**
- hero openers: «اكتشف مستقبل…», «انطلق نحو…», «نصمم مستقبل…», «في عالم يتسارع…»
- abstract nouns: «حلول مبتكرة/متكاملة», «الحل الأمثل», «تجربة سلسة», «بكفاءة وفاعلية»
- self-description: «نحن شركة رائدة», «الرائدة في المملكة»
- partnership language: «شريكك في النجاح», «شركاء النجاح»
- three icon cards with abstract nouns: «سرعة · أمان · موثوقية»
- testimonials with initials and no verifiable detail
- FAQs that restate the features

**Rewrite pattern, taken from Tamara and Tabby:**
1. Lead with what the user does, using a verb (قسّم، ادفع، أرسل).
2. Attach a hard number or condition (حتى 24 شهر، بدون رسوم تحويل، 3%).
3. Name the local trust point (الشريعة، ساما/الترخيص where true).
4. Use one colloquial Gulf touch in the CTA or headline (الحين، على مهلك، تريح بالك) rather than throughout.
5. Use real social proof with a count, never fabricated testimonials. Origami warns that models invent numbers and promises.

### Gaps
- No Arabic source was found that catalogues «اكتشف مستقبل…» or «حلول مبتكرة», or that lists «في عالم اليوم» as a known AI tell. The catalogue above is inference.
- Not examined:
  - fake testimonial and generic FAQ patterns in Arabic (no Arabic source)
  - copy from Jahez (bot-blocked), stc pay (fetch failed), Thmanyah (Vercel checkpoint), Careem and Rasan

## Q4. Arabic content-writing courses or articles that list «كليشيهات» to avoid in marketing

### Takeaway
I found no Arabic article or course that gives an explicit list of marketing clichés to avoid. The closest are:
- Origami's recommendation that each brand keep a use/avoid word list
- Microsoft's short list of formal words to replace
- general Arabic freelance-proofreading advice

### Cited Findings
- Microsoft's avoid list is the only published Arabic "words to avoid" table found: كذلك→أيضا، اللاحق→التالي، يتسنى لك→يمكنك، قم بـ+مصدر→أمر، الخاص بك/بي→ضمير متصل. Source: [Microsoft §2.1.2–2.1.3](https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf)
- Origami recommends a brand list of «كلمات نستخدمها وكلمات نتجنبها» but supplies none. Source: [Origami.sa](https://origami.sa/blog/generative-ai-arabic-marketing-content/)
- Common mistakes in Arabic freelance proposals and copy: confusing همزة القطع/الوصل, overusing connectives (أدوات الربط), neglecting punctuation. It also advises reading the copy aloud before publishing. WEAKLY SOURCED (community post; attribution to this exact URL is approximate, taken from a search summary). Source: [Khamsat community](https://khamsat.com/community/stories/793880-%D8%AE%D8%B7%D8%A3-%D8%A5%D9%85%D9%84%D8%A7%D8%A6%D9%8A-%D9%88%D8%A7%D8%AD%D8%AF-%D9%82%D8%AF-%D9%8A%D9%83%D9%84%D9%81%D9%83-%D8%B5%D9%81%D9%82%D8%A9-%D9%83%D8%A7%D9%85%D9%84%D8%A9)
- An Arabic SME blog (Qoyod, a Saudi accounting SaaS) on "30 marketing phrases" says copy should be direct and clear, in simple and motivating language. It is a phrase list *to use*, not to avoid. Source: [Qoyod blog](https://www.qoyod.com/blog/online-stores/30-%d8%b9%d8%a8%d8%a7%d8%b1%d8%a9-%d8%aa%d8%b3%d9%88%d9%8a%d9%82%d9%8a%d8%a9-%d8%aa%d8%ad%d9%81%d8%b2-%d8%b9%d9%85%d9%84%d8%a7%d8%a6%d9%83-%d8%b9%d9%84%d9%89-%d8%a7%d9%84%d8%b4%d8%b1%d8%a7%d8%a1/)

### Inferences
- The skill will likely need to author its own Arabic cliché list. It should be grounded in the observed instances (Salla, Foodics) and in Microsoft's formality list, not cited to an Arabic authority.
- Overusing connectives is a plausible Arabic-specific tell to add, since Khamsat flags it. Examples: «كما»، «بالإضافة إلى ذلك»، «علاوة على ذلك»، «حيث».

### Gaps
- «دليل ثمانية» (Thmanyah writing guide) was not found by search, and thmanyah.com returned a bot checkpoint. Its existence and contents are unverified.
- No Arabic UX-writing course syllabus listing clichés was found. Examples of courses that were not found: Rwaq, Edraak, Misk, or Satr.
