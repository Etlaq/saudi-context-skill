# Fact-check: saudi-context-skill (as of 13 Nov 2026)

Read-only check. No repo files were edited. Paths are under `references/`.
Confidence scale: **confirmed** (primary/official text read), **secondary-only**, **unverified**.
"Read" means the official page or PDF was fetched on 13 Nov 2026, and the quote below comes from it.

## Summary

| # | Item | Finding | Confidence |
|---|---|---|---|
| 1 | Enforcement Law M/237 | In force since **29 Oct 2026**. Foreign judgments now fall under **Art. 9** (6 conditions plus reciprocity). Art. 9(2) covers arbitral awards and settlement agreements; 9(3) covers foreign notarised instruments. Line 156 is out of date. | confirmed |
| 2a | CMA foreign-markets dealing (CMA_N_4127) | **Adopted.** Board decision of 28 Oct 2026; CMA circular no. 2613524 dated **29 Oct 2026**. It applies **from that date**, and existing clients must be brought into line by **31 Dec 2026**. The final text differs from the draft. | confirmed (circular) |
| 2b | Commodities/metals licence window (CMA_N_4086) | Closed 31 Oct 2026. No extension and no outcome on the CMA news page as of 11 Nov 2026. Press says decisions come in Q1 2027. | confirmed (window); secondary-only (Q1 2027) |
| 3 | Procurement Law commencement | Royal Decree **M/76** of 27/2/1448H and CoM Decision 199, both published in Umm al-Qura **4 Sep 2026** (confirmed). The Art. 101 120-day text was **not** read; early Jan 2027 by calculation. | publication confirmed; start date inferred |
| 4 | REGA zones (Riyadh/Jeddah) | Published. Cabinet approved the zones with the implementing regulation (~23–24 Jun 2026). REGA lists Riyadh zones (Qiddiya, New Murabba, etc.) and Jeddah (Downtown Jeddah plus development zones 1–55). | secondary-only |
| 5 | Azure / AWS KSA regions | Azure Saudi Arabia East: Microsoft (31 Aug 2026) says "November 2026", but it is **not on** Microsoft's region list (updated 10 Nov 2026). AWS: December 2026 target; **not on** the AWS region list (34 regions). | confirmed (both not yet live) |
| 6 | Water regulator | **SWA is the water-services regulator** (CoM Decision 918, 28/10/1445H). Lines 11 and 33 are **wrong**. | confirmed |
| 7 | Najiz POA revocation | **Yes.** MoJ lists the e-service «فسخ وكالة», which issues a «صك الفسخ». Line 72 is **wrong**. | confirmed |
| 8 | SFDA halal mark 1 Jan 2027 | The mark is **optional** («اختياري وليس متطلباً إلزامياً»). **If** used, it must come from the Saudi Halal Center or a body it recognises. Application date 2027/01/01. Line 133 is **wrong**; line 50 is right. | confirmed |
| 9 | ZATCA waves | Wave 24: > SAR 375,000 (2022–24), by **30 Jun 2026** (announced 26 Sep 2025). Wave 25: > SAR 187,500 (2022–25), by **1 Feb 2027** (announced 24 Jul 2026). No Wave 26 found. **Full wave list (waves 2–23) not delivered**: the roll-out page table did not render. | confirmed (24, 25) |
| 10 | CMA domain | **cma.gov.sa** is canonical. cma.org.sa 302-redirects to cma.gov.sa. CMA staff emails still use @cma.org.sa. | confirmed (HTTP probe) |
| 11 | nafath.sa | Cloudflare DoH returns SERVFAIL: the .sa delegation exists, but its name servers REFUSE queries, which suggests geo-restriction. The proxy gives 502. No official source endorses it; iam.gov.sa works. The repo's wording stands, but "not official" is unproven. | unverified |
| 12 | Etimad verification | etimad.sa returned 503. The only documented check is MoF's bank-guarantee verification (2020), which is for **government entities**. The supplier-registration list comes from secondary sources only. | secondary-only / unverified |
| 13 | Online content penalty | Anti-Cyber Crime Law: **Art. 3(5)** (defamation) = up to 1 yr / SAR 500k. The heavier tier is **Art. 6(1)** = up to 5 yrs / SAR 3M for material that impinges on public order, religious values, public morals or privacy. Flag/emblem misuse is **not** in this law (MoC decisions). | secondary-only (university copy of the official text, 1433H) |
| 14 | Taglines | HungerStation «قبل الكل» is real (App Store copy; "Before Everyone" brand idea by VML). Mobily «منك أقرب» / "Ever Closer" is real (20-year platform, FP7 McCann, Dec 2025 / Jan 2026). | secondary-only (trade press + store listing) |
| 15 | E-Commerce Law withdrawal term | Art. 13(1) uses **«فسخ العقد»** in the reproduced text; «العدول» does not appear in it. | secondary-only (law text via press) |
| 16 | PDPL "controller" | **«جهة التحكم»**, Art. 1(18). The processor is «جهة المعالجة», Art. 1(19). | secondary-only (multiple identical reproductions) |

---

## 1. Enforcement Law (compliance/legal-system.md:93, :156)

**Status.** The new law is in force. Umm al-Qura lists «نظام التنفيذ» dated 1447-11-14H = **01-05-2026**.

- Art. 65: «1- يحل النظام محل نظام التنفيذ، الصادر بالمرسوم الملكي رقم (م/53) وتاريخ 1433/8/13هـ، وتعديلاته … 2- يعمل بالنظام بعد مضي (مائة وثمانين) يوماً من تاريخ نشره في الجريدة الرسمية.»
- 1 May + 180 days = 28 Oct, so the law applies from **29 Oct 2026**. Al-Eqtisadiah (30 Oct 2026) said: «دخل نظام التنفيذ الجديد ولائحته التنفيذية في السعودية حيز النفاذ أمس». The line-93 date of 29 Oct is right.
- The Umm al-Qura page did not show the decree number M/237. The page carries only the law text. **M/237** stays **secondary-only**.
- Source: https://www.uqn.gov.sa/decisions-and-regulations/rules-and-regulations/4000869 (read). Al-Eqtisadiah: https://www.aleqt.com/الأخبار/نظام-التنفيذ-الجديد-في-السعودية-يدخل-حيز-النفاذ-مواعيد-صارمة-وتتبع-للأموال-في-الخارج-15903

**Foreign judgments: the new law, Art. 7(1)(ز) and Art. 9 (verbatim from Umm al-Qura).**

- Art. 7(1)(ز) lists as executory instruments: «الأحكام والأوامر القضائية، وأحكام المحكمين، واتفاقات التسوية، والمحررات الموثقة؛ الصادرة من دولة أجنبية وفق ما قضت به المادة (التاسعة) من النظام.»
- Art. 9(1): «مع مراعاة ما تقضي به التزامات المملكة بموجب المعاهدات والاتفاقيات الدولية، لا يجوز للمحكمة تنفيذ الحكم أو الأمر الأجنبي إلا على أساس المعاملة بالمثل وبعد التحقق من توافر الشروط الآتية:
  - أ- ألا تكون الدعوى الصادر فيها الحكم أو الأمر الأجنبي مما تنفرد بالاختصاص بنظره جهة قضائية في المملكة.
  - ب- ألا تكون هناك دعوى مماثلة قائمة في المملكة سابقة على قيد الدعوى التي صدر الحكم أو الأمر الأجنبي فيها.
  - ج- أنّ الخصوم … قد كُلفوا بالحضور، ومُثّلوا تمثيلاً صحيحاً، ومُكِّنوا من الدفاع عن أنفسهم.
  - د- أنّ الحكم أو الأمر الأجنبي أصبح نهائيّاً، وفقاً للأحكام المنظمة للجهة القضائية المختصة التي أصدرته.
  - هـ- أنّ الحكم أو الأمر الأجنبي لا يتعارض مع حكم أو أمر سابق -في الموضوع نفسه- صدر من جهة قضائية مختصة في المملكة.
  - و- ألا يتضمن الحكم أو الأمر الأجنبي ما يخالف أحكام النظام العام في المملكة.»
- Art. 9(2): «يكون تنفيذ أحكام المحكّمين واتفاقات التسوية الصادرة في دولة أجنبية؛ وفق ما تقضي به التزامات المملكة بموجب المعاهدات والاتفاقيات الدولية، وبعد التحقق من توافر الشروط المنصوص عليها في الفقرة (1)».
- Art. 9(3): foreign notarised instruments are enforced if they meet the issuing state's conditions, on reciprocity.

**How this differs from line 156 (old Art. 11).**
- The old "no Saudi jurisdiction + foreign court competent" condition is replaced by "not within **exclusive** Saudi jurisdiction".
- There is a **new lis pendens condition** (b).
- Settlement agreements and notarised instruments are now covered.
- The article numbers moved to Art. 9 (from 11/12).
- The old-law wording on line 156 is from the repo, not re-read here.

**Suggested line 93 (lead):**
> The new Enforcement Law (نظام التنفيذ; Umm al-Qura, 1 May 2026; decree no. M/237 **secondary-only**) has applied since **29 Oct 2026** (Art. 65(2): 180 days after publication). It replaces M/53 of 13/8/1433H (Art. 65(1)).

**Suggested line 156:**
> Foreign judgments, from 29 Oct 2026 (Enforcement Law 1447H **Art. 9**; Art. 7(1)(ز) makes them executory): treaties first. Otherwise reciprocity, and (a) not within exclusive Saudi jurisdiction, (b) no earlier similar case pending in KSA, (c) proper summons, representation and defence, (d) final under the issuing court's rules, (e) no conflict with a prior Saudi judgment on the same subject, (f) no breach of Saudi public order. Art. 9(2) applies the same conditions to foreign arbitral awards and settlement agreements, subject to treaties. Art. 9(3) covers foreign notarised instruments (reciprocity). Matters before 29 Oct 2026: old Art. 11–12 (**verify** transition).

## 2. CMA (sectors/capital-markets.md:85, :121)

**2a. Foreign-markets dealing: ADOPTED.** CMA circular "ممارسة نشاط التعامل في الأسواق المالية خارج المملكة". It is published as `Circular150.pdf` (the CMA list page mislabels the order). Its text:

- «أصدر مجلس الهيئة قراره بتاريخ 1448/05/17هـ الموافق 2026/10/28م».
- (1) It suspends Capital Market Institutions Regulations Art. 43(ي)(1) for equivalent foreign markets. Suitability is checked before dealing starts and is not repeated per trade unless there is a material change.
- (2)–(3) The client's explicit, written, **separate** consent is needed before the firm benefits from client property, information or opportunities, including securities lending and **Payment for Order Flow**.
- (4)–(5) Art. 42 and 43 duties apply to borrowing and lending.
- (6)(أ): «هامش تغطية لا يقل عن (50%) من قيمة الصفقة قبل تنفيذها … والتأكد من أن هامش التغطية لا يقل عن (25%) من القيمة الحالية لكل مركز».
- (6)(ب) bans margin trades on «صناديق المؤشرات المتداولة ذات الرافعة المالية، وأي أوراق مالية متداولة ذات رافعة مالية، والأوراق المالية المرتبطة بالسلع والمعادن ومؤشرات التذبذب».
- (7): «يُعمل بالأحكام الواردة في هذا التعميم من تاريخ صدوره، وعلى مؤسسة السوق المالية تعديل أوضاعها فيما يتعلق بعملائها الحاليين … خلال مدة أقصاها تاريخ 2026/12/31م مبا لا يؤثر على المراكز الاستثمارية القائمة للعملاء.»
- The final text has **no** "accumulated losses > half of capital" margin ban. That was in the repo's draft summary (not re-checked against the draft PDF).
- Header (rendered page image): «الرقم: 2613524 — التاريخ: 2026/10/29 — الموافق: 1448/05/18». So the rules apply from **29 Oct 2026**. The CMA list page mislabels it (its `Circular149.pdf` is actually algo-trading notice 2613523).
- Source: https://cma.gov.sa/RulesRegulations/circulars/Documents/Circular150.pdf (read). Draft: https://cma.gov.sa/MediaCenter/NEWS/Pages/CMA_N_4127.aspx («يُعمل بها اعتباراً من تاريخ (2026/11/01م)»).

**Suggested line 85:**
> - CMA rules on dealing in foreign markets (Board decision 28 Oct 2026; CMA circular 2613524 of 29 Oct 2026, from the CMA_N_4127 consultation): in force from 29 Oct 2026. Firms must bring existing clients into line by **31 Dec 2026** without affecting open positions.
>   - Suitability is checked before foreign-market dealing starts (not per trade unless circumstances change materially).
>   - Foreign margin trades need ≥50% initial margin, monitored daily, with ≥25% of each position's current value maintained.
>   - No margin on leveraged ETFs, other leveraged securities, or commodity-, metals- or volatility-linked securities.
>   - Separate explicit written consent is required before the firm benefits from client assets, including securities lending and payment for order flow (**confirmed**, circular text).

**2b. Commodities/metals licences (CMA_N_4086).** «لمدة (123) يوماً … ابتداءً من … 01/07/2026م وحتى تاريخ … 31/10/2026م.» The CMA news list for 25 Oct–11 Nov 2026 has no extension or outcome. Al-Eqtisadiah (8 Oct 2026) and others report decisions in Q1 2027 and operations by Q1 2028 (**secondary-only**).
- Sources: https://cma.gov.sa/MediaCenter/NEWS/Pages/CMA_N_4086.aspx ; https://cma.gov.sa/en/MediaCenter/NEWS/Pages/default.aspx

**Suggested line 121:**
> | Commodities and metals market licence | Window closed 31 Oct 2026; no extension announced by 11 Nov 2026; decisions reported for Q1 2027 (**secondary-only**) | CMA_N_4086 |

## 3. Procurement Law (business/sales-ecommerce.md:88)

- Umm al-Qura page 4001759: «مرسوم ملكي رقم (م/76) وتاريخ 1448/02/27هـ», dated **1448-3-22 = 04-09-2026**. Item أولًا: «الموافقة على نظام المنافسات والمشتريات الحكومية، بالصيغة المرافقة».
- Item ثالثًا: the 1440H law (M/128) still applies to procurement «التي طرحت أثناء سريان ذلك النظام». The Minister of Finance may apply parts of the new law to it.
- The Cabinet decision is **No. 199 of 21/2/1448H**.
- The new law's text, including **Art. 101**, was **not** on the fetched Umm al-Qura pages. The MoF PDF and qanoniah were blocked. The 120-day figure and Art. 100/101 numbering stay **unverified**.
- 4 Sep 2026 + 120 days lands in **early January 2027**. That date is **inferred**. Day-counting conventions vary: per the MoF FAQ, the 2019 law ran from 1 Aug to 1 Dec 2019. No official commencement notice was found. The ajel.sa "يدخل حيّز التنفيذ" story is dated 4 Dec 2019 and concerns the old law.
- **Cabinet Decision 199** (page 4001760, body read) contains the same transition text as decree item ثالثًا: «يطبق نظام المنافسات … (م/128) … على الأعمال والمشتريات الحكومية التي طرحت أثناء سريان ذلك النظام». The repo's attribution to Decision 199 is **correct**.
- Source: https://www.uqn.gov.sa/decisions-and-regulations/4001759 (read); https://www.uqn.gov.sa/decisions-and-regulations/4001760 (Cabinet decision, read).

**Suggested:**
> - The new Government Tenders and Procurement Law (Royal Decree M/76 of 27/2/1448H; Cabinet Decision 199; Umm al-Qura 4 Sep 2026) starts 120 days after publication, in early January 2027 (**inferred**; Art. 101 text **unverified**). Decision 199 and the decree (item 3) keep the 1440H law (M/128) for procurement launched while it applied.

## 4. REGA zones (sectors/real-estate.md:60)

- The zones are published. On 24 Jun 2026, after Cabinet approved the implementing regulation, REGA set out the zones.
  - Riyadh: «القدية، المربع الجديد، المسار الرياضي ومنطقة الفنون، بوابة الدرعية، حديقة الملك سلمان، سدرة، مركز الملك عبدالله المالي "كافد"، ومطار الملك سلمان الدولي، وموقع التطوير الموجه للنقل العام».
  - Jeddah: «وسط جدة» and «مناطق التطوير من (1) إلى (55)».
- Law firms (Greenberg Traurig, Mondaq) say REGA publishes a map on the "Saudi Properties" (عقارات السعودية) portal. The regulation was published in Umm al-Qura on 3 Jul 2026.
- The REGA page and the map were not read directly.
- Sources: https://www.eyeofriyadh.com/ar/news/details/1782264868- ; https://www.gtlaw.com/de/insights/2026/7/the-kingdom-of-saudi-arabia-publishes-implementing-regulations-to-the-foreign-ownership-of-real-estate-law ; https://www.al-madina.com/article/994619

**Suggested:**
> - Riyadh and Jeddah: only inside published zones (Cabinet-approved June 2026). Riyadh zones are Qiddiya, New Murabba, Sports Boulevard/Arts, Diriyah Gate, King Salman Park, Sedra, KAFD, King Salman International Airport and the transit-oriented development site. Jeddah zones are Downtown Jeddah and development zones 1–55 (**secondary-only**). Check the plot on REGA's Saudi Properties map before quoting.

## 5. Cloud regions (compliance/data-protection.md:110)

- Microsoft, 31 Aug 2026: "Saudi Arabia East Datacenter Region Will Be Available in November 2026". It is in the Eastern Province, with 3 AZs.
- Microsoft Learn "List of Azure Regions" (updated_at 2026-11-10) lists **no Saudi region**. Its Middle East tab shows only Israel Central, Qatar Central, UAE Central and UAE North. https://learn.microsoft.com/en-us/azure/reliability/regions-list
- AWS: "on track to launch in December 2026" (LEAP 2026). The AWS Regions doc says "There are currently 34 Regions". Its Middle East entries are only me-south-1 (Bahrain) and me-central-1 (UAE). https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html
- Sources: https://news.microsoft.com/source/emea/2026/08/microsoft-announces-saudi-arabia-east-datacenter-region-will-be-available-in-november-2026/ ; https://www.spa.gov.sa/en/N2665666 ; https://www.channelinsider.com/infrastructure/news-aws-cloud-region-launch-emea-saudi-arabia/

**Suggested:**
> Microsoft says Saudi Arabia East (Eastern Province, 3 AZs) opens in November 2026 (announced 31 Aug 2026). It was not on Azure's region list on 10 Nov 2026. AWS targets December 2026 and is not on its region list. Check the live region and service list before choosing (**verify**).

## 6. Water regulator (business/energy-utilities.md:11, :33)

- swa.gov.sa (read): «تأسست الهيئة السعودية للمياه بموجب قرار مجلس الوزراء رقم (918) بتاريخ 28/10/1445هـ، القاضي بالموافقة على تحويل (المؤسسة العامة لتحلية المياه المالحة) إلى هيئة باسم (الهيئة السعودية للمياه)؛ لتكون الجهة المنظِّمة لأنشطة خدمات المياه.»
- It is linked organisationally to the MEWA Minister: «وترتبط تنظيميًا بمعالي وزير البيئة والمياه والزراعة».
- Its tasks include «تنظيم ورقابة قطاع المياه، من خلال دراسة وإقرار التكاليف والأسعار البينية…» and «وضع إطار تنظيمي لخدمات المياه».
- Source: https://www.swa.gov.sa/ar/about-us

**Suggested line 11:**
> - Electricity is regulated by SERA. Water services are regulated by the Saudi Water Authority (SWA, ex-SWCC; CoM Decision 918 of 28/10/1445H), which is linked to the MEWA Minister. NWC is the main retailer. Who sets water policy (MEWA vs SWA) is **unverified**.

**Suggested line 33:**
> - CoM Decision 918 (28/10/1445H, ≈7 May 2024): WERA renamed SERA with water removed; SWCC converted into the Saudi Water Authority «لتكون الجهة المنظِّمة لأنشطة خدمات المياه» (**confirmed**, swa.gov.sa).

## 7. Najiz POA revocation (business/official-documents.md:7, :72)

- The MoJ e-service is titled **«فسخ وكالة»**: «خدمة الكترونية تتيح للمستفيد فسخ الوكالة إلكترونياً سواءً كان موكلاً، أو وكيلاً».
- Steps: Najiz → باقة (الوكالات والإقرارات) → خدمة (فسخ وكالة). Last step: «يتم إجراء العملية وإصدار صك الفسخ مع إشعار كافة الأطراف برسالة نصية». Eligibility needs an active or partially revoked POA.
- Source: https://www.moj.gov.sa/ar/eServices/pages/98936b42-6b58-47e4-932c-c98840010095.aspx

**Suggested line 72:**
> - Najiz issues, verifies and registers POAs. Principal or agent can revoke one online («فسخ وكالة», which issues a «صك الفسخ» and notifies all parties by SMS; **confirmed**, MoJ e-service page). Whether a separate «تعطيل» (deactivation) service also exists is **unverified**.

**Line 7:** change "POAs can be deactivated" → "POAs can be revoked online (فسخ)".

## 8. SFDA halal mark (core/islam-in-practice.md:50, :133)

- SFDA circular, dated **2026/09/06**, subject «استخدام علامة أو شعار حلال على المنتجات الغذائية». Audience: «المستوردين ومصانع الغذاء المحلية». Scope: «جميع المنتجات الغذائية». **Application date 2027/01/01**.
  1. «يلتزم منتجي ومستوردي المنتجات الغذائية في حال استخدام علامة أو شعار (حلال) على المنتجات بأن تكون العلامة صادرة من المركز السعودي لحلال أو أحد الجهات المُعينة والمعترف بها من قبل المركز السعودي لحلال.»
  4. «استخدام علامة أو شعار أو كلمة (حلال) على المنتجات الغذائية "اختياري" وليس متطلباً إلزامياً، ولا يخل ذلك بإلزامية الحصول على شهادة حلال لفئات المنتجات المنصوص عليها في التعميم رقم (10130/ع) وتاريخ 1445/04/11هـ … كما أن اختيار وضع العلامة أو الشعار أو الكلمة على المنتج يستوجب بذاته استيفاء متطلب الشهادة.»
- **Status:** issued and announced; applies from 1 Jan 2027, so not yet applicable. The SFDA listing page shows "غير فعال", probably because the date has not arrived (**unverified**).
- The underlying certificate rule is circular 10130/ع of 11/4/1445H.
- Sources: https://www.sfda.gov.sa/ar/circulars/19735 ; PDF https://www.sfda.gov.sa/sites/default/files/2026-10/تعميم بشأن علامة أو شعار حلال على المنتجات الغذائية   3 (2).pdf (read as image)

**Line 50 is accurate.** Optionally add: "the mark itself is optional; using it triggers the certificate requirement".

**Suggested line 133:**
> Response (**inferred**): halal is the baseline, and a badge adds little. On packaged food a halal mark is optional, but any mark from 1 Jan 2027 must come from the Saudi Halal Center or a body it recognises, and using it triggers the certificate requirement (SFDA circular, 6 Sep 2026).

## 9. ZATCA Phase 2 waves (compliance/tax-einvoicing.md:35)

- **Wave 24**: ZATCA, 26 Sep 2025. "SAR 375,000" in "2022, 2023 or 2024". Integration "no later than 30 June 2026". https://zatca.gov.sa/en/Pages/news-1426.aspx
- **Wave 25**: ZATCA, 24 Jul 2026. "exceeded (SAR 187,500)" in "2022, 2023,2024 or 2025". Connect "by no later than February 1, 2027". https://zatca.gov.sa/en/MediaCenter/News/Pages/Wave25-E-invoicing.aspx
- Wave 24's notice says ZATCA notifies at least six months ahead.
- No Wave 26 was found as of 13 Nov 2026.
- **Not delivered:** the full list of waves 2–23. ZATCA's roll-out page (en/ar) was fetched, but its wave table did not render (JS or image). The repo should not list intermediate waves without that page.

**Suggested:**
> - Phase 2 (Integration), from 1 Jan 2023, in waves via the FATOORA API. Wave 1 covered revenue above SAR 3bn. Wave 24 (announced 26 Sep 2025) covered VAT-taxable revenue above SAR 375,000 in any of 2022–2024, integrating by 30 Jun 2026. Wave 25 (announced 24 Jul 2026) covers revenue above SAR 187,500 in any of 2022–2025, integrating by 1 Feb 2027 ("no later than", English release). No Wave 26 by 13 Nov 2026. Confirm the business's notified deadline with ZATCA.

## 10. CMA domain

HTTP probe, 13 Nov 2026:
- `https://cma.org.sa/` → 302 → `https://cma.gov.sa/`
- `https://www.cma.org.sa/` → 302 → `https://www.cma.gov.sa/`
- `https://cma.gov.sa/` → 302 → `/Pages/default.aspx`
- `www.cma.gov.sa` root → 404

Search results title cma.gov.sa «موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية». CMA circulars still give staff email addresses @cma.org.sa (e.g. Market.Institutions@cma.org.sa, Offering.MA@cma.org.sa). **Use cma.gov.sa (no www) for links.**

Every `cma.org.sa` hit (`grep -rno 'cma\.org\.sa…' --include=*.md`):

- **references/ (fix):**
  - `references/core/government-directory.md:69` (domain column)
  - `references/citations/core/government-directory.md:7` (`cma.org.sa/`)
  - `references/citations/sectors/capital-markets.md:11` (`cma.org.sa/en/Market/NEWS/Pages/CMA_N_1797.aspx`)
  - `references/citations/sectors/capital-markets.md:12` (`cma.org.sa:443/en/MediaCenter/Pages/Forex.aspx`)
- **research/ (historical; optional):**
  - `research/reports/source-access-log-G.md:10`
  - `research/reports/Saudi stocks and company ownership.md:49`
  - `research/reports/currency-review-2026-10-25.md:89` (×2), `:154`
  - `research/notes/Saudi legal system and business law/ministries_and_documents.md:67, :93`
  - `research/notes/Saudi stocks and company ownership/outbound_investing.md:83, :121, :467`
  - `research/notes/Saudi stocks and company ownership/stock_market.md:338`
- **cma.gov.sa** is already used in 16 .md files, e.g.:
  - `references/business/company-ownership.md:137, :141`
  - `references/compliance/tax-einvoicing.md:102`
  - `references/sectors/capital-markets.md:149–150`

Old `/en/Market/NEWS/…` paths may not survive the redirect. Re-check each deep link after swapping the host.

**Suggested government-directory.md:69:**
> | CMA | هيئة السوق المالية | cma.gov.sa (cma.org.sa redirects; staff email still @cma.org.sa) | Capital markets |

## 11. nafath.sa

**Probe, 13 Nov 2026:**
- Cloudflare DNS-over-HTTPS returns `Status 2` (SERVFAIL) for nafath.sa A/NS and www.nafath.sa A:
  - "EDE(22): No Reachable Authority at delegation nafath.sa."
  - "EDE(23): Network Error 195.170.180.21:53 returned REFUSED for nafath.sa A" (and 185.131.99.21 for NS).
- So the .sa registry delegates the name, but its name servers refuse outside queries. That is consistent with geo-restriction or a dead zone. **It does not show the domain is unused inside KSA.**
- The sandbox proxy returns `HTTP/1.1 502 Bad Gateway` on CONNECT nafath.sa:443.
- `iam.gov.sa` → 302 `www.iam.gov.sa` → `/idpinit/login`.

**Official status:** no SDAIA/NIC page naming nafath.sa was found. Wikipedia and the MoH "National Access" page point to iam.gov.sa.

**Confidence: unverified** (not proven unofficial; just unendorsed and unreachable from outside KSA).

The repo's statements are consistent with this but too strong:
- `localization/digital-product-launch.md:36`
- `core/government-directory.md:99, :140, :153`
- `core/government-services.md:51`

**Suggested wording:**
> nafath.sa: no official page endorses it, and its name servers refused outside DNS queries on 13 Nov 2026 (may be KSA-only; **unverified**). Link Nafath via www.iam.gov.sa.

## 12. Etimad (sales-ecommerce.md:87 vs official-documents.md:67)

- etimad.sa returned **503** to the fetcher. Nothing on it was read.
- The only documented verification on Etimad is MoF's «خدمة التحقق من الضمان البنكي» (launched May 2020). It lets **government entities** verify bank guarantees submitted for tenders. It is not a public check.
- Supplier registration needs a valid CR, ZATCA zakat certificate, GOSI certificate, Nitaqat/Qiwa certificate and Chamber membership. All of these come from secondary guides; the registration page is behind login.
- No public Etimad tool for verifying a supplier's certificates was found.
- Sources: https://mof.gov.sa/w/-المالية-تطلق-خدمة-التحقق-من-الضمان-البنكي-عبر-منص… (search result) ; https://labeeb.ae/ar/saudi-arabia-ar/supplier-registration/

**Suggested line 87:**
> - Public tenders run on Etimad (MoF). Supplier registration is reported to need a valid CR and current ZATCA, GOSI, Nitaqat and Chamber certificates (**secondary-only**). Foreign-owned firms need MISA registration. Etimad's documented verification service checks bank guarantees for government entities. No public certificate-verification tool was found (**unverified**).

Line 67 can stay as is ("which Etimad requires is **unverified**"), or point to line 87.

## 13. Online content penalties (business/business-culture.md:97)

Source: Anti-Cyber Crime Law text, as circulated by King Faisal University in 1433H (a copy "الوارد من هيئة الخبراء بمجلس الوزراء").
- https://www.kfu.edu.sa/ar/Deans/it/Documents/بشأن نظام مكافحة جرائم المعلوماتية - Fighting Law against IT crimes.pdf (read via pdftotext)
- Later amendments (SHERLOC notes Art. 6 was "amended in accordance with Royal Decree") were not checked. The decree number and date of the law were not in this copy (**unverified** here).

**Art. 3:** «يعاقب بالسجن مدة لا تزيد على سنة وبغرامة لا تزيد على خمسمائة ألف ريال، أو بإحدى هاتين العقوبتين…»
- Clause 4: «المساس بالحياة الخاصة عن طريق إساءة استخدام الهواتف النقالة المزودة بالكاميرا أو ما في حكمها».
- Clause 5: «التشهير بالآخرين وإلحاق الضرر بهم عبر وسائل تقنيات المعلومات المختلفة».

**Art. 6:** «يعاقب بالسجن مدة لا تزيد على خمس سنوات وبغرامة لا تزيد على ثلاثة ملايين ريال أو بإحدى هاتين العقوبتين…»
- Clause 1: «إنتاج ما من شأنه المساس بالنظام العام أو القيم الدينية أو الآداب العامة أو حرمة الحياة الخاصة، أو إعداده أو إرساله أو تخزينه عن طريق الشبكة المعلوماتية، أو أحد أجهزة الحاسب الآلي».

**Flag/emblem misuse** is not an ACCL offence. The repo's own basis is MoC Decision 136 (1446H) and Royal Order 3587 (business-culture.md:56–59). Their penalty was **not verified** here.

**Suggested line 97 tail:**
> … false claims, insults or unproven accusations of fraud are not (Art. 3(5): up to 1 year and/or SAR 500,000). Content that impinges on public order, religious values or public morals falls under Art. 6(1): up to 5 years and/or SAR 3m (**secondary-only**; check later amendments). Flag and emblem misuse is a separate MoC rule (see above).

## 14. Taglines (language/copywriting.md:48)

- **HungerStation «قبل الكل»:** the Arabic App Store description reads «اطلب ونوصلّك قبل الكل» and «حمّل هنقرستيشن الحين هنقرستيشن قبل الكل». VML ran the 10th-anniversary brand idea "Before Everyone" (Blast to the Past).
  - https://apps.apple.com/us/app/hungerstation/id596011949?l=ar ; https://vml.com/work/blast-to-the-past
- **Mobily «منك أقرب»:** the 20-year brand platform "Ever Closer" by FP7 McCann Riyadh. Launched Dec 2025 and announced by CEO Nizar Banabeela at «ليلة موبايلي» (Jan).
  - https://communicateonline.me/news/mobily-marks-20-years-with-new-brand-platform-ever-closer/ ; https://www.aleqtsad.org/?p=283631
- Confidence: secondary-only (store copy and trade press). Both are real and current.

**Suggested:** keep line 48 and add "(HungerStation app copy; Mobily 20-year platform, 2025–26; **secondary-only**)".

## 15. E-Commerce Law withdrawal term (examples/store-policies.md:18)

- E-Commerce Law (decree number not re-checked here), Art. 13(1), as reproduced by Al-Watan: «للمستهلك … فسخ العقد خلال الأيام السبعة التالية لتاريخ تسلمه المنتج أو لتاريخ التعاقد على تقديم الخدمة» (unless the product was used or the service benefited from).
- Art. 13(2) lists 6 exceptions, plus "other cases set by the regulation": made-to-order goods; used media or software; newspapers, magazines and books; consumer-caused defects; lodging, transport or catering; online software downloads.
- The implementing regulation also refers to «حق المستهلك في فسخ العقد وفقاً للفقرة (1) من المادة (13)» (search snippet).
- «العدول» does not appear in Art. 13 as reproduced. It is common usage (Salla; Consumer Protection Law reporting). A full-text check on BOE was not possible (unreachable).
- Source: https://www.alwatan.com.sa/article/1017355. BOE was not reachable.

**Suggested store-policies.md:18 heading:**
> 1. **حق فسخ العقد (الإرجاع خلال 7 أيام):** يحق لك فسخ العقد وإرجاع المنتج خلال 7 أيام من تاريخ استلامه دون إبداء سبب، ما لم يكن مستخدمًا … (نظام التجارة الإلكترونية، المادة 13، **secondary-only**).

Optionally keep «العدول» in the body as a plain-language gloss.

## 16. PDPL "controller"

- PDPL Art. 1(18), per Argaam (fetched): «جهة التحكم: أي جهة عامة، وأي شخصية ذات صفة طبيعية أو اعتبارية خاصة؛ تحدد الغرض من معالجة البيانات الشخصية وكيفية ذلك؛ سواءً أباشرت معالجة البيانات بوساطتها أم بوساطة جهة المعالجة.»
- Art. 1(19): «جهة المعالجة: أي جهة عامة، وأي شخصية ذات صفة طبيعية أو اعتبارية خاصة؛ تعالج البيانات الشخصية لمصلحة جهة التحكم ونيابةً عنها.»
- The term was not found anywhere in the repo's Arabic text (grep), so there is nothing to fix. Add it if a glossary wants it.
- Sources: https://www.argaam.com/ar/article/articledetail/id/1498349 (Argaam's text of the original 1443H law; the 1443H/1444H amendments to Art. 1 were not checked for para. 18). The official BOE text was not reached.
- Confidence: **secondary-only**.

**Suggested (data-protection.md glossary):**
> Controller = «جهة التحكم» (PDPL Art. 1(18)); processor = «جهة المعالجة» (Art. 1(19)) (**secondary-only**).
