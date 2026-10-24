# Give the skill a working Saudi legal map

As of 24 October 2026 the skill knows nothing about the Saudi legal system as a system, and it needs three new files. The first is a **legal-foundations file** covering Sharia over statute, how laws are made and dated, the courts, Najiz, the lawyers' monopoly on "consultations" and where official texts live. The second is a **government directory** that settles names, domains and renames. The third is an **official-documents file** telling agents to check every document against its issuer's live record, not a PDF. The law the skill touches most has changed fast: the **Civil Transactions Law** (M/191) has governed contracts since 16 Dec 2023; a new **Enforcement Law** (M/237) replaces the 1433H law on about **28 Oct 2026**, four days from now; a new **Copyright Law** took effect on 12 Aug 2026, though the Bureau of Experts database still lists the 2003 law; and the AML Law was amended in April 2026. Two facts should shape every legal answer. **Arabic governs**, in court and in every official translation seen, each labelled "for guidance". And the Law Practice Code Art. 1 makes **"Sharia and statutory consultations" part of the reserved legal profession**, with criminal penalties for unlicensed practice (Art. 37), so the skill must give legal *information* with citations and not apply the law to a user's facts. This is research for the skill's maintainers, not legal advice. Capital markets, CMA rules and the Companies Law belong to the sibling report `research/reports/Saudi stocks and company ownership.md` and are not repeated. Web search ran out early in every research thread, so most findings rest on direct fetches of official pages, chiefly the Bureau of Experts (BOE) database, and the gaps are listed at the end.

## Sharia sits above statute, and the BOE page is the working record

**The Basic Law of Governance states the hierarchy outright.** Royal Order A/90 (27/8/1412H = 1 Mar 1992) makes the Quran and Sunnah the constitution (Art. 1) and "the governing reference" over the Basic Law and every state law (Art. 7). Courts apply Sharia plus "the laws issued by the ruler that do not conflict with the Quran and Sunnah" (Art. 48). Laws are issued and amended by royal decree (Art. 70) and take effect on gazette publication unless they say otherwise (Art. 71) ([BOE, Basic Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/16b97fcb-4833-4f66-8531-a9a700f161b6/1); **verify**). Saudi law calls the legislative power the "regulatory" power (السلطة التنظيمية, Art. 44), which is why a statute is a **نظام**, rendered "Law", never a «قانون».

From those articles and the decree preambles, the working ladder runs from the Quran and Sunnah, through the royal-order basic laws ("A/" numbers), to ordinary laws issued by royal decree ("M/" numbers). Each decree is paired with a Council of Ministers resolution. Below these sit implementing regulations and authority rules (لائحة، قواعد، ضوابط), and then circulars (تعميم). The ladder is **inferred**, and so is the point that a circular has no independent legislative force, since no text defines it. The Civil Transactions Law, for instance, is Royal Decree M/191 (29/11/1444H) with CoM Resolution 820 ([BOE](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/655fdb42-8c96-422b-b8c4-b04f0095c94c/1)).

**There is no binding precedent, but there is a referral brake.** Under the Judiciary Law (M/78, 19/9/1428H), the Supreme Court's General Assembly "sets general principles" (Art. 13). A circuit that wants to depart from one must send the question back to that body (Art. 14) ([BOE, Judiciary Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/ea1765a3-dec3-41a0-a32f-a9a700f26d58/1); **verify**). Agents should call these principles "strongly followed, not binding" (**inferred**), and remember that the Board of Grievances has its own apex court.

**Every law leaves a traceable paper trail.** A minister (CoM Law Art. 22) or the Shura (Shura Law Art. 23) proposes a draft. The Bureau of Experts studies it, often with the Council of Economic and Development Affairs. The Council of Ministers votes on it article by article (Art. 21) and the Shura studies it (Art. 18). It then issues by royal decree and is published in Umm al-Qura ([BOE, Council of Ministers Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/93e87aa7-f344-4711-b97c-a9a700f1662b/1); [BOE, Shura Council Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/b5cf540a-e6ac-426a-b348-a9a700f163de/1); **verify**). Recent laws mostly defer commencement by **90 or 180 days after publication**. For the CTL, 180 days from 19 Jun 2023 computes to 16 Dec 2023, the date law firms report ([Covington/Practical Law](https://www.cov.com/-/media/files/corporate/publications/2023/12/key-features-of-the-new-saudi-civil-transactions-law.pdf); arithmetic **inferred**). Elsewhere firms run a day off: Al Tamimi gives 17 Jun 2022 for the Personal Status Law against a computed 16 Jun. The skill should therefore label any computed date **inferred** and prefer an official announcement. Drafts appear on **Istitlaa** (istitlaa.ncc.gov.sa, the "Public Consultation Platform"), whose footer names the Saudi Competitiveness and Business Center ([Istitlaa](https://istitlaa.ncc.gov.sa/en/Pages/default.aspx); observed 24 Oct 2026). A draft there is not law.

**Three of the four codes in the 2021 codification programme are in force.** BOE shows all three as "ساري":
- the **Evidence Law** (M/43, published 7 Jan 2022, in force 180 days later) ([BOE](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/2716057c-c097-4bad-8e1e-ae1400c678d5/1));
- the **Personal Status Law** (M/73, published 18 Mar 2022, in force 90 days later) ([BOE](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/4d72d829-947b-45d5-b9b5-ae5800d6bac2/1));
- the **Civil Transactions Law** (M/191, in force 16 Dec 2023).

All three are **verify**. The fourth, a **Penal Code for discretionary (ta'zir) crimes**, returned no BOE result on 24 Oct 2026. A June 2026 law-office blog calls it both "issued" and a "draft" in the same post ([Al-Rasheed blog](https://aaaa.com.sa/%D9%83%D9%8A%D9%81-%D9%8A%D8%BA%D9%8A%D8%B1-%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%B9%D9%82%D9%88%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B1%D9%8A%D8%A9-%D8%A7%D9%84%D8%AC%D8%AF/); **secondary-only**, low weight). The skill should call it **unverified**, not "issued" or "not issued".

**The most urgent date is the Enforcement Law's.** Royal Decree **M/237** (3/11/1447H) was published 1 May 2026, and BOE lists it as "in force 180 days after publication". That computes to **28 Oct 2026** (**inferred**). It "shall supersede" the 1433H Enforcement Law, M/53 ([BOE, Enforcement Law 1447](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/67dd54bc-c33a-48c8-8356-b44700a9ab55/1); **verify**). The decree's transition rules:
- Earlier judgments stay valid.
- Enforcement courts now execute decisions of quasi-judicial committees.
- The old chapters on precautionary attachment and insolvency survive until replacement laws arrive.
- Bills of exchange and promissory notes issued before commencement that are not registered on the national e-platforms remain enforcement instruments for **one year** after it (about Oct 2027, **inferred**).

Licensed enforcement-service providers face fines up to SAR 300,000 (**verify**). Skill text that cites M/53 on enforcement or promissory notes goes stale this month.

### Courts, committees and Najiz

**General courts:** the general judiciary runs from the Supreme Court in Riyadh, through the appeal courts, to five kinds of first-instance court: general, criminal, personal status, commercial and labour (Judiciary Law Art. 9).

**Board of Grievances:** a parallel administrative hierarchy. It hears claims against government bodies, government-contract disputes, and challenges to final administrative and committee decisions (BoG Law Art. 13; [BOE, BoG Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/5d3379bd-3547-494e-9fbd-a9a700f26e24/1); **verify**).

**Commercial courts:** under the Commercial Courts Law (M/93, 15/8/1441H) they hear disputes between merchants, contract claims against a merchant where the principal claim exceeds **SAR 100,000** (the SJC may raise the figure), and companies, bankruptcy and IP claims ([BOE](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/38334008-3b70-4c6c-b3af-aba3016a8061/1); **verify** the current threshold).

**Committees:** quasi-judicial committees sit beside the courts. **CRSD** hears securities disputes ([crsd.gov.sa](https://crsd.gov.sa/en/Pages/default.aspx)). **GSTC** hears zakat, tax and customs cases, filed and appealed through its "Hiyad" portal ([gstc.gov.sa](https://gstc.gov.sa/en)). Both are **verify**. The SAMA banking committee was not retrieved.

**Language:** Arabic is the official language of the courts, and foreign-language documents need a certified Arabic translation (Sharia Procedure Law, M/1 of 1435H, Art. 23; [BOE](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/f0eaae46-9f84-40ee-815e-a9a700f268b3/1); **verify**).

**Najiz (najiz.sa) is the Ministry of Justice's front door** ([Najiz](https://www.najiz.sa/applications/landing); **verify**):
- **Menus:** e-services, verification services, a public directory of practising lawyers, enforcement-service providers, marriage officiants, and the 1950 justice line (+966 920001950 from abroad; [MoJ e-services](https://www.moj.gov.sa/en/eServices/Pages/default.aspx)).
- **Official badge:** DGA platform registration no. 20260705051.
- **Developer portal:** API products for the judiciary (63), enforcement (21), the real-estate exchange (27) and notarisation (49) ([developers.najiz.sa](https://developers.najiz.sa/)).

Taradhi (taradhi.moj.gov.sa, «مصالحة | تراضي») is the MoJ settlement platform; its scope is **unverified**.

### Lawyers hold the consultation monopoly, which bounds what an AI may say

The **Law Practice Code** (M/38, 28/7/1422H, most recently amended by M/21 of 26/1/1447H) defines the profession in **Art. 1** as pleading for others before courts, the Board of Grievances and committees "**and practising Sharia and statutory consultations**" ([BOE, Law Practice Code](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/f42655be-79b0-4fd4-bb90-a9a700f26a3e/1); **verify**). Only lawyers on the MoJ register may practise (Art. 3). Only they may plead for others, apart from relatives and statutory representatives (Art. 18 as amended in 1447H). **Art. 37** punishes anyone who impersonates a lawyer or "practises the profession contrary to this Law" with up to a year in prison and/or a fine "لا تقل عن" SAR 30,000. That phrase reads as "not less than", so check the gazette text before calling the figure a minimum or a maximum (**verify**).

No text found addresses AI tools, so where legal information ends and consultation begins is **inferred**. The line is still clear enough to act on. The skill should:
- explain what the law says, with its citation;
- stop short of applying it as a conclusion on the user's facts;
- never present itself as a lawyer;
- never draft pleadings for filing on someone's behalf;
- send the user to a lawyer in the Najiz directory.

Foreign firms are licensed as a professional company with Saudi lawyers, or as a branch. Since M/52 of 1445H, a branch may advise on Saudi law only through a lawyer on the Saudi register (Arts. 50–51, **verify**). The 2022 MoJ implementing regulation for foreign firms was reportedly repealed when the Saudi Bar Association's executive regulations took effect on 15 Jan 2025 ([Lexis Middle East](https://www.lexis.ae/2025/01/21/ksa-new-executive-regulations-for-law-practice-come-into-force/); **secondary-only**). The 2024 draft allowing fully foreign-owned firms does not appear in the BOE text (**unverified**).

### Where official text lives

**laws.boe.gov.sa is the consolidated database.** Each law page shows:
- Hijri dates with their Gregorian equivalents;
- a status: ساري، ساري بعد مدة، لاغي and so on;
- the issuing instruments;
- per-article amendment and repeal notes;
- the original document and its versions;
- often an English "Translated document";
- a "request notification" button.

([BOE, Enforcement Law page](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/67dd54bc-c33a-48c8-8356-b44700a9ab55/1); observed 24 Oct 2026.)

Amendments often arrive through *other* laws' decrees. M/191, for example, repealed Law Practice Art. 25 and Sharia Procedure Arts. 212–217. To catch these, agents must check both the per-article notes and later decrees. **Umm al-Qura (uqn.gov.sa) is the gazette of record** and the fallback when BOE lags or fails. The skill's `poetry.md` already cites the 2026 Copyright Law from it ([UQN](https://www.uqn.gov.sa/details?p=28845)).

**The Arabic text governs.** MoJ's English regulations say so in terms: "This is unofficial translation provided for guidance. The governing text is the Arabic official text" ([MoJ PDF](https://www.moj.gov.sa/Documents/Regulations/pdf/En/Implementing%20Regulation%20for%20Regulating%20the%20Licensing%20of%20Foreign%20Law%20Firms.pdf)).

**BOE was intermittently unreachable.** On 24 Oct 2026 a standard fetcher failed TLS verification, but the same fetch succeeded with checking disabled. That pattern suggests an incomplete certificate chain (**inferred**). The ministries researcher could not connect at all. The skill should treat BOE as a blocked source and fall back to Umm al-Qura. It should not tell agents to turn off certificate checks.

**Decree numbers collide.** The M/ series restarts every Hijri year, so a bare number names several laws:
- **M/36** is the 1412H Anti-Bribery Law and the 1446H Product Safety and Standards decree.
- **M/38** is the 1422H Law Practice Code and the 1443H bribery amendment.
- **M/19** is the 1429H Anti-Commercial Fraud Law, the PDPL (cited in `data-protection.md`) and the Investment Law (cited in `operations.md`).
- **M/148** is the 1445H Whistleblower Law and the PDPL amendment.

**The skill should cite the full instrument.** A citation reads: «نظام المعاملات المدنية» (Civil Transactions Law), Royal Decree M/191 dated 29/11/1444H (18 Jun 2023), Art. n, plus the BOE URL (**inferred**).

## The Civil Transactions Law rewrites how Saudi B2B contracts are drafted

**The CTL is Saudi Arabia's first civil code.** It has 721 articles, codifies rules drawn from Hanbali fiqh, and applies to contracts made before it. There are two exceptions: a party may invoke a conflicting statutory provision or judicial principle, and periods already running continue ([Covington](https://www.cov.com/-/media/files/corporate/publications/2023/12/key-features-of-the-new-saudi-civil-transactions-law.pdf); **secondary-only**). Where the text is silent, the 41 Sharia maxims in Art. 720 apply first, then the Sharia rules most appropriate to the law. Periods are counted in Hijri (Art. 2) ([IBA 2024](https://www.ibanet.org/clint-june-2024-feature-3); **secondary-only**). Riba and excessive gharar remain banned ([IBA 2025](https://www.ibanet.org/saudi-civil-transactions-law)).

The researcher read four articles in the official Arabic on BOE ([BOE CTL](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/655fdb42-8c96-422b-b8c4-b04f0095c94c/1); **verify**):
- **Art. 97, hardship:** the debtor may call for renegotiation but must keep performing. If the parties cannot agree, the court may reduce the obligation. Any contrary agreement is void.
- **Art. 179, agreed compensation:** nothing is due if the debtor proves no harm. The court may cut an exaggerated or partly performed amount. It may raise the amount for "fraud or gross error" (خطأ جسيم), which law firms translate as "gross negligence". The article is mandatory.
- **Art. 295, limitation:** claims are not heard after **10 years**.
- **Art. 296, shorter limitation:** **5 years** for professionals' fees and periodic rights such as rent and wages. Art. 297 sets one year for certain merchants' claims.

That official numbering settles a conflict between law firms: IBA and Covington match BOE, and Ghazzawi's reversed 296/297 is wrong. The table below sets out the drafting consequences. Rows are **secondary-only** unless BOE-confirmed above ([IBA 2024](https://www.ibanet.org/clint-june-2024-feature-3); [Covington](https://www.cov.com/-/media/files/corporate/publications/2023/12/key-features-of-the-new-saudi-civil-transactions-law.pdf); [Gibson Dunn](https://www.gibsondunn.com/liquidated-damages-made-simple-what-saudi-arabia-civil-transactions-law-says/)).

| Clause | CTL rule | Drafting default for the skill |
|---|---|---|
| Late payment | Liquidated damages may not attach to a sum of money (Art. 178); riba banned | No interest clause; use milestones, advances, suspension (Art. 114), bank guarantee or promissory note, proof of actual loss (**inferred**) |
| Liquidated damages | Allowed for non-money obligations; court may cut, refuse or raise them (Art. 179, mandatory) | Set a defensible pre-estimate for delay; don't promise it is untouchable |
| Liability cap | Valid for contract (Art. 173(1)), not for fraud or gross error; tort liability can't be excluded in advance (Art. 173(2)) | Carve out fraud and gross error expressly |
| Hardship | Art. 97 is mandatory | Write a renegotiation procedure; never a "no hardship" waiver (**inferred**) |
| Force majeure | Art. 125 can be reallocated by agreement; impossibility rescinds automatically (Art. 110) | Defined events, notice deadline, mitigation, long-stop termination (de facto checklist, [Mahami](https://www.mahamisaudi.com/en/legal-education/force-majeure/)) |
| Limitation | Parties cannot shorten or extend periods (Art. 305(1)) | No contractual time bar; notice-of-claim conditions are untested (**inferred**) |
| Notice and termination | Damages need notice unless agreed otherwise (Arts. 175–176); express rescission without court is allowed with notice (Art. 108) | Add a deemed-notice clause and listed termination events |
| Negotiation | Bad-faith negotiation attracts damages (Art. 41); silence is not acceptance (Art. 37) | Record who agreed what; don't treat silence as assent |

**Three outside limits apply to any contract.** The Evidence Law requires writing above SAR 100,000 (Art. 66, already in `business-culture.md`). Courts work in Arabic (Sharia Procedure Art. 23). Sharia public order overrides foreign governing-law clauses on riba and on excluding tort liability (**inferred**). The right default is therefore a **bilingual contract with an Arabic-controls clause**, and SCCA or offshore arbitration wherever foreign law is chosen.

**The new Commercial Register and Trade Names Laws are in force** (Royal Decree M/83, dated 19/03/1446H per SAMA). They change the CR in four ways:
- The CR certificate no longer expires.
- The **Unified National Number, starting with 7**, is the identifier.
- An annual confirmation is mandatory. If it is 90 days late, the CR is suspended.
- Subsidiary CRs are abolished, with a five-year grace period.

Banks check a CR through Wathq, the MC website or the **QR code on the certificate** ([SAMA Rulebook circular 106900951](https://rulebook.sama.gov.sa/en/node/10428); **verify**). Clyde & Co reports fines of SAR 500–10,000 depending on legal form, and trade-name reservations valid for 60 days ([Clyde & Co](https://www.clydeco.com/en/insights/2025/09/ksa-commercial-registration-law-and-trade-name-law); **secondary-only**). Its "enacted 21 Jan 2025" clashes with a decree date of about Sep 2024, so check Umm al-Qura. `operations.md` already owns these rules.

**Commercial agency still runs on the 1962 law** (M/11 of 1382H), on the best evidence. Under it:
- The agent must be Saudi.
- The agreement is registered with MoC within three months.
- Courts read exclusivity broadly.
- Courts read termination narrowly against the principal.

([Vanzbon, Jun 2026](https://www.vanzbonsa.com/en/saudi-arabia-trade-distribution-guide/); [Bremer via Mondaq](https://www.mondaq.com/saudiarabia/contracts-and-commercial-law/1598058/amendments-to-the-saudi-commercial-agency-law); **secondary-only**.) An F1000Research paper treats the 2022–23 reforms as enacted, but its own decree citation is internally inconsistent ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12673251/)). With two sources against one, keep the reforms as a draft.

**SCCA is the default Saudi arbitral institution.** Its 2023 Rules apply to arbitrations commenced from 1 May 2023 ([SCCA 2023 Rules](https://sadr.org/arbitration-rules/2023-arbitration-rules); **verify**). The main features:
- **Emergency arbitrator:** appointed within one business day and rules within 14 days.
- **Expedited procedure:** automatic up to **SAR 4m**, with the award due within 30 days of closing.
- **Funding:** third-party funders must be disclosed.
- **Governing law:** the parties choose it (Art. 37).

A **Small Claims Appendix IV** took effect on **1 Aug 2026** and replaced the 2018 e-arbitration rules. It covers claims up to SAR 200,000, normally on documents alone, with an award within 30 days of appointment. SCCA has also issued 2026 Mediation Rules ([SCCA](https://sadr.org/)).

The model clause begins «تُسوَّى أي منازعة أو خلاف أو مطالبة، تنشأ عن هذا العقد أو تتعلق به…». It should name the number of arbitrators, the seat, the language and the governing law. Where wanted, it can also opt out of anonymised award publication (Art. 36(3)) or opt in to expedited procedure above SAR 4m ([SCCA model clauses](https://sadr.org/model-clauses); **verify**). The CTL gives its adjustment powers to the "court or arbitrator", so arbitration does not escape Arts. 97 and 179. The Arbitration Law (M/34 of 1433H) and the New York Convention terms could not be sourced.

## The compliance map: high ceilings, public naming and a lagging database

**Most business-facing penal laws let the authority or court publish the violator's name at the violator's cost (التشهير). Under the Anti-Bribery Law, publication is mandatory.** The table covers laws the skill does not yet have; PDPL, VAT, e-commerce, advertising and labour are owned elsewhere. Every row comes from the BOE text and is **verify**, except Copyright, which rests on the gazette plus law firms.

| Law (instrument, Hijri date) | Who it binds | Headline duty or offence | Ceiling | Naming |
|---|---|---|---|---|
| [Anti-Bribery Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/75e963c8-9ff3-4d10-88a4-a9a700f17f21/1), M/36 of 29/12/1412H, amended M/4 of 1440H and M/38 of 1443H | Officials, plus staff of joint-stock companies, banks and state-owned firms (Art. 8), and foreign officials | Public bribery; **private-sector bribery both ways (Art. 9 bis)**; trading in influence by "any person" (Art. 5) | 10 yrs / SAR 1m (public); 5 yrs / SAR 500k (private); company **10× the bribe and a government-contract bar** (Art. 19) | Mandatory (Art. 21) |
| [AML Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/0657dfce-95f8-463a-9d87-aa3900ec7b51/1), M/20 of 5/2/1439H, **amended M/223 of 27/10/1447H** | Financial institutions and DNFBPs, including legal and accounting services (Art. 15) | Risk-based CDD, PEPs, records; report suspicion "immediately and directly" to SAFIU | SAR 5m per administrative violation; legal person **SAR 50m and at least 2× the funds**; unexplained-wealth confiscation (new Art. 33) | Optional (Art. 32) |
| [Product Safety Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/7f147afb-5a81-4744-a4bf-b1cd00b831ea/1), M/36 of 29/1/1446H | Makers, importers, authorised reps; **online sales included** (Art. 3); SFDA products excluded | No unsafe product made, sold or **advertised** (Art. 5) | SAR 10m; closure up to 1 yr | Optional (Art. 34) |
| [Standards and Quality Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/c487b0ff-8e52-442d-bf62-b1cd009fdc57/1), same decree | Users of SASO marks and certificates | Misuse of quality marks | SAR 1m; certificate suspension or cancellation | Optional (Art. 22) |
| [Anti-Commercial Fraud Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/85eb2897-bec6-4c0c-b1d7-ac7c008ec09c/1), M/19 of 23/4/1429H; BOE status "text being updated" | Anyone dealing in products | Fraud, deception, counterfeits | SAR 1m / 3 yrs where health harmed; shop closure up to 1 yr | Not seen |
| [Anti-Cyber Crime Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/25df73d6-0f49-4dc5-b010-a9a700f2ec1d/1), M/17 of 8/3/1428H | Everyone | Art. 3 defamation via IT and camera-phone privacy; Art. 6 content against public order, religious values or morals | SAR 5m / 10 yrs (Art. 7); site closure | Optional (Art. 6 as amended) |
| [Telecom and IT Act](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/ae610645-e094-48ef-814e-aeb4009d244f/1), M/106 of 2/11/1443H | Providers, including **offshore digital content platforms**, which need an authorisation (تصريح) | Licence, registration or authorisation | **SAR 25m**; service suspension; **platform blocking** | Not seen |
| [Competition Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/e3605c0d-ef87-4cff-b5da-aa3f0102bbb4/1), M/75 of 29/6/1440H | All undertakings | Anti-competitive agreements (Art. 5), dominance abuse (Art. 6), **notify GAC at least 90 days before a concentration** (Arts. 7, 11) | **10% of annual sales**, or SAR 10m, or 3× gains (Art. 19) | — |
| [Whistleblower, Witness, Expert and Victim Protection Law](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/6c421c5c-c137-442e-a854-b12200c46ffe/1), M/148 of 8/8/1445H | Authorities, courts and **employers** | Identity protection; bans adverse employment action against protected persons | Not read | — |
| Copyright Law 2026, M/169, in force **12 Aug 2026** ([UQN](https://www.uqn.gov.sa/details?p=28845)) | Everyone; platforms; employers | AI text-and-data-mining exception; notice-and-takedown safe harbour; click-wrap licences enforceable; employee works to the employer | SAR 1m / 1 yr, doubled for repeats ([Trowers](https://www.trowers.com/insights/2026/july/saudi-arabias-new-copyright-law); [Baker McKenzie](https://www.bakermckenzie.com/en/insight/publications/2026/07/saudi-arabia-new-copyright-law-modernises-ksa-ip-framework); **secondary-only**) | Not reported |

**Bribery has the sharpest business consequence.** Art. 8 deems staff of joint-stock companies and banks to be public officials. A gift to an employee of a listed company or a bank therefore likely falls in the 10-year tier, not the 5-year private tier (**inferred**; confirm with counsel). The Art. 19 contract bar turns a no-gifts policy into a commercial necessity for any business selling to government (**inferred**). Nazaha's own law is M/25 of 1446H ([BOE](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/a8ebff8e-412c-4f67-ac5f-b1ca008d18d9/1)).

The April 2026 AML amendment (M/223) removed non-profits from Arts. 15 and 18 and rewrote the confiscation and travel-ban articles. Whether the implementing regulations were reissued is unknown. Those regulations hold the DNFBP list and the supervisor for each category, and they were not fetched. SAFIU's site refused connections.

**For product builders, three rows matter most.**
- **Product Safety Law:** it reaches online and social-commerce sellers, and advertising an unsafe product is itself a violation.
- **Telecom Act 2022:** CST can block an offshore content platform that lacks authorisation.
- **Copyright Law 2026:** the safe harbour requires a rights-holder reporting mechanism and prompt removal ([Gowling](https://gowlingwlg.com/en/insights-resources/articles/2026/saudi-arabia-copyright-law-2026); **secondary-only**). A user-generated-content platform therefore needs a report form and a removal SLA (**inferred**). The law's AI exception covers lawfully acquired works copied as far as necessary; it is not a licence to scrape (**inferred**). Gowling's "settlement with SAIP up to SAR 2m" exceeds the SAR 1m maximum fine, so check it against the text.

**BOE lags unevenly, so its silence proves little.** On 24 Oct 2026 it still listed the 2003 Copyright Law (M/41) as in force ([BOE](https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/67d159e6-ee98-4efc-a2ee-a9a700f17083/1)), more than two months after its replacement took effect. Yet it already showed the April 2026 AML amendment. BOE showed none of the following in force:
- a general Consumer Protection Law (a search returned only the 2014 Consumer Protection Association organisation);
- an AI statute or the Global AI Hub Law (searches for «الذكاء» and «المركز العالمي» returned nothing);
- the ta'zir Penal Code;
- the Commercial Agencies amendments, which secondary sources describe as a draft.

The skill should treat each as a draft or unknown until Umm al-Qura or BOE shows it (**inferred**). The new Government Tenders and Procurement Law, in force about Jan 2027, is already owned by `sales-ecommerce.md`.

## The government directory: domains are the fastest evidence of a rename

Every domain was checked with curl from outside Saudi Arabia on 24 Oct 2026. Many Saudi sites geo-block foreign traffic or sit behind a WAF, so a failed connection means "unreachable from here", not "down".

| Body | Arabic (own site) | Domain | Platforms and notes |
|---|---|---|---|
| Ministry of Justice | وزارة العدل | moj.gov.sa | Najiz (najiz.sa), developers.najiz.sa, 1950 |
| Ministry of Foreign Affairs | وزارة الخارجية | mofa.gov.sa | Attestation and Apostille: ratification.mofa.gov.sa |
| Ministry of Interior | وزارة الداخلية | moi.gov.sa | Absher (absher.sa), Muqeem (muqeem.sa) |
| Ministry of Commerce | وزارة التجارة | **mc.gov.sa** | Saudi Business Center (business.sa); both unreachable from abroad |
| Ministry of Culture | وزارة الثقافة | **moc.gov.sa** | Bare "MoC" is ambiguous with Commerce |
| Ministry of Municipalities and Housing | وزارة البلديات والإسكان | momah.gov.sa | Balady, Sakani, Ejar; momrah/momra.gov.sa have no DNS |
| Ministry of Energy | وزارة الطاقة | **moenergy.gov.sa** | **energy.gov.sa is KA-CARE**, not the ministry |
| Ministry of Sport | وزارة الرياضة | mos.gov.sa (WAF) | sport.gov.sa has no DNS (domain **inferred**) |
| Communications, Space and Technology Commission | هيئة الاتصالات والفضاء والتقنية | cst.gov.sa | citc.gov.sa redirects here |
| Zakat, Tax and Customs Authority | هيئة الزكاة والضريبة والجمارك | zatca.gov.sa | gazt.gov.sa and customs.gov.sa have no DNS |
| Saudi Building Code Center | المركز السعودي لكود البناء | **sbc.gov.sa** | Not the Saudi Business Center (business.sa) |
| Board of Grievances | ديوان المظالم | bog.gov.sa | Administrative judiciary |
| Umm al-Qura gazette | جريدة أم القرى | uqn.gov.sa | Gazette of record |
| National single sign-on | — (English title only captured) | **iam.gov.sa** | "National Single Sign-On"; that it is Nafath's current home is **inferred**; **nafath.sa had no DNS** |

Sources: the ministries notes' curl log and site titles ([mofa.gov.sa](https://mofa.gov.sa/), [cst.gov.sa](https://cst.gov.sa/), [zatca.gov.sa](https://zatca.gov.sa/), [sbc.gov.sa](https://www.sbc.gov.sa/), [iam.gov.sa](https://www.iam.gov.sa), [bog.gov.sa](https://bog.gov.sa/)).

**Other regulators named in the compliance laws use these Arabic names on their own sites:**

| Regulator | Arabic name | Domain |
|---|---|---|
| SASO | «الهيئة السعودية للمواصفات والمقاييس والجودة» | saso.gov.sa |
| SAIP | «الهيئة السعودية للملكية الفكرية» | saip.gov.sa |
| Nazaha | «هيئة الرقابة ومكافحة الفساد» | nazaha.gov.sa |
| NCA | «الهيئة الوطنية للأمن السيبراني» | nca.gov.sa |
| DGA | «هيئة الحكومة الرقمية» | dga.gov.sa |
| GAMR | «الهيئة العامة لتنظيم الإعلام» | gmedia.gov.sa |

Four sites could not be confirmed live: GAC (gac.gov.sa), SAFIU (safiu.gov.sa), the Public Prosecution (pp.gov.sa) and the Consumer Protection Association (cpa.org.sa). SDAIA, SFDA and SAMA blocked automated fetching.

**One premise in the brief is wrong: MOMAH did not come from a 2025 merger.** The Ministry of Housing merged into MOMRA on **24 Jan 2021** ([Argaam](https://www.argaam.com/en/article/articledetail/id/1437954)), and the merged ministry was renamed the Ministry of Municipalities and Housing in **Jul 2024** ([Argaam](https://www.argaam.com/en/article/articledetail/id/1742111)). Both reports are **secondary-only**, and the decree number is unverified. The restructuring wave ran from 2019 to 2021:
- 2019: Industry split from Energy.
- Feb 2020: Investment, Tourism and Sport became ministries, upgraded from authorities.
- Jan 2021: Housing merged into MOMRA.
- Jun 2021: Transport was renamed Transport and Logistic Services.

Since then only officeholders have changed. Fahd Al-Saif became Investment minister on 12 Feb 2026 ([Wikipedia, MISA](https://en.wikipedia.org/wiki/Ministry_of_Investment_(Saudi_Arabia))). Prince Abdulaziz bin Salman added Industry and Mineral Resources to Energy on 11 Jul 2026 ([Wikipedia, MIM](https://en.wikipedia.org/wiki/Ministry_of_Industry_and_Mineral_Resources_(Saudi_Arabia))). Both are **secondary-only**. Names of officeholders belong in "verify on SPA" notes, never in fixed reference text.

**Some official-looking claims fail on inspection.**
- **The 199 call centre:** no fetched source confirms a "199 unified government call centre", and DGA's homepage does not mention one ([DGA](https://dga.gov.sa/en)). The skill must not state it.
- **Legacy domains:** chi.gov.sa is still live even though the Insurance Authority took over CHI's mandate. A live legacy domain does not prove a current mandate.
- **The DGA badge:** a visible DGA registration number linking to raqmi.dga.gov.sa is a good sign of an official platform (**inferred**).

On first mention, write the full Arabic name with the English name and the acronym. `dialects.md` already holds the honorifics «معالي» and «سعادة».

## Official documents: verify against the issuer's live record, not the paper

**Check a document with its issuer, not by reading it.** This is the most useful rule the skill can teach. The CR certificate no longer expires, so a PDF proves nothing about status. Banks check status through Wathq, an MC inquiry or the certificate's QR code ([SAMA Rulebook](https://rulebook.sama.gov.sa/en/node/10428); **verify**).

**Wathq sells self-serve API packages** across 24 APIs ([developer.wathq.sa](https://developer.wathq.sa/)). They include:
- Commercial Register and Company Contracts, from MC (the contracts cover articles of association, partners and managers' authorities);
- Judicial Powers of Attorney and Real Estate Deeds, from MoJ;
- National Address, from SPL;
- employee data, from GOSI;
- data on foreign-investing entities, from MISA.

**Powers of attorney (وكالة)** are issued, verified, registered and activated or deactivated («تعطيل») on Najiz, so a POA's validity is a live status at the moment of use (**inferred**; [ar.wikipedia, ناجز](https://ar.wikipedia.org/wiki/ناجز); **secondary-only**).

**Title deeds are split across two systems.** In announced real-estate areas, the **Real Estate Registry** (rer.sa) issues a «صك تسجيل الملكية» and a property sheet («الصحيفة العقارية»). It also offers its own ownership-document verification, and its registrars are licensed by the Real Estate General Authority ([rer.sa](https://www.rer.sa/)). Elsewhere, Najiz handles deed inquiry, transfer (إفراغ) and verification. Notarisation runs through MoJ, which lists 49 notarisation API products on the Najiz developer portal. The private licensed-notary programme is **unverified**.

**Saudi Arabia joined the Apostille Convention on 8 Apr 2022, and it entered into force on 7 Dec 2022.** The competent authority is the Minister of Foreign Affairs. The fee is SAR 30, with requests and verification through ratification.mofa.gov.sa ([HCCH status table](https://www.hcch.net/en/instruments/conventions/status-table/?cid=41); [HCCH authority page](https://www.hcch.net/en/states/authorities/details3/?aid=1173); **verify**). HCCH lists no e-Apostille. Bahrain and Oman are parties, but the **UAE, Qatar and Kuwait are not**, so documents moving between Saudi Arabia and those three still need the legalisation chain.

MOFA attestation (تصديق, SAR 30) has its own rules ([MOFA](https://ratification.mofa.gov.sa/)):
- The issuing body's authorised official must stamp and sign the document first. This gives the stamp-and-signature expectation in `operations.md` an official basis.
- Altered documents may be rejected.
- MOFA offers a separate request type for attesting an electronic POA.

**Certified translation is required in court** (Sharia Procedure Art. 23). It is also required for agency registration, where Arabic controls ([Vanzbon](https://www.vanzbonsa.com/en/saudi-arabia-trade-distribution-guide/); **secondary-only**). Which body licenses translation offices was not found.

Identity formats already live in `fields/identity.md` and `fields/business-and-money.md`: National ID and Iqama match `^[12]\d{9}$`, and the UNN starts with 7. The Absher digital ID dates from Mar 2021 ([Wikipedia, Absher](https://en.wikipedia.org/wiki/Absher_(application)); **secondary-only**). Whether it is legally equivalent to the card was not confirmed.

**A forged QR code can point anywhere.** Before trusting one, check that it opens a `.gov.sa` domain or a listed platform domain (**inferred**).

## Conclusion

The skill's legal risk lies less in knowing a fine than in **knowing which text is current**. Saudi law in 2026 moves through dated decrees that amend one another, commence 90 or 180 days later and reach the consolidated database unevenly. A static summary would go stale within a quarter, but one habit protects most outputs: cite the Arabic title, the instrument and its Hijri date, check the BOE status, and confirm on Umm al-Qura when BOE is silent or unreachable. The second lesson concerns **posture** rather than content. Law Practice Art. 1 reserves "consultations" to licensed lawyers, so the line between information and advice is a legal one, not a courtesy. And with non-expiring CRs, deactivatable POAs, RER deeds and Apostille verification, Saudi records now live in registries, so the skill should teach agents to *check status* rather than read documents.

## Re-check before relying on this

| Item | Date | Action |
|---|---|---|
| Enforcement Law M/237 commences; M/53 superseded | about **28 Oct 2026** (**inferred**) | Re-check BOE status after 28 Oct; update any "M/53" citation |
| Unregistered pre-commencement promissory notes and bills lose enforcement-instrument status | about **Oct 2027** (**inferred**) | Find the national e-platform name |
| BOE still lists Copyright Law M/41 as in force | observed 24 Oct 2026 | Cite UQN for M/169 until BOE updates; check the SAIP Implementing Regulation |
| AML amendment M/223 | 27/10/1447H (about Apr 2026) | Check whether the AML Implementing Regulations were reissued |
| SCCA Small Claims Appendix IV | in force 1 Aug 2026 | Fine as stated; re-check the SAR 200k cap yearly |
| Government Tenders and Procurement Law | about Jan 2027 | Owned by `sales-ecommerce.md` |
| CR Law grace periods (subsidiary CRs, compliance) | to about Apr 2030 | Owned by `operations.md` |
| nafath.sa no DNS; iam.gov.sa resolves; laws.boe.gov.sa intermittent | 24 Oct 2026, non-Saudi vantage point | Re-test from a Saudi IP before calling nafath.sa retired |
| Commercial Courts SAR 100k threshold; Law Practice Art. 37 "لا تقل عن" | — | Confirm against the gazette text |

## Gaps left because web search ran out

The search budget was exhausted after one or two queries in every thread, so the following are **unverified** and stay out of reference text until fetched:
- **Disputes and enforcement:** Commercial Courts procedure (pre-filing notice, small claims, appeal windows); Arbitration Law M/34; New York Convention terms and how foreign awards are enforced under the *new* Enforcement Law; Bankruptcy, Franchise and Commercial Papers details; the SAMA banking-disputes committee; Taradhi's scope.
- **Competition and trade:** GAC merger thresholds; trade-secret regulations; the SaudiNIC domain-dispute policy; trademark and patent penalties.
- **Compliance detail:** the AML DNFBP list and supervisors; sanctions screening (terrorism-financing law); MoC warranty and price-display rules; any Consumer Protection draft on Istitlaa; SDAIA AI-ethics and generative-AI guidance and the Global AI Hub draft; other NCA control sets; CST rules on which platforms need an authorisation.
- **Legal profession and texts:** the SBA 2025 executive regulations text; the Council of Senior Scholars instrument and the legal weight of fatwa; Istitlaa's legal basis; BOE's stated policy on its English translations.
- **Documents:** which body licenses translation offices; chamber attestation; the private licensed-notary programme; whether an Absher or Tawakkalna digital ID is legally equivalent to the card; POA and deed number formats; whether an Ejar lease is an executive instrument.
- **Directory:** decree numbers for the 2024 MOMAH rename and the 2026 appointments; whether any ministry was created in 2025–26; the 199 call centre.

## Proposal: changes to the skill

Follow the README conventions:
- each rule has one owner file, and other files point to it;
- new files use Defaults, Decision guide, Core knowledge, Check before delivering, and Sources (opening with where to verify);
- claims keep their `sources.md` labels.

**Relabelling rule:** the research notes tag several recommendations **product default**: the gift policy, routing "can I sell X" to SASO first, labelling AI content, and treating the Consumer Protection Law as a draft. None comes from a shipped Saudi product, so each becomes **inferred**. Normalise the notes' "verified" to **verify**. Capital markets, CRSD detail and the Companies Law go to the files proposed in the sibling report (`sectors/capital-markets.md`, `business/company-ownership.md`). The new files point there.

### New file: `references/compliance/legal-system.md`

It owns the legal foundations, contracts and disputes, and the compliance map.

1. **Defaults**
   - **Legal information, not legal advice.** Explain what a law says and cite it. Don't apply it as a conclusion on the user's facts, present the agent as a lawyer, or draft pleadings for filing on someone's behalf. Refer the user to a lawyer in the Najiz directory. Basis: Law Practice Code Art. 1 reserves "Sharia and statutory consultations", and Art. 37 penalises unlicensed practice (**verify**). The information/advice line itself is **inferred**.
   - Cite the Arabic title, English rendering, instrument number **with its Hijri date** (Gregorian), the article and the BOE URL. M/36 and M/38 each name two different laws.
   - Arabic controls. Say so when quoting an English translation.
   - "Is it in force?" takes four steps: the BOE status, the commencement article (publication + N days, **inferred**), the per-article amendment notes, and later decrees. If BOE is silent or unreachable, check Umm al-Qura.
   - A draft on Istitlaa, or a law absent from BOE and Umm al-Qura, is not law.
2. **Decision guide**
   - The court-routing table: personal status, labour, commercial (merchant disputes and contract claims above SAR 100k, **verify**), criminal, general, enforcement, Board of Grievances, CRSD, GSTC/Hiyad.
   - Arbitration or court: SCCA seated in Riyadh for Saudi assets and counterparties; an offshore seat for foreign assets (**inferred**).
   - Ask the user when: a dispute is live (refer to counsel); the counterparty is government (Board of Grievances, procurement law); the deal is above SAR 100k (writing, Evidence Law Art. 66 in `business-culture.md`).
3. **Core knowledge**
   - Hierarchy and the instrument ladder; precedent (Judiciary Law Arts. 13–14).
   - The legislative pipeline and Istitlaa.
   - Codification status: three codes in force; the ta'zir code **unverified**.
   - Enforcement Law M/237 and its transition rules (dated).
   - Courts and committees; Najiz and Taradhi.
   - The legal profession and foreign firms.
   - Where texts live, including BOE's TLS note.
   - The **CTL drafting table** from this report.
   - Commercial agency, in its 1962 draft-status framing.
   - SCCA rules and the model clause.
   - The **compliance map table** and the "not in force" list.
4. **Check before delivering**: the items tagged (LS) below.
5. **Sources**: the BOE URLs cited here; uqn.gov.sa; sadr.org; najiz.sa; the law-firm notes (IBA, Covington, Gibson Dunn, Clyde & Co, Baker McKenzie, Trowers, Gowling) marked secondary.

### New file: `references/core/government-directory.md`

It owns entity names, domains, platforms and renames. It leaves "which authority regulates X" to `sources.md`.
- **Defaults**: use the full Arabic name from the body's own site, then English and the acronym. Never use a bare "MoC". Officeholders are always "verify on SPA". A live legacy domain doesn't prove a mandate. A failed fetch from abroad isn't proof a site is down.
- **Core knowledge**:
  - the ministries table (all 24, Arabic name, domain, platforms);
  - the authorities table;
  - the rename log (citc→cst; gazt/customs→zatca; momra→momrah→momah 2021/2024; mcs→hrsd; SAGIA→MISA 2020; Transport→MOTLS 2021);
  - the **confusables** list: mc vs moc; energy.gov.sa = KA-CARE; sbc.gov.sa = Building Code; nafath.sa vs iam.gov.sa; chi.gov.sa still live;
  - the DGA registration badge (Raqmi) as a signal;
  - a "not confirmed" line for the 199 call centre.
- **Check before delivering**: the items tagged (GD).

### New file: `references/business/official-documents.md`

It owns documents, attestation, translation and verification.
- **Defaults**:
  - Verify against the issuer's live record (Wathq, Najiz, rer.sa, MOFA, the CR QR code), never against a PDF.
  - A POA is valid only if active at the time of use.
  - A QR code must open an official domain.
  - Documents bound for attestation carry the authorised signature and stamp, with no alterations.
  - Court and agency filings need a certified Arabic translation.
- **Decision guide**: an "Apostille or legalisation" table. Convention party: Apostille. UAE, Qatar or Kuwait: the chain through MOFA and the embassy. Saudi document going abroad: MOFA Apostille or attestation, at SAR 30 (**verify**).
- **Core knowledge**:
  - identity documents (pointing to `fields/identity.md`);
  - company documents: CR, UNN, articles via Wathq Company Contracts, and other certificates pointing to `operations.md`;
  - POAs; notarisation; deeds (RER vs Najiz); the Wathq API list;
  - Apostille facts; MOFA attestation;
  - certified translation, with the licensing body **unverified**;
  - the Electronic Transactions Law M/18 as the basis for e-records (metadata **verify**).
- **Check before delivering**: the items tagged (OD).

### Edits to existing files

- **`references/localization/digital-product-launch.md`**, Sources line 115: replace `Nafath: https://nafath.sa` with `Nafath (National Single Sign-On): https://www.iam.gov.sa (iam.gov.sa as Nafath's current domain is **inferred** from its "National Single Sign-On" title; nafath.sa had no DNS from a non-Saudi vantage point on 24 Oct 2026; re-check from a Saudi IP)`.
- **`references/core/sources.md`**:
  - Under **Blocked sources**, add: "laws.boe.gov.sa failed TLS verification or connection from abroad in Oct 2026. Use uqn.gov.sa for the gazette text, or the authority's own Arabic PDF, and don't disable certificate checks. BOE can lag: the Copyright Law 2026 was still shown as M/41 in Oct 2026."
  - In the authority table, add rows for anti-corruption (Nazaha), AML (SAFIU, sector supervisors), product safety (SASO), IP (SAIP), competition (GAC), courts and notarisation (MoJ/Najiz, Board of Grievances), and attestation and Apostille (MOFA). Add a line pointing to `government-directory.md` for names and domains.
  - In Sources, append "(intermittently unreachable, Oct 2026)" to the BOE link.
- **`references/core/tools.md`**:
  - Add a row: "Laws in force, amendments | BOE `laws.boe.gov.sa` (TLS issues); Umm al-Qura `uqn.gov.sa` | Web | `../compliance/legal-system.md`".
  - Add a row: "Lawyer directory, POA and deed verification | Najiz `najiz.sa`; developers.najiz.sa | Web; API by agreement | `../business/official-documents.md`".
  - Point the Wathq row's owner to `../business/official-documents.md` and add "Company Contracts, Judicial POAs, Real Estate Deeds".
  - Change the Nafath row's owner text to mention `iam.gov.sa`.
- **`references/business/operations.md`**:
  - Line 80: add "(documents and verification: `official-documents.md`; domains: `../core/government-directory.md`)" after Najiz.
  - Default 7: add "disputes and contract law: `../compliance/legal-system.md`".
- **`references/business/business-culture.md`**:
  - Contracts bullet (line 71): keep the Evidence Law text it owns, and add "CTL drafting rules (no interest, LD limits, caps, hardship), SCCA and courts: `../compliance/legal-system.md`".
  - Line 25: change "(anti-bribery law)" to "(Anti-Bribery Law, which also covers private-sector bribery; `../compliance/legal-system.md`)".
  - The cybercrime bullet (line 92) stays as owner of the online-content rule.
- **`references/business/sales-ecommerce.md`**, line 80 (Commercial Agencies): add "still the 1962 law; amendments are a draft (secondary-only); detail in `../compliance/legal-system.md`". Line 91: point to the same file.
- **`references/business/sales-ecommerce.md`**, Sources line 164: after the BOE E-Commerce Law link, add "(BOE intermittently unreachable from abroad, Oct 2026; fall back to the Umm al-Qura text or MoC's Arabic PDF)".
- **Decree-number collisions in existing files:** in `references/compliance/data-protection.md` (PDPL row, line 33) write "Royal Decree M/19 of 1443H (2021); amended by M/148 of 1444H (2023)" and mark the Hijri years **verify**, because no fetched source in this research gave the full dates. In `references/business/operations.md` (Decision guide, company setup) write the Investment Law as "Royal Decree م/19 (2024–25, **verify** the Hijri date)". Both also point to the citation rule in `legal-system.md`.
- **`references/compliance/data-protection.md`**, Sources: add a pointer to `legal-system.md` for the Telecom Act's authorisation of offshore platforms and for the Anti-Cyber Crime Law.
- **`references/compliance/tax-einvoicing.md`**: add one line saying that zakat, tax and customs disputes go to GSTC via Hiyad (gstc.gov.sa, **verify**).
- **`references/language/poetry.md`**: no change. It owns the copyright term. `legal-system.md` points to it and adds the BOE lag.
- **README**: add the three files to the Files table (`references/core/`, `references/business/`, `references/compliance/`) and add "Legal system & documents" to "What it covers".
- **CHANGELOG**: add a 2026-10-24 entry.

### `SKILL.md`

- **Description**, appended before "and Ramadan…": "Saudi law, contracts, courts and Najiz; ministries and government domains; official documents (POAs, deeds, attestation, Apostille)". Keep it in one sentence.
- **Routing rows**:

| Task | Read |
|---|---|
| Saudi law: sources, courts, Najiz, contracts (CTL), arbitration, bribery, AML, product safety, cyber, competition, copyright | `references/compliance/legal-system.md` |
| Ministry or authority names, domains, platforms, renames | `references/core/government-directory.md` |
| Official documents: IDs, CR, POAs, deeds, notarisation, attestation, Apostille, translation, QR/Wathq verification | `references/business/official-documents.md` |

- **Rule 7**: append "Legal questions get information with citations, not advice (`references/compliance/legal-system.md`)".

### New checklist items

- (SKILL.md, LS) Legal content is information, not advice. No conclusion is applied to the user's facts, the agent is not presented as a lawyer, and the user is referred to a Najiz-registered lawyer (Law Practice Code Arts. 1 and 37, **verify**; boundary **inferred**).
- (LS) Every law is cited with its Arabic title, instrument number **and Hijri date**, article, and BOE or UQN link. Its in-force status was checked, and any computed commencement date is marked **inferred**.
- (LS) Enforcement questions cite M/237 (from about 28 Oct 2026), not M/53, except under the transition carve-outs.
- (LS) B2B drafts contain no interest clause, keep liquidated damages to non-money obligations, carve fraud and gross error out of any cap, include no hardship waiver and no shortened limitation period, and make Arabic control.
- (LS) The Consumer Protection Law, the AI law, the ta'zir code and the Commercial Agencies amendments are called drafts or unknown unless UQN or BOE shows them.
- (LS) Gifts and hospitality to officials and to counterparties' staff are excluded. Staff of joint-stock companies and banks count as officials (**inferred**).
- (GD) Entities are named in full Arabic with the acronym; "MoC" is disambiguated; no 199 call centre is stated; officeholders are marked verify.
- (OD, SKILL.md) Documents are verified against the issuer's live record (Wathq, Najiz, rer.sa, MOFA, the CR QR code), and the QR target domain is checked.
- (OD) The cross-border route is named (Apostille or legalisation chain), with UAE, Qatar and Kuwait on the chain. A certified Arabic translation is planned for court or registration use.
