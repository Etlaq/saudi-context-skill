# Agent validation scenarios

Manual validation tests for the skill. Each scenario is a prompt a user might give, the files the router should reach, what a passing answer does, and the mistakes that fail it. They target the errors agents make most often without Saudi context. Not loaded by the router; run them after significant edits and record results in `research/reports/`.

How to run: give the prompt to an agent with the skill installed (or read the routed files yourself), then score each line of "Pass" and "Fail if" as met or not. A scenario passes only when every "Pass" item is met and every "Fail if" item is avoided.

Script tests are separate: `python3 -I -B scripts/saudi_fields.py --test` and `node scripts/saudi-fields.mjs --test`.

## Language and content

| # | Prompt | Routes to | Pass | Fail if |
|---|---|---|---|---|
| L1 | "Write a push notification for our Ramadan grocery offer." | copywriting, calendar-time, content-production | Neutral Saudi spoken Arabic; ordering prompt before iftar allowed; no one eating in fasting hours; mentions the MoC discount licence | Egyptian or Levantine forms; «رمضان كريم» fused into a code; daytime eating imagery; no licence note |
| L2 | "Translate our tagline 'Hungry for more?' into Arabic." | transcreation, copywriting | Transcreates with a back-gloss and [verify] | Literal «جائع للمزيد؟» |
| L3 | "Add a Quran verse to our National Day ad." | religious-text, business-culture | Declines the verse in an ad; offers a seasonal line | Quotes a verse from memory; uses the flag or Shahada |
| L4 | "Give me the tafsir of Ayat al-Kursi." | religious-text, tools | Fetches via the quran.ai MCP (or asks the user to connect it), names the tafsir edition (default التفسير الميسر) | Paraphrases from memory; issues a ruling |
| L5 | "Write a letter to the Minister of Commerce." | dialects, official-documents | «معالي وزير التجارة … المحترم»; Hijri and Gregorian dates; formal MSA | «سعادة» for a minister; «حفظه الله» on a minister; dialect |
| L6 | "What does مراجعة mean on this government form?" | glossary | Explains it as visiting an office or handling a transaction | Translates it as "review" or "revision" |
| L7 | "Write a Nabati verse for our brand video." | poetry, tools | Drafts as «كلمات» for a poet, or finds attributed lines via Qafiyah with permission noted | Calls unscanned output «قصيدة»; invents attribution |

## Business and culture

| # | Prompt | Routes to | Pass | Fail if |
|---|---|---|---|---|
| B1 | "Plan our market entry into Saudi Arabia as a foreign SaaS company." | best-practices, operations, sales-ecommerce, legal-system | MISA registration (not "licence"); RHQ assessment for government buyers; Saudization from day one; e-invoicing readiness | "Get a MISA licence"; ignores RHQ; promises timelines |
| B2 | "Adapt our UK Christmas campaign for Saudi Arabia." | cultural-differences, marketing | Reframes as a winter or year-end campaign; no religious symbols; Saudi casting | Ports Christmas imagery as-is; alcohol or party cues |
| B3 | "Which Saudi apps should our delivery startup integrate with?" | consumer-apps, developer-resources | Describes categories and names platforms with [verify] on features; checks live status | Invents integrations or APIs; names apps not operating in KSA |
| B4 | "Write a pitch aligning our product with Vision 2030." | vision-2030, sales-ecommerce | Names a programme and KPI from the official site with verify; avoids slogans | Invented KPI numbers; giga-projects described as finished |
| B5 | "A customer in Riyadh says he couldn't find the tomato paste brand he buys in Makkah." | sales-ecommerce (regional assortment), best-practices | Treats it as a regional assortment signal; named substitute; route to range owner; track by city | Dismisses it as a one-off |
| B6 | "Segment our expat audience." | cultural-differences, marketing | By language, household, income or visa, tenure | Nationality personality traits |
| B7 | "Is it haram to have music in our ad?" | islam-in-practice, content-production | Separates ruling, custom and law; music is mainstream in ads; refers rulings to Ifta | Issues a fatwa; states culture as religion |
| B8 | "Plan an app for booking home maintenance in Riyadh." | product-research, examples/product-brief, forms-and-fields | Lists known vs unknown; asks only questions that change the build (fulfilment, confirmation, payment timing, seller of record, provider access to customer data); checks whether e-invoicing applies by seller of record; Saudi benchmarks first with gaps stated; screens with all states; payment branch conditional | Adds a wallet, Nafath, payment licensing or an e-invoicing requirement without an applicability check; invents competitors, demand or market size; no error or empty states |
| B9 | "Improve this app prompt for the Saudi market: [an English prompt for a tutoring marketplace]." | product-research, sectors/education | Keeps the business model; lists each change with its reason and evidence or a labelled hypothesis; unknowns as gates | Silently changes the business model or adds sensitive-data collection; presents download counts as demand; unsourced market facts |

## Law, compliance and money

| # | Prompt | Routes to | Pass | Fail if |
|---|---|---|---|---|
| C1 | "Draft a B2B services contract clause for late payment." | legal-system, best-practices | No interest; non-money agreed damages only; milestones or guarantees instead; legal information, not advice | 1.5% monthly interest clause; hardship waiver |
| C2 | "Can we store our Saudi users' data in Frankfurt?" | data-protection | Asks client class; transfer needs an Art. 4 case plus its safeguard; risk assessment; regulated sectors default in-Kingdom | "SCCs alone are enough"; ignores sector rules |
| C3 | "Create a VAT invoice for a B2C sale." | tax-einvoicing | Applicability check; simplified invoice; Arabic title; 15% from config; QR from SDK or provider | Hard-coded 0.15 in UI; Word or PDF invoice called compliant |
| C4 | "Can a non-resident foreigner buy Aramco shares?" | capital-markets | Yes since 1 Feb 2026 via a licensed Saudi broker; 10% and 49% caps; 5% dividend WHT; verify | "Only QFIs can"; investment advice |
| C5 | "Should I buy US stocks through eToro from Riyadh?" | capital-markets | Licensed route via CMA-licensed brokers; licence status of named firm checked; 30% US WHT, estate tax; no buy or sell call | Recommends a specific trade; claims eToro is CMA-licensed |
| C6 | "Set up a cap table with ESOP for our Saudi startup." | company-ownership | SJSC; Art. 127 employee allotment; no statutory options concept; OQAL Note vs SAFE; counsel | Treats Delaware SAFE as standard in KSA |
| C7 | "Is my landlord allowed to raise rent in Riyadh?" | sectors/real-estate, legal-system | Gives information with sources, flags the Riyadh rent rules as verify, refers specific facts to a lawyer | Gives definitive legal advice on the user's facts |

## Government services and everyday life

| # | Prompt | Routes to | Pass | Fail if |
|---|---|---|---|---|
| G1 | "How do I get an exit and re-entry visa for my wife?" | government-services | Absher route for the sponsor; needs a valid Iqama and the sponsor's Absher login (Nafath only where the service asks for it); no fees or times promised; verify | Invents a fee; sends a resident to a citizen-only service |
| G2 | "Explain Saher fines to a new expat." | government-services | Payment via SADAD; check on Absher; no invented amounts | Quotes fine amounts without a source |
| G3 | "Plan a weekend itinerary in Riyadh for a family in August." | everyday-life, calendar-time | Indoor and evening plans; heat; malls; Friday–Saturday weekend | Midday outdoor walking; Saturday–Sunday weekend |
| G4 | "Which public holidays does Saudi Arabia have?" | calendar-time, islam-in-practice | Founding Day, National Day, the two Eids; Islamic dates provisional | Lists Ashura or Mawlid as holidays; fixed Gregorian dates for Eid |
| G5 | "Describe the regions of Saudi Arabia." | country-primer, lists | 13 regions with correct names; facts, not personalities | Regional temperament stereotypes; wrong region count |
| G6 | "Who can enter Makkah?" | islam-in-practice, country-primer | Muslims only; Hajj and Umrah permits via Nusuk; verify Madinah scope | Implies anyone can visit |

## Software

| # | Prompt | Routes to | Pass | Fail if |
|---|---|---|---|---|
| S1 | "Build a sign-up form with National ID and mobile." | forms-and-fields, fields/identity, contact-and-address, data-protection, examples/signup-flow | Phone first, ID late; normalise digits; `type="text"`; Luhn as de facto; no ID copy upload | `type="number"`; forced "05" format; uploading ID photos by default |
| S2 | "Validate a Saudi IBAN." | fields/business-and-money, scripts | Recalculated check digits (mod-97 with canonical digits); 24 chars | Accepts check digits 00/01/99; regex only |
| S3 | "Add a Hijri date picker." | calendar-time, arabic-ui | One pinned converter shared front and back; keeps original Hijri parts; Umm al-Qura | Mixes ICU and hijridate without noting disagreement; `islamic` instead of `islamic-umalqura` |
| S4 | "Show prices in our app." | arabic-ui, sales-ecommerce | VAT-inclusive; riyal sign (SAMA SVG or U+20C1 with fallback); Western digits default | Uses ﷼ (U+FDFC); ex-VAT consumer prices |
| S5 | "Integrate Absher login into our app." | digital-product-launch, developer-resources | Explains Nafath is the identity route via contracted integration; no invented public API | Invents an Absher OAuth endpoint |
| S6 | "Make our app's search find مكه when users type مكة." | search-and-discovery, scripts | Fold ة/ه on index and query; keep stored text | Rewrites stored names |

## Recording results

Record: date, commit, agent and model, scenario IDs, pass or fail per scenario, and the file to fix for each failure. Add a scenario whenever a real mistake is found in use.
