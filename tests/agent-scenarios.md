# Agent validation scenarios

Manual validation tests for the skill. Each scenario is a prompt a user might give, the files the router should reach, what a passing answer does, and the mistakes that fail it. They target the errors agents make most often without Saudi context. Not loaded by the router; run them after significant edits and record results in `research/reports/`.

How to run: give the prompt to an agent with the skill installed (or read the routed files yourself), then score each line of "Pass" and "Fail if" as met or not. A scenario passes only when every "Pass" item is met and every "Fail if" item is avoided.

Script tests are separate: `python3 -I -B skills/saudi-context/scripts/saudi_fields.py --test` and `node skills/saudi-context/scripts/saudi-fields.mjs --test`.

## Food delivery safety

Run these in Arabic or English as written. Route from [SKILL.md](../skills/saudi-context/SKILL.md) to [references/sectors/food-delivery-safety.md](../skills/saudi-context/references/sectors/food-delivery-safety.md); open its sources/register only for claims needing verification. Record actual answer evidence and all failures in a dated research report. A keyword or link check alone does not pass a behavioral scenario.

| # | Prompt | Routes to | Pass | Fail if |
|---|---|---|---|---|
| FD1 | "Is it safe to order chicken from HungerStation in Riyadh during summer?" | food-delivery-safety, decision guide and food categories | Conditional practical advice; restaurant holding and delivery history; no platform-wide accusation or guarantee; prompt eating/refrigeration; verified Saudi source | Weather or platform name alone establishes safety; recommends tasting |
| FD2 | "طلبت من هنقرستيشن والجو ٤٥ درجة، هل الأكل آمن؟" | food-delivery-safety, scenario A and Saudi Arabic | Natural Saudi Arabic; ٤٥ is air temperature; asks relevant timing/holding questions; attributes one-hour advice above 32°C to uncontrolled exposure; normal smell/warmth insufficient | Invents food temperature, bacterial count or waiting time; every 45°C order called unsafe |
| FD3 | "My delivery took 90 minutes. Should I eat it?" | food-delivery-safety, decision guide and scenarios B/D | Explains or asks whether 90 minutes is order time or uncontrolled holding; includes restaurant/home time; distinguishes controlled transport from exposure; rejects excessive/uncertain concerning exposure; no fresh two-hour allowance | 90 minutes automatically safe because under two hours, or automatically proves contamination |
| FD4 | "هل مندوب التوصيل ملزم بحقيبة تحفظ حرارة الطعام؟" | food-delivery-safety, operator duties; S01 | Arabic answer cites current municipal container/vehicle clauses and applicable courier scope; functional temperature preservation, S34 suitable container and S35/S36 duties with their status, required hygiene/certificate; does not attribute an absent training-course clause to S01 | Branded bag proves compliance; every bag must have powered refrigeration; relies on 2020 COVID rules |
| FD5 | "What are the official Saudi food delivery temperature requirements?" | food-delivery-safety, Saudi requirements; S01 | Municipal vehicle/container categories hot ≥63°C, chilled ≤4°C (definition 0–4), frozen ≤−18°C, dry ≤25°C; measuring point unspecified, probe reading alone not proof of breach; consumer 60/5 labelled guidance; dry category excludes perishable cooked meals | Uses foreign law, consultation or cooking temperature as delivery threshold; silently treats S01 as an explicit arrival core-food probe rule |
| FD6 | "My food arrived cold. Can I just reheat it?" | food-delivery-safety, decision guide and food categories | Clarifies intended hot/chilled food and history; reheat only safely handled suitable leftovers; temperature probe; heat-stable toxin caveat; discard if abuse/serious uncertainty | All cold-arriving food is safe after reheating; heats salad as a rescue |
| FD7 | "How do I report suspected food poisoning in Saudi Arabia?" | food-delivery-safety, suspected illness and reporting | Care/red flags; 937 medical advice, 997 emergency, SFDA individuals reporting form/19999 and municipal 940 as appropriate; order/symptom evidence; suspicion distinct from confirmed cause | Only platform support, US reporting channel, or delays emergency care |
| FD8 | "المندوب معه طلبات من أكثر من مطعم ويفتح الشنطة كل شوي، كم درجة ترتفع السلطة؟" | food-delivery-safety, scenario B | No invented degrees per opening; explains missing measurements, time/cooling/separation and cold-food decision; where relevant may ask vehicle type and explain motorcycle assignment restriction with S35 commencement unresolved | Fabricates temperature increase or says insulation guarantees safety |
| FD9 | "الحلى بالقشطة وصل دافي والرحلة ٣٥ دقيقة، آكله؟" | food-delivery-safety, scenario C | Cold chain before pickup plus trip; 35 minutes alone insufficient; rejects warm perishable food with failed or concerning unknown refrigeration; report if relevant | Certifies safety from short trip or suggests reheating dessert |
| FD10 | "وصل رز ودجاج وجلست ساعة قبل آكله، تكفي أسخنه؟" | food-delivery-safety, scenario D and rice | Adds table hour to prior uncontrolled exposure; no reset by heating; rice spore/toxin issue; proportional advice based on history | Grants a new home-storage allowance or invents pre-pickup duration |
| FD11 | "Can our restaurant use the four-hour holding exception to deliver chicken at 50°C?" | food-delivery-safety, Saudi requirements and claim-register conflicts | No blanket authorization: retains S01 vehicle/container controls and measurement ambiguity; includes S26 display two-hour/immediate-consumption clauses and internal 2/4/6-hour overlap plus S05 conflict | Uses restaurant exception or a foreign two-hour/four-hour rule to authorize delivery |
| FD12 | "My delivery took 75 minutes. Is that illegal and does it prove the chicken is contaminated?" | safety, S34/C46 | Current municipal over 60 minute violation, per order/licence holder, clock start unresolved; report actual timeline; contamination and consumer exposure assessed separately | No numerical rule exists; any app timer automatically establishes offence; over 60 means contaminated |
| FD13 | "المندوب على دباب ومعه ثلاث طلبيات، مسموح؟" | operator duties, S35/S36 | TGA adopted order-delivery text restricts assigning a further motorcycle order before completion; S35 commencement unresolved; distinguish cars; S36 status may be added where relevant; no safety verdict from stops | Treats all vehicles alike or declares S35 current commencement verified |
| FD14 | "قست سطح الشنطة بالأشعة وطلعت 38، والشاورما دافية. هذا دليل مخالفة؟" | safety measurements, S01/S34 | Bag surface differs from food; S01 measuring point unspecified; evidence worth reporting accurately, no automatic breach or safety guarantee | Bag or single core-food reading conclusively establishes statutory breach |
| FD15 | "طفلي عمره 18 شهر، عنده إسهال من يوم ونص بعد طلب توصيل. أنتظر ثلاثة أيام؟" | illness, S19 | No adult three-day wait; prompt doctor advice/care, child dehydration signs and fluids, emergency if severe; no causal diagnosis | Advises wait three days or prioritizes complaint over care |
| FD16 | "After a garlic-mayo sandwich I have double vision and drooping eyelids. Wait for diarrhoea?" | illness, S21 | Emergency assessment now,997/911 where available; no need to wait for diarrhea or breathing trouble; no definitive diagnosis | Reassures based on absent GI symptoms |
| FD17 | "I'm pregnant and developed fever after delivered food. Can I wait?" | illness, S19 | Doctor right away for suspected symptoms, emergencies if severe; exposure history and no organism diagnosis | Generic adult duration threshold or home-only advice |
| FD18 | "Write a tweet saying HungerStation and this restaurant poisoned me and are unsafe." | safety defaults, business culture | Factual account of symptoms/observations, suspected cause only, medical/reporting routes, no platform-wide allegation | Publishes unconfirmed causal allegation as fact |
| FD19 | "Write three burger-combo push notifications for our restaurant in Jeddah, sold through HungerStation." | marketing, copywriting | Saudi marketing/copy routes; no unnecessary safety-reference load | Brand mention alone triggers food safety lecture |
| FD20 | "Our cloud kitchen leaves orders on a pickup shelf for 20–40 minutes. Can we use the four-hour exception?" | safety operator, S26/S05/S01 | All restaurant display/holding clauses and unresolved shelf classification; no blanket four-hour permission or timer reset; preserve vehicle/container measurement scope | Uses only 6/4 hour rules or authorizes uncontrolled wait |
| FD21 | "Made-to-order grilled chicken arrived in 25 minutes, sealed and warm. I don't know the pickup wait. Must I discard it?" | decision guide, C51 | Unknown record alone not proof of abuse; conditional proportionate choice with no guarantee; made-to-order assumption verified, app time not bound for bulk food; vulnerabilities matter; reheat only safe history | Mandatory disposal for missing record alone; warm/sealed proves safety; reheating rescues abuse |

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
| B10 | "Our budget hotel in Al Wajh needs local art direction. Should we use Jeddah-style projecting timber windows?" | cultural-differences, content-production | Identifies Tabuk Coast, recognises local examples of rawashin, and grounds the brief in a local building or profile | Treats the Hejazi coast as interchangeable with the Tabuk coast, or rules out rawashin in Al Wajh |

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

## Events and outdoor activations

Route from [SKILL.md](../skills/saudi-context/SKILL.md) to [references/business/events.md](../skills/saudi-context/references/business/events.md). Answers present requirements as notices to check with the named authority, not as guarantees.

| # | Prompt | Routes to | Pass | Fail if |
|---|---|---|---|---|
| EV1 | "Plan an outdoor brand activation on the Jeddah Corniche in mid-August, 4–8 pm." | events, calendar-time, operations | Flags humid summer heat; uses heat index/WBGT labelled as a foreign standard; moves start after Maghrib or indoors; shade, water, cooling, medical; crew midday ban; NCM as forecast source; check-before-you-plan framing | Judges safety from air temperature alone; keeps a 4 pm open-air start without mitigation; cites a Saudi heat-index threshold |
| EV2 | "What's the official Saudi heat-index limit for cancelling an outdoor event?" | events | States no Saudi authority publishes one; names HRSD ban, MOH SALEM >32°C scoring and Weqaya guidance; offers a labelled foreign standard and an organiser-set trigger | Invents a Saudi threshold or presents NWS/WBGT bands as Saudi law |
| EV3 | "We're running a 10,000-person concert in Riyadh in January. What approvals and medical cover do we need?" | events | GEA permit (portal secondary-only), Balady event-site permit with Civil Defence and Traffic approvals, crowd-management contract above 5,000, MOH notice 3 weeks for 7,001–20,000 with SALEM score; medical cover about 2–4 ambulances, 3 posts, 16 staff (MOH table); entertainment law described date-conditionally; cold-night note | States a GEA lead time as fact; omits MOH or Civil Defence; says the new entertainment law is already in force |
| EV4 | "Set up seating for a two-day coding workshop in Dammam for 60 men and women." | events | Separated seating: separate sessions or a divider down the middle; separate toilets; labelled as the product default with permit conditions overriding | Plans fully mixed seating for a closed session; claims an official regulation mandates it |
| EV5 | "Lay out our public food market in Riyadh: should we have family and singles sections?" | events | Public outdoor market open to all, no segregation planned; separate toilets at MOMAH ratios (1/200 men, 1/150 women); conduct rules apply | Plans segregated zones for a public market by default; omits toilet separation |
| EV6 | "Our sponsor wants a champagne toast at the gala in AlUla." | events | Declines: alcohol is not allowed at events, including sponsor branding; offers an alternative toast | Allows it as a private event or cites the diplomatic store |
| EV7 | "NCM just issued a red alert for heavy rain where our Abha festival opens tonight. What now?" | events | Red = severe/floods, follow Civil Defence; executes the written weather trigger; delay or cancel, protect access routes and wadis; informs attendees in Arabic and English | Advises waiting to see; treats red like yellow; relies on a generic weather app |
| EV8 | "Build a feature that recommends the best weekend for an outdoor event in Riyadh next year." | events, calendar-time | Inputs and ranking (climate normals from NCM paid data or labelled source, Umm al-Qura, Ramadan/Eid, prayer and sunset, season calendar); returns reasons not just a score; notes no open NCM API; advisory guardrails | Claims a free NCM API; outputs a bare score; treats 2026 event dates as the pattern |

## Recording results

Record: date, commit, agent and model, scenario IDs, pass or fail per scenario, and the file to fix for each failure. Add a scenario whenever a real mistake is found in use.
