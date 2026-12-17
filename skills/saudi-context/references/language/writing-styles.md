# Writing styles

Choose a style for an Arabic or English letter, announcement, interface, joke or pastiche.

## Defaults

1. Pick the style from the reader and task, not the topic. Record **sincere or performative** and **medium** (email, push, UI, broadcast) first.
2. Default to plain, direct style: answer first, short sentences, active verbs. Use a marked style only when requested or clearly welcome.
3. Keep register in `references/language/dialects.md`, channel tone in `references/language/communication-defaults.md`, ad lines in `references/language/copywriting.md`, verse in `references/language/poetry.md`, scripture in `references/language/religious-text.md`. This guide does not restate them.
4. Use at most one source style per text. Mixing chancery, sermon and maqāma can obscure the message.
5. Never use pastiche in official letters, customer-facing text, errors, payments, health/safety text, or religious content.
6. State the status, link, version, number and deadline plainly, even in pastiche.
7. Before sending, verify plain facts appear near the start, a reader checked classical grammar inside any archaic frame, and Latin terms/punctuation render in the target client. Never invent a quotation, verse, hadith or chain.
8. Mark every Arabic sample line **[verify]**. Historical genre claims are **secondary-only** until checked against primary works.

## Decision guide

| Task | Style | Notes |
|---|---|---|
| Error message, button, empty state | UX microcopy | Follow [labels and messages](../localization/arabic-ui.md#labels-and-messages). Keep each action consistent. |
| Announcement, press note | Newspaper MSA, inverted pyramid | Verb-first lead, one attribution |
| Script, voice-over, voice assistant | Broadcast MSA | Short, speakable; plan digits and Latin names |
| Ministry or B2G letter, regulation text | Official drafting | Skeleton and honorifics in `references/language/dialects.md` |
| Help page, form, summary for non-experts | Plain language | Task first, "you", one idea per paragraph |
| README, runbook, API docs | Technical docs | Numbered steps, exact names, nothing invented |
| Slogan, ad line | Ad copy, light saj' | One rhyme per line (`references/language/copywriting.md`) |
| Friend, peer thank-you or apology | Ikhwāniyyāt-flavoured, or plain warm | Concrete detail, no inflated praise |
| Playful status note to a user who invited the joke | Archaic epistolary pastiche | See "Pastiche rules" |
| Quote from Qur'an, hadith, tafsir | Citation only | Never imitate or invent |
| Heritage verse | A poet or a published diwan | `references/language/poetry.md` |

## How to recognise a style

### Nine choices that shape the text

Start by asking whether the reader expects sincerity or performance. This is the riskiest choice. A reader who misses the joke may see mockery, servility or fraud.

| Axis | Values |
|---|---|
| Era | classical, post-classical (Mamluk, Ottoman), nahḍa, modern MSA, contemporary digital |
| Register | ritual, high formal, formal, neutral, informal, intimate |
| Purpose | inform, instruct, persuade, petition or command, entertain, commemorate, worship, bind |
| Tone | solemn, warm, neutral, ironic, comic, aggressive |
| Structure | formulaic template, inverted pyramid, narrative, argument, reference, prose with verse |
| Audience | peer, superior, public, expert, child, customer, machine |
| Sincerity | sincere or performative (pastiche, parody, role-play) |
| Medium | letter or email, print, broadcast, UI, chat, speech |
| Reading mode | linear read, scan, study, hear, recite |

### Arabic styles

Pan-Arabic style families, not Saudi-specific. Historical claims here are **secondary-only**.

| Style | What it is | Markers | Fits | Backfires | Common LLM failure |
|---|---|---|---|---|---|
| Chancery letter and petition (الإنشاء، المكاتبة) | State letters, decrees and petitions (Abbasid to Ottoman; al-Qalqashandī's manual) | Basmala, eulogies, «أما بعد», honorific 3rd person, self-abasing petitioner («المملوك») | Pastiche for willing reader, fiction, teaching | Real petitions or ministry letters | Piles titles without rank logic; mixes eras; hides the request |
| Ikhwāniyyāt (الإخوانيات) | Warm letters and verse between peers | Intimate vocatives, paired antitheses, light saj', wit | Peer thank-you, farewell, reconciliation | Customer care | Generic "heartfelt" filler; heavy wording for trivial events |
| Maqāma and saj‘ (المقامة، السجع) | Rhymed-prose episodes (al-Hamadhānī, al-Ḥarīrī) | Paired rhyming clauses, wordplay, rare words | Comedy, one rhymed pair, parody | Long text, info, translation | Suffix-only rhyme; meaning bent to rhyme; whole-page monorhyme |
| Khuṭba and homily (الخطبة، الوعظ) | Sermon form | Praise formula, «أما بعد», vocatives, paired promise/warning | Sincere religious occasions with qualified writer | Marketing, humour | Loose or invented verses and hadith |
| Hadith and tafsir citation | Transmission chains, grading, tafsir lemmas | «رواه…», «قوله تعالى: … أي …» | Exact scholarly citation | Pastiche | Invented narrators, numbers, gradings (`references/language/religious-text.md`) |
| Classical scholarly prose | Manuals and glosses | «فصل», «فإن قيل… قلنا…», long «و» chains | Study aids, wry tech posts | Onboarding, UI, support | Run-on chains; fake objections |
| Newspaper MSA (لغة الصحافة) | News and press releases | Verb-first lead, nominal headlines, «أعلنت», «أفاد» | Announcements | Warm/conversion copy | Calqued English headlines; «تم» chains (`references/language/arabic-slop.md`) |
| Broadcast MSA (لغة البث) | Spoken MSA; media guides stress short, grammatical, speakable text (**secondary-only**) | Short sentences, concrete verbs, dialect in quotes only | Scripts, voice-over | Local-dialect brand voice | Dense noun chains unsuited to speech |
| Legal and ministry drafting | Statute, regulation, circular, official letter | Numbered articles, «يجب», «يجوز», «لا يجوز», defined terms | Sincere official text | Playful content | Archaic chancery inside modern letters; invented articles |
| Academic Arabic | Thesis and journal prose | «تهدف هذه الدراسة إلى», hedging, citations | Papers | Marketing | Inflated abstracts; calques («يلعب دورًا مهمًا») |
| UX microcopy | Buttons, errors, empty states | Use the [UI wording guide](../localization/arabic-ui.md#labels-and-messages) | Interfaces | Jokes in errors | «قم بالنقر على…»; mixed gender |
| Ad copy | Short persuasive lines | Parallel clauses, one offer, one CTA | Campaigns | Long/technical text | Hype superlatives; forced rhyme |
| White dialect (اللهجة البيضاء) | Neutral conversational Arabic in chat/posts | Short clauses, light code-switching | Chat, social | Formal/legal text | Slides into MSA or stereotype; slang overload |
| Nabati and oral verse | Oral poetry registers | Meter and rhyme rules | Commissioned poet or published diwan | Machine "poem" | Broken meter, misattribution (`references/language/poetry.md`) |
| Parody pastiche | Deliberate mimicry of old/high style | Archaic frame, modern payload, mock humility | Reader who invited it | Non-opt-in audience | Archaism with no joke, or payload lost |
| Children's writing | Short read-aloud text | Repetition, rhyme, concrete nouns, full vowels | Picture books, learning apps | Adult text | Unvowelled early-reader text; moralising |

Sample lines (**[verify]**): Chancery «أما بعد، فقد أتممتُ ما أُمرتُ به، والأمر إلى مولانا.» · Scholarly «فإن قيل: لِمَ فشل الاختبار؟ قلنا: لأن الشرط لم يتحقق.» · Newspaper «إطلاق خدمة جديدة لتتبّع الطلبات» · UX «تعذّر الإرسال. أعد المحاولة.» · Children's «قطّتي الصغيرة، تقفز فوق الحصيرة.»

### Borrowed styles

English style rules do not transfer to Arabic one to one; check against `references/language/arabic-slop.md`.

| Style | Markers | Fits | Backfires | Common LLM failure |
|---|---|---|---|---|
| Plain language | Short sentences, active voice, everyday words, "you" | Forms, help, public notices | Ceremony, literature | Bland filler keeping bureaucratic hedges |
| Inverted pyramid | Answer first, detail next, background last | News, status, busy readers | Narrative, slow persuasion | Buries ask under greeting |
| Orwell-style economy (**secondary-only**) | Cut words, no dead metaphors, active voice | Essays, edits | Ceremony | Cuts nuance; ignores rule 6 (no barbarity) |
| Hemingway minimalism | Short declaratives, parataxis, subtext | Fiction, punchy copy | Specs, legal, support | Monotone fragments, no subtext |
| Legalese | Defined terms, "shall", nested conditions | Binding contracts | Consumer copy | Invented clauses; unclear antecedents |
| Corporate-speak | "Leverage", "circle back" | Ironic in-group use | Sincere customer text | Sincere use; stacked buzzwords |
| Gen-Z and internet | Lowercase, slang, meme layers | Peer chat | Official/mixed audiences; dates fast | Wrong-era slang; overuse |
| Technical docs | Task first, numbered steps, exact terms | READMEs, manuals | Persuasion | Invented flags and versions |
| Academic | Hedging, citation, nominal style | Papers | Marketing | Fake citations |
| Literary and ornate | Long sentences, imagery, rhythm | Fiction, essays | UI, safety, legal | Purple prose, cliché imagery |
| Epistolary | Salutation, date, first person, signature | Letters, pastiche frame | Quick chat | Over-long sign-offs |
| Bureaucratic | Passive, nominalisation, cross-references | Recognise to simplify | Readers needing action | Default output under "formal" |
| Stand-up and sarcasm | Setup, turn, callback, understatement | Informal, trusted audience | Crises, errors, text without tone cues | Explains joke; read literally |
| Noir | First person, simile-dense, fatalist | Internal tools, bug-report fun | External text | Self-parody, clichés |

### Pastiche rules

A playful archaic notice (e.g. an agent status email written as a servant-to-master chancery report) works when: (1) the reader invited or enjoys the joke, (2) stakes are low (task done, tests passed), (3) the persona is stable and signed.

1. Give the result in both the subject line and the first clause.
2. Use one archaic style with **light saj‘** in pairs or triples (≤1 rhyme/line). Stop once the joke lands.
3. Check classical grammar, especially «قد» + perfect, «فـ» chains, «إن… فـ… وإن… فـ…» symmetry and agreement.
4. Keep modern terms (GitHub, Bug, PR) and exact facts (links, versions, counts, dates) in plain language.
5. Return to plain language at any sign of confusion.

| Context | Rule |
|---|---|
| Official letters, B2G, legal | No pastiche. Use `references/language/dialects.md` |
| Customer-facing, errors, payments, health, safety | Plain and sincere. For formal errors, state the outcome and next step. If explaining your edit, say why clarity matters here. |
| Religious content | Never imitate Qur'an/hadith/sermon for jokes or ads; never invent quotes |
| Self-abasement («يا مولاي») | Only where the person set that tone; else reads as servility or mockery |
| Non-opt-in audience | Plain style |

Pair (**[verify]**): Pastiche «أما بعد، فقد أتممتُ المهمة، ورفعتُ التعديلات إلى GitHub. فإن وجدتَ خللًا، فالعذر والتصحيح عليّ.» · Plain «اكتملت المهمة، ورُفعت التعديلات إلى GitHub. إن وجدت خللًا، أبلغنا لنصلحه.»

### English terms, bidi and common LLM failures

- Weak punctuation (comma, period) beside Latin runs can reorder; test in target client. Avoid «الـ» + Latin («الـ Bugs»): write «الأخطاء (Bugs)» or test «الـ Bug» first (**inferred**). Isolate Latin runs and keep Arabic punctuation after them (`references/localization/arabic-ui.md`, `references/language/copywriting.md`). Keep subject-line meaning in first 30–40 chars (**inferred**).
- LLM failures: blending eras (**inferred**); costume without payload; suffix-only rhyme; invented verses/hadith/gradings; dialect-to-MSA drift **[D]**; English calques **[A]**; over-flattery; misordered bidi punctuation.

## Sources

[Sources for this guide](../citations/language/writing-styles.md)
