# Company ownership and equity in Saudi Arabia (unlisted companies and startups), as of 24 Oct 2026

Scope: unlisted LLCs, JSCs and Simplified JSCs; startup and employee equity; family, foreign and government ownership. This is not legal advice. It deliberately skips material already in `references/business/operations.md`: entity overview, the MISA registration switch (Feb 2025), the CR Law basics (no expiry, annual confirmation, a 7-prefixed Unified Number), Monsha'at, Kafalah, the SVC fund-of-funds and the audit exemption. For the zakat vs CIT split, point to `references/compliance/tax-einvoicing.md`.

**Labels.** **verify** means confirmed in primary text, but check before relying on it. **unverified** means one weak source. **secondary-only** means law firms, press or vendors. **inferred** means my reasoning. **de facto** means practice without a rule. **product default** means a suggested software default.
**Layers:** [Statute] = Companies Law (CL) text; [Reg] = Implementing Regulations / ministerial rules; [MoC practice]; [Market practice].

**Primary text used.** I used an English translation of the Companies Law, Royal Decree M/132 of 1/12/1443H (30 Jun 2022), and grepped the full text. The copy came from gccbdi.org ([PDF](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)). An official Bureau of Experts translation is hosted by MISA ([PDF](https://misa.gov.sa/app/uploads/2025/07/Companies-Law.pdf)); it returned HTML to curl in Oct 2026. The Arabic text governs. Article numbers below are from that English text.

---

## 1. Companies Law: entity types, how ownership is held, capital and shareholder numbers

### Takeaway
Ownership units differ by entity, and software should model them separately:
- **LLC:** "equity stakes" (حصص). Ownership passes on registration in the commercial register.
- **JSC and Simplified JSC (SJSC):** "shares" (أسهم). Ownership passes on entry in the company's shareholders' register.

Only the JSC has a minimum capital (SAR 500k). The LLC, the JSC and the SJSC can each have a single owner. In force 19 Jan 2023. Existing companies had until about 19 Jan 2025 to conform.

### Cited Findings
- **Legal basis and dates.** The CL was approved by Royal Decree M/132 and Council of Ministers Resolution 678 of 29/11/1443H [Statute]. It was published in Umm al-Qura on 23/12/1443H and took effect on 26/6/1444H = **19 Jan 2023**. **verify**: [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf); [MoC notice, Jan 2023](https://mc.gov.sa/en/mediacenter/News/Pages/04-01-23-01.aspx)
- **Transition deadline.** Decree clause Third: companies existing at entry into force must "adjust their affairs … not later than [two years] starting from the date of its entry into force". That puts the deadline at about **19 Jan 2025** (**inferred** from the 19 Jan 2023 start). MoC and the CMA may set which provisions take effect earlier or later [Statute; **verify**]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
  - Conflict: Lexology counts from 30 Dec 2022, which gives a deadline of 30 Dec 2024 (**secondary-only**): [Lexology](https://www.lexology.com/library/detail.aspx?g=558dcad8-f526-43dc-8495-ca4ec0e25782)
- **How ownership passes (Art. 25)** [Statute; **verify**]:
  - Equity stakes in general partnerships, limited partnerships and LLCs pass "based on registration with the commercial register", effective against the company and third parties only from that date.
  - Shares of an **unlisted JSC and of an SJSC** "shall be traded by being recorded in the shareholders' register referred to in Article [112]", effective only from that entry.
  - Listed JSC shares trade under the Capital Market Law.
  - [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **JSC minimum capital (Art. 59).** At least **SAR 500,000**, with at least one quarter paid up at incorporation [Statute; **verify**]. Cash shares are at least 25% paid on issue, with the balance within 5 years (Art. 105 per Nova Legal, **secondary-only**). [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf); [Nova Legal](https://novalegal.sa/en/blog/amending-share-capital-joint-stock-company-treasury-shares-saudi-arabia)
- **SJSC capital (Art. 139).**
  - The articles set issued and paid-up capital and may provide for authorised capital.
  - "The minimum capital requirement applicable to the joint stock company shall not apply to the simple joint stock company" [Statute; **verify**].
  - The LLC has no statutory minimum either (**secondary-only**): [corpsec](https://corpsec.io/jurisdiction/saudi-arabia/guides/company-types)
- **Single-owner companies** [Statute; **verify**]:
  - One-person JSC: the owner holds the general assembly's powers, and written decisions go in a special register (Art. 98).
  - One-person SJSC: the owner's liability is limited to the capital allocated, and decisions are written and recorded (Art. 150).
  - LLC: "established by one or more natural or legal persons" (Art. 156). In a one-person LLC the owner holds the manager, board and assembly powers (Art. 157).
  - [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **SJSC governance (Art. 138).**
  - Shareholders replace the ordinary and extraordinary general assemblies.
  - The president, manager or board exercises the JSC board's powers.
  - Gaps are filled by JSC rules, except the excluded articles: 61, 63, 67–71, 74–88, 90–94, 95/1, 96–98, 100, 101, 111/2, 111 and 122, as listed in the CL text [Statute; **verify**].
  - Two oddities: the list names both "111/2" and "111", which looks like a translation glitch. Nova Legal instead gives the exclusions as 61, 63 and 77–101. Check the Arabic text before relying on either.
  - Art. 140 makes the articles state the number, classes and nominal value of shares and the rights of each class, plus the "assignment of shares" rules and the quorums.
  - Art. 145(4): the articles list which matters need unanimity.
  - Art. 146: shareholders with ≥10% of voting shares can call a meeting, on 5 days' notice.
  - [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf) (exclusion list and Arts. 140–146); [Nova Legal SJSC guide](https://novalegal.sa/en/blog/internal-governance-startups-saudi-arabia) (governance commentary)
- **SJSC incorporation e-service.** MoC lists "Incorporation of a simplified joint stock company" as an e-service [MoC practice]: [MoC](https://mc.gov.sa/en/eservices/Pages/ServiceDetails.aspx?sID=94)
- **Foreign-owned JSCs.** Secondary sources say MISA generally expects SAR 500k capital for a foreign-owned JSC (**unverified**, vendor source; consistent with Art. 59 anyway): [ProPartner](https://www.propartnergroup.com/locations/saudi-arabia/joint-stock-company-in-ksa/)

### Inferences
- For a cap-table data model:
  - Use `unit_type = stake (LLC) | share (JSC/SJSC)`.
  - Store the transfer effective date as the date of CR registration (LLC) or of register entry (JSC/SJSC), not the signing date.
  - LLC stakes have no "classes" in the CL (the LLC part has no Art. 108 equivalent), so preferred-style economics in an LLC sit in the MoA or a side agreement (**inferred**).
- A grep of the 2022 English text for a 50-partner LLC cap (the 2015 law had one) found none. The cap appears to have been removed (**inferred**; **verify** in the Arabic text).
- The 2015-era "single-person closed JSC needs SAR 5M" figures still circulating online are outdated; do not reuse them (**inferred** from Art. 59/98).

### Gaps
- I could not fetch the Implementing Regulations for listed or unlisted companies from mc.gov.sa. Regulation article numbers come via Nova Legal (**secondary-only**).
- I did not confirm whether MoC still applies a minimum-capital practice to LLCs with foreign owners (the MISA side).

---

## 2. Share classes, conversions, treasury shares, buybacks

### Takeaway
JSCs and SJSCs may issue ordinary, preferred and redeemable shares, with classes defined in the articles. Rules that touch a class need a special assembly of affected holders as well as the EGM. A conversion *into* redeemable shares needs unanimity. Buybacks and pledges of own shares need an enabling clause in the articles. Treasury shares do not vote and are capped at 10% of the class (regulation).

### Cited Findings
- **Art. 108** [Statute; **verify**]:
  - Shares are "ordinary shares, preferred shares and redeemable shares".
  - The articles may create "different classes of share types and confer certain rights or privileges or impose certain restrictions upon certain classes".
  - Same class means equal rights.
  - The Regulations set the controls.
- **Art. 109, conversion** [Statute; **verify**]:
  - Allowed if the articles provide for it, with EGM approval.
  - No EGM is needed where the issue resolution provides for automatic conversion on conditions or after a time. That makes conversion triggers of the preferred-to-ordinary type at IPO lawful in a JSC.
  - Converting ordinary or preferred shares into redeemable shares needs "the unanimous consent of all shareholders".
- **Art. 110** [Statute; **verify**]:
  - Varying class rights, or issuing shares that affect another class, needs approval by a Special General Assembly of the affected holders and by the EGM.
  - New shares ranking ahead of existing preferred or redeemable shares need the affected holders' special assembly.
  - This is the statutory basis for class-consent and anti-layering protections.
- **Regulation limits (Bylaw Art. 51** per Nova Legal, **secondary-only**):
  - Preferred or redeemable shares need the articles to permit them, fully paid issued capital, and a special meeting of affected holders.
  - Preferred and redeemable together are capped at **50% of capital**.
  - They must be fully paid on subscription.
  - [Nova Legal](https://novalegal.sa/en/blog/amending-share-capital-joint-stock-company-treasury-shares-saudi-arabia)
- **Voting on preferred shares.** Market commentary says holders of preferred or redeemable shares typically cannot vote those shares, so investors also hold ordinary shares. The class rules are "largely untested" (**secondary-only**; the Chambers JV 2025 guide is no longer online, so this is from a search-index snippet): [Chambers JV 2025](https://practiceguides.chambers.com/practice-guides/joint-ventures-2025/saudi-arabia)
- **Art. 114, purchase and pledge of own shares** [Statute; **verify**]: "The Company may buy or pledge its own shares if its Articles of Association so provide, but the shares purchased … shall have no vote".
- **Buyback and treasury rules (Bylaw Arts. 34–45** per Nova Legal, **secondary-only**):
  - Ordinary or preferred shares may be bought back, to reduce capital or to hold ordinary shares as treasury shares.
  - Treasury shares are capped at **10% of the class** at any time.
  - The shares must be fully paid.
  - The treasury debit balance may not exceed retained earnings.
  - An EGM resolution sets the maximum number and the purposes, with execution within **12 months**.
  - Repurchased preferred shares are cancelled.
  - The EGM may set a holding period.
  - The board may resell; on a cash resale, existing holders have pro-rata priority.
  - Encumbering own shares must secure a company debt and needs board and GA approval.
  - [Nova Legal](https://novalegal.sa/en/blog/amending-share-capital-joint-stock-company-treasury-shares-saudi-arabia)
- **Unlisted buybacks (Art. 137)**: the purchase price is "fair value" for unlisted JSCs [Statute; **verify**]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **LLC equivalent (Art. 180).** The company may buy or pledge its own equity stakes if the MoA provides; purchased stakes have no vote [Statute; **verify**]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **No issue below par (Art. 106); share premium.** The premium goes to a separate account that cannot be paid out as cash dividends (Bylaw Art. 33; **secondary-only**): [Nova Legal](https://novalegal.sa/en/blog/amending-share-capital-joint-stock-company-treasury-shares-saudi-arabia)
- **Convertibles (Art. 117).** A JSC may issue convertible debt instruments or sukuk on an EGM resolution setting the maximum number of conversion shares. The board then issues the shares on conversion without a new EGM [Statute; **verify**]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)

### Inferences
- Shares carry a nominal value; there are no no-par shares in the text. Cap-table tools need a nominal value and a premium per issue, and must reject issue prices below nominal (**inferred** from Arts. 106 and 127(3)).
- Product default: flag any cap table where preferred plus redeemable exceeds 50% of capital (a regulation limit; **verify** whether it binds SJSCs, since Art. 138 imports JSC rules "in line with its nature").

### Gaps
- **Whose regulations?** Nova Legal's "Bylaw" articles may come from the CMA's Implementing Regulation for listed JSCs rather than MoC's regulation for unlisted companies. Those are Art. 33 (premium), Art. 34 (10% treasury cap), Art. 51 (50% preferred/redeemable cap) and Art. 59 (15-day subscription). That decides whether the caps bind unlisted JSC and SJSC cap tables. Check the qanoniah "Companies Law and its Executive Regulations" text (https://qanoniah.com/en/File/OdQZR8eXlkLdyJy7Y0JMbAV5y) or mc.gov.sa.
- Whether the 50% cap and the 10% treasury cap apply to SJSCs is not confirmed. VC rounds with large preferred classes would collide with a 50% cap; ask Saudi counsel.
- I found no official model articles of association for an SJSC with share classes.

---

## 3. Pre-emption, drag/tag, transfer restrictions, shareholder agreements, pledges

### Takeaway
- **LLC:** statutory 30-day right of first refusal on transfers to non-partners (Art. 178). The MoA may lengthen it or change the valuation.
- **JSC/SJSC:** statutory pre-emption on cash capital increases (Arts. 128–131), not on transfers.
- **Drag/tag:** statutory for JSCs (Art. 113) and LLCs (Art. 181), but adding them needs 90% approval.
- **SJSC:** lock-ups of up to 10 years, consent clauses and compulsory transfer at fair value (Arts. 151–152). Adding them needs unanimity (Art. 154).
- Shareholder and family agreements are recognised (Art. 11), but cannot override the law or the articles.

### Cited Findings
- **LLC transfer (Art. 178)** [Statute; **verify**]:
  - Partners can transfer among themselves on the MoA's conditions.
  - For a transfer to a non-partner, the selling partner notifies the others through the manager with the buyer's name and terms. Any partner may "redeem" (buy) the stake, or the company may buy it, within **30 days** of notice of the agreed price, pro rata among partners. Accredited appraisers fix fair value if the parties disagree.
  - Once the period lapses, the stake can go to the third party.
  - The MoA may set other notice procedures, valuation methods or a longer period.
  - The right does not apply to inheritance, bequest or a court judgment.
  - [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **Drag and tag in JSCs (Art. 113)** [Statute; **verify**]:
  - The articles may give majority holders the right to compel minority holders to accept a bona fide offer for all shares on the same terms (drag).
  - They may give minority holders the right to compel majority holders to secure the sale of the minority's shares on the same terms (tag).
  - Inserting either needs prior approval of holders of **≥90% of voting shares**. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **Drag and tag in LLCs (Art. 181).** The same, with **≥90% of capital** approving the MoA provision [Statute; **verify**]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **JSC transfer restrictions (Art. 111(2))** [Statute; **verify**]:
  - The articles may restrict share trading, including a right to request redemption, "provided that … the same would not impose a complete prohibition on such trading".
  - Art. 111(2) is excluded for SJSCs (Art. 138), so an SJSC may go further (**inferred**).
- **SJSC lock-up, consent and compulsory transfer (Arts. 151–154)** [Statute; **verify**]:
  - Art. 151: the articles may (a) prohibit disposal for up to **10 years** from issue, extendable by unanimous consent, and (b) require company or shareholder approval before a disposal. A disposal that breaches either is "null and void".
  - Art. 152: the articles may set conditions under which a shareholder "may be compelled to assign his shares", at fair value unless the articles say otherwise. Non-financial rights may be suspended until the transfer.
  - Art. 153: arbitration or ADR for shareholder disputes.
  - Art. 154: putting Arts. 151–153 provisions into the articles, or amending them, needs **unanimous** shareholder consent.
- **Pre-emption on cash increases in a JSC (Arts. 128–131)** [Statute], with regulation details (**secondary-only**):
  - Holders on the register on the EGM date have pro-rata rights.
  - The EGM may suspend them or extend them to non-shareholders if the articles allow (Art. 129).
  - Rights can be sold or waived (Art. 130).
  - The subscription period is at least **15 days** (Bylaw Art. 59).
  - No pre-emption applies to shares allotted to employees (Art. 127(2)).
  - [Nova Legal](https://novalegal.sa/en/blog/amending-share-capital-joint-stock-company-treasury-shares-saudi-arabia)
- **Shareholder agreements and the family charter (Art. 11)** [Statute; **verify**]:
  - Founders, partners or shareholders may, at incorporation or later, enter into an agreement regulating their relationship with each other or with the company, "including the mechanism for the engagement of legal heirs".
  - They may also enter into a Family Charter.
  - Para 2 reads: "The family agreement or charter shall be binding, include anything that goes against the provisions of the Law, Memorandum or Articles". That is a garbled translation; secondary sources read it as "binding provided it does not contradict" the law or the articles. [CMS](https://cms.law/en/are/legal-updates/the-legal-framework-for-sustainable-family-businesses-in-the-kingdom) (**secondary-only**)
- **Pledges** [Statute; **verify**]:
  - JSC (Art. 114(2)): shares may be pledged. The pledgee receives profits and exercises share rights unless the pledge agreement says otherwise, but "may neither attend the General Assembly … nor vote".
  - LLC (Art. 180(2)): stakes may be pledged, and the pledgee may receive profits unless agreed otherwise.
  - How to perfect a pledge: Art. 25 makes register entry decisive for transfers. Recording pledges in the shareholders' register for JSCs, and with the CR or Movables Security Registry for LLCs, is **inferred**; the Commercial Pledge Law registry is not researched here.
- **Old LLC practice.** Under the 2015 law, a third-party LLC sale needed all partners to waive pre-emption, a partners' resolution, and an amended MoA before a notary or MoC (**secondary-only**, pre-2022): [Legal500](https://www.legal500.com/intelligence/saudi-arabia/corporate-commercial-law/structuring-mergers-&-acquisition-transactions-in-the-kingdom-of-saudi-arabia)
- **Pre-emption between partners.** Under the old law it was unclear whether pre-emption applied to transfers between partners. The 2022 Art. 178(1) now lets inter-partner transfers follow the MoA conditions (**inferred**): [Clifford Chance 2015](https://www.ashcliffordchance.com/content/dam/cliffordchance/briefings/2015/12/saudi-arabia-new-companies-law.pdf)

### Inferences
- **Market practice** (**de facto, inferred**): put the investor-protective terms (drag, tag, lock-up, leaver and compulsory transfer, ROFR, class consents) in the **articles** as well as the SHA. Only provisions in the articles are statutorily enforceable against the company and void non-compliant transfers (Art. 151). The SHA is enforceable as a contract between its parties (Art. 11).
- **Approval thresholds when drafting:** 90% for drag/tag in a JSC or LLC; unanimity for SJSC lock-up and compulsory transfer, so put these in at incorporation or a new round while consent is easy.
- **Leaver and vesting** in an SJSC can rest on Art. 152 (compulsory transfer at fair value or an articles-defined price). That is the closest statutory anchor for reverse vesting (**inferred**).

### Gaps
- No Saudi court or arbitration decisions were found on enforcing drag, tag or SHA clauses against the articles.
- The Commercial Pledge Law and Movables Security Registry mechanics for share pledges were not researched.

---

## 4. Registers, beneficial ownership, transfer registration, Commercial Register Law

### Takeaway
- **Unlisted JSC and SJSC:** the company keeps a shareholders' register in KSA and files the register data, and any change, with the CR office within 15 days (Art. 112). Edaa offers an optional register service for closed JSCs.
- **LLC:** transfers take effect only on CR registration.
- **UBO:** MoC's standalone UBO Rules took effect on **3 Apr 2025**. Whether an earlier 2023 regulation already required UBO data is unconfirmed. They use a 25% or control test, need annual confirmation and 15-day change notices, and carry fines of up to SAR 500k.

### Cited Findings
- **Art. 112** [Statute; **verify**]:
  - Every JSC unlisted on the market keeps a register of shareholders' names, nationalities, data, residence, professions, number of shares, share registration numbers and amounts paid.
  - A third party may keep it, but it must be kept **in the Kingdom**.
  - The company gives the CR office the register data, and every amendment, within **15 days** of registration or amendment.
  - It applies to SJSCs through Art. 25(2) and 138. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **Share certificates.** Paper or electronic share certificates are contemplated (Art. 115(4), on reissuing a certificate after a forfeiture sale) [Statute; **verify**]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **MoC e-service for shareholders.** Shareholders of non-listed JSCs and SJSCs can view their holdings and the total shareholder count in the register, free [MoC practice; **verify**]: [MoC e-service sID=150](https://mc.gov.sa/en/eservices/Pages/ServiceDetails.aspx?sID=150)
- **Edaa (Securities Depository Center) unlisted-issuer services.** Edaa offers closed JSCs and private funds registration services that mirror the listed ones: holdings and transfers, e-voting, general assemblies, ISINs, dividends and corporate actions. The fee is about SAR 30,000 (Basic) or SAR 50,000 (Premium) a year (as indexed Oct 2026; **secondary-only** via the search index; **verify** on Edaa). The service is optional, not mandatory (**inferred**). [Edaa](https://fi.saudiexchange.sa/wps/portal/edaa/services/unlistedissuersservices?locale=en)
- **UBO Rules (Ultimate Beneficial Owner Rules)** (**secondary-only**, consistent across several firms; the official MoC text was not fetched):
  - Issued by the Minister of Commerce under CL Art. 274, effective **3 Apr 2025** (the same day as the new CR Law).
  - **UBO test:** a natural person who (a) holds ≥**25%** of capital directly or indirectly, (b) controls ≥25% of votes, (c) can appoint or remove the majority of the board, the manager or the chair, (d) can otherwise influence operations or decisions, or (e) represents a legal person meeting these tests. If no one qualifies, the manager, board member or chair is deemed the UBO.
  - **Scope:** all companies registered in KSA except listed JSCs, companies wholly owned directly or indirectly by the state, companies in liquidation under the Bankruptcy Law, and companies exempted by ministerial decision. Exempt companies submit proof.
  - **Timing:** at incorporation; annual confirmation **within the 30 days before the registration anniversary**; changes within **15 days**.
  - **Register:** the company keeps a UBO register **in the Kingdom**.
  - **Data fields:** name, national ID or passport, residential address, contact details, and the criterion met.
  - **Penalty:** up to **SAR 500,000**.
  - Sources: [Greenberg Traurig, Mar 2025](https://www.gtlaw.com/en/insights/2025/3/ksa-introduces-new-ultimate-beneficial-ownership-rules); [Gibson Dunn](https://www.gibsondunn.com/publication-of-ultimate-beneficial-ownership-rules-in-saudi-arabia/?pdf=display); [Arab News](https://www.arabnews.com/business/saudi-arabia-tightens-corporate-ownership-rules-to-boost-transparency-2591456)
  - Conflict: one source ties the annual confirmation to CR renewal (now obsolete, since CRs no longer expire), and one describes the SAR 500k as applying to repeat violations: [Mondaq](https://www.mondaq.com/saudiarabia/contracts-and-commercial-law/1853716/saudi-arabia-companies-must-file-ubo-disclosure-annually)
- **CL general penalty.** The CL's penalty article provides fines of up to SAR 500,000 for listed violations [Statute; **verify** which items apply to register and UBO failures]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **Commercial Register Law.** Royal Decree M/83, published 4 Oct 2024, in force **3 Apr 2025**. It replaced the 1995 law, abolished CR expiry (annual confirmation instead), and made the Unified National Number (prefix 7) the sole identifier (**verify**): [Al Tamimi](https://tamimi.com/news/new-commercial-registration-and-trade-name-laws-take-effect-in-2025); [SAMA circular](https://rulebook.sama.gov.sa/en/node/10428)
  - Claim of a five-year transition for existing businesses (**unverified**, single source): [Arab News](https://www.arabnews.com/node/2595553/)

### Inferences
- **Registry software checklist** (**inferred**):
  - Store the shareholders' register in KSA, with the Art. 112 fields.
  - Generate the 15-day CR filing on every register change.
  - Keep a separate UBO register at 25%: compute indirect holdings through holding chains, plus control flags.
  - Keep a UBO change log with 15-day deadlines and an annual confirmation reminder 30 days before the CR anniversary.
  - Key entities on the 700-prefixed Unified Number.
- **Transfer registration.** An LLC transfer means an amended MoA plus a CR update through MoC/SBC; the transfer is not effective until that registration. For a JSC or SJSC, the board or registrar enters the transfer in the company register, then files the data with the CR office within 15 days (**inferred** from Arts. 25 and 112). No e-service walkthrough was fetched.

### Gaps
- The official MoC UBO Rules text (Arabic) and the exact decision number were not retrieved.
- Whether the 2023 implementing regulations or MoC practice required UBO data before the April 2025 rules is unconfirmed.
- The current MoC/SBC e-service names for "amend LLC MoA for transfer of stakes" were not confirmed.

---

## 5. Startup equity: SJSC, SAFEs and notes, SVC/VCPEA documents, ESOP, tax, MISA, flips, crowdfunding

### Takeaway
The SJSC is the onshore VC vehicle. It has no minimum capital, articles-driven governance, share classes, lock-ups and compulsory transfer, which supports vesting and leaver clauses.
- **Employee equity:** statute provides JSC and SJSC allotments of new shares to employees outside pre-emption (Art. 127(2)), plus treasury shares (regulation).
- **SAFEs and notes:** no Saudi statute or official model; interest-bearing notes raise riba issues; Saudi angel networks use Sharia-adapted notes (the OQAL Note).
- **Model documents:** I found no SVC model document set; the VC & PE Association (VCPEA) publishes a term sheet template.
- **Tax on ESOPs:** no Saudi personal income tax on employment income, but ESOP-specific ZATCA guidance was not found.
- **Market:** Saudi VC was $1.72bn in 2025 and $219m in H1 2026 (MAGNiTT).

### Cited Findings
- **Employee allotments (Art. 127(2))** [Statute; **verify**]:
  - The EGM "may, in all cases, allot the shares issued when the capital … is increased to the employees of the Company and its subsidiaries … Shareholders may not exercise the rights issue when the Company is issuing shares allotted to employees."
  - The Competent Authority may set controls.
  - Bylaw Art. 57 confirms no pre-emption (**secondary-only**). Treasury shares, at up to 10% of the class, are the other route (Section 2).
  - [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf); [Nova Legal](https://novalegal.sa/en/blog/amending-share-capital-joint-stock-company-treasury-shares-saudi-arabia)
- **ESOPs in SJSC articles.** Practitioners say the SJSC articles let founders structure ESOPs and co-founder vesting "within Saudi law rather than contractual workarounds" (**secondary-only**): [Siddiqui](https://lawyersiddiqui.com/en/insights/new-saudi-companies-law-founders-investors)
- **SAFEs and convertible notes:**
  - No Saudi law, MoC or CMA instrument defining SAFEs or KISS was found.
  - OQAL (a Saudi angel network) launched the **OQAL Note** in Nov 2021. It is a Sharia-compliant convertible instrument modelled on KISS and SAFE and adapted to Saudi law, with a Qard Hassan (interest-free) variant (**secondary-only**): [Wamda](https://www.wamda.com/2021/11/oqal-launches-shariah-compliant-oqal-note-fund-early-stage-startups); [OQAL](https://oqal.org/en/our-services-and-program/oqal-note/)
  - Interest accrual on conventional notes conflicts with Sharia (riba) and needs restructuring (**secondary-only**): [Gulf Capital Brief](https://gulfcapitalbrief.substack.com/p/what-sharia-compliance-actually-means)
  - Statute: convertible *debt instruments or sukuk* in a JSC need an EGM resolution setting the maximum conversion shares (Art. 117), and the board issues the shares on conversion.
- **Model documents.** I found no SVC (svc.com.sa) model legal documents. The Saudi Venture Capital and Private Equity Association (VCPEA) offers a free term sheet template, prepared with a law firm (**secondary-only**; template not inspected): [VCPEA](https://vcpea.org.sa/en/newsletter/understanding-term-sheets-during-fundraising/)
  - SVC is a subsidiary of the SME Bank under the National Development Fund, established 2018: [Fundz](https://app.fundz.net/agreements/saudi-venture-capital-svc-contract-649579) (**secondary-only**)
- **Tax and zakat on ESOPs:**
  - Saudi Arabia has no personal income tax on wages (**secondary-only**): [RemotePass](https://www.remotepass.com/country/saudi-arabia/taxes)
  - Withholding tax of 5–20% applies to certain payments to non-residents, including dividends (**secondary-only**): [Motaded](https://motaded.com.sa/blog/tax-system-saudi-arabia-wht-vat-cit-guide)
  - Corporate side, the zakat vs CIT split by ownership: see `references/compliance/tax-einvoicing.md`.
  - No ZATCA guidance was found on share-based payment deductibility, or on how an employee shareholding changes a company's zakat/CIT split (gap).
- **MISA and foreign founders.**
  - The Investment Law (in force 2025) replaced the foreign investment licence with investor registration (already in operations.md).
  - MISA's **Entrepreneur licence** (the startup route) is granted to entities with VC backing or endorsement by approved bodies (**secondary-only**). Monsha'at reported **550 foreign startups** licensed by mid-2025, up 118% on mid-2024 (**secondary-only**). [Middle East Briefing](https://www.middleeastbriefing.com/news/types-of-business-licenses-in-saudi-arabia-2025/); [Sharikat Mubasher](https://sharikatmubasher.com/media-hub/experts-thoughts/14257?lang=en)
- **Holding structures (offshore vs onshore):**
  - A vendor source says BVI or Cayman holdcos often sit above Saudi LLCs (**unverified**, marketing): [Sovera](https://soveraglobal.com/company-formation-saudi-arabia/)
  - I found **no reliable source** on ADGM, DIFC or Cayman flip or "reverse flip" trends for Saudi startups (gap).
- **VC market data (MAGNiTT)** (**secondary-only**):
  - **2025:** Saudi-HQ startups raised about **$1.72bn across 257 deals** (+145% by value YoY), first in MENA for the third year: [Arab News](https://www.arabnews.com/node/2651440/amp)
  - **H1 2025:** $860m across 114 deals: [Arab News](https://arab.news/pxw5m)
  - **H1 2026:** **$219m across 72 deals**, −74% YoY by value and −41% by deals. No $100M+ rounds. KSA-based investors supplied 74% of funding. Fintech took 67% of funding. KSA's share of MENA funding was 16%; MENA total was $1.35bn. [MAGNiTT H1 2026](https://www.magnitt.com/research/KSA-Venture-Capital-The-H1-2026-Review-51048); [Sharikat Mubasher](https://sharikatmubasher.com/media-hub/news/21570124/saudi-arabia-lands-72-vc-deals-in-h1-26-claiming-34-of-menas-total)
- **Crowdfunding:**
  - **Equity crowdfunding:** the CMA framework lets capital market institutions (originally via the FinTech ExPermit) obtain a securities-crowdfunding licence (**secondary-only**): [TradeArabia](https://www.tradearabia.com/News/298272/Saudi-Arabia-approves-crowdfunding-via-capital-market-institutions-)
  - **Debt crowdfunding (CMA, Sep 2025):** crowdfunding of debt instruments and sukuk moved into the "arranging" licence, out of the experimental phase that began in Q2 2021. The amendments touched the Rules on the Offer of Securities, the SPE Rules and the CMI Regulations. FinTech Lab permit holders may operate until their permits expire, then apply. [CMA news](https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3862.aspx); [SPA](https://www.spa.gov.sa/N2393257) (**verify**)
  - **Offer Rules limits** (version 11/2025): SAR 25,000 per retail client per offering. For offers under SAR 10m: 50 offerees (excluding institutional and qualified clients) and SAR 200,000 per offeree. Retail clients cannot subscribe to shares of non-Saudi issuers. These look like the general private or limited-offer exemptions in the Offer Rules, not crowdfunding-specific caps; whether they apply to crowdfunding offers is unconfirmed (**secondary-only**, via the search summary of the CMA PDF; **verify**): [CMA Offer Rules 11/2025](https://cma.gov.sa/en/RulesRegulations/Regulations/Documents/Rules_on_the_offer_of_securities_and_continuing_obligations_11_2025_EN.pdf)
  - **May 2026 draft:** a SAR 2m minimum capital for securities crowdfunding that holds client money (a proposal, not in force): [Arab News](https://www.arabnews.com/node/2644122/amp)
  - **SAMA-regulated debt-based crowdfunding** (lending platforms, separate from the CMA): not researched in detail (gap).

### Inferences
- **Recommended onshore startup stack** (**inferred**, market practice):
  - An SJSC with ordinary shares plus a preferred class (watch the possible 50% cap).
  - In the articles: lock-up (Art. 151), leaver and compulsory transfer (Art. 152), arbitration (Art. 153), drag and tag (Art. 113 via 138), and class-consent rights (Art. 110).
  - ESOP through EGM-approved employee allotments (Art. 127(2)) or a treasury pool, with vesting enforced contractually plus Art. 152 compulsory transfer.
  - Use a Sharia-adapted SAFE or note, or a priced round.
  - Unanimity for Art. 151–152 clauses means adding them after a cap table spreads out is hard.
- An LLC has no share classes or employee-allotment article, so there is no ESOP route. An employee needs to become a registered partner, which means an MoA amendment and a CR update (**inferred**).
- Treat "options" carefully. The CL has no concept of share options or warrants over unissued shares other than convertible debt or sukuk. An ESOP "option" is in practice a contractual promise to allot or transfer at exercise, which needs an EGM or shareholder resolution then (**inferred**).

### Gaps
- No official ZATCA position on ESOPs.
- No official SVC model documents.
- The current MISA list of activities closed to foreign ownership (the negative list) was not fetched.
- No data on the share of Saudi startups with offshore holdcos.
- The CMA equity-crowdfunding investor limits and the list of licensed platforms in 2026 were not confirmed.

---

## 6. Family businesses, succession, inheritance, waqf

### Takeaway
Family firms dominate: about 538k establishments, or 63% of all establishments, in 2022 per SPA. The CL (Art. 11) recognises binding family charters. Shares pass by Sharia inheritance (faraid), and contracts cannot override it. LLC pre-emption does not apply to inheritance transfers.

### Cited Findings
- **Family Charter (Art. 11(1)(B)).** It may regulate "the family's ownership in the company and its governance, management, business policy, family employment policy, distribution of dividends, disposition of equity stake or shares, dispute settlement mechanism". Art. 11(1)(A) covers agreements on "the mechanism for the engagement of legal heirs, whether in person or through a company" [Statute; **verify**]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)
- **Prevalence.** SPA (via Arab News, 2022) said the new law enhances the sustainability of "more than 538,000 family establishments, constituting 63 percent" of establishments (**secondary-only**; establishments, not GDP): [Arab News](https://arabnews.com/node/2119721/)
  - A KSU thesis says about 90% of businesses are family-run (**secondary-only**, older): [KSU](https://faculty.ksu.edu.sa/sites/default/files/saudi_family_businesses_upon_founders_death.pdf)
- **National Center for Family Business (NCFB):** a non-profit founded 2019. It cooperated with MoC on drafting the CL and trains family-dispute mediators with the MoJ (**secondary-only**): [Argaam](https://www.argaam.com/en/article/articledetail/id/1704270)
  - INSEAD: up to 59% lack a succession plan and about 75% have no family charter (**secondary-only**): [INSEAD](https://knowledge.insead.edu/family-business/saudi-arabia-tackles-succession-decades)
- **Inheritance:**
  - The LLC right of redemption does not apply to transfers by inheritance or bequest (Art. 178(4)) [Statute; **verify**].
  - Shares form part of the estate under faraid; buy-sell clauses do not override it; wills are limited to one-third absent the heirs' consent; the Personal Status Law (M/73, 2022) codifies this; estates go through court inheritance deeds and Najiz (**secondary-only**): [Batic](https://baticfirm.com/estate-distribution-saudi-arabia-faraid-law-guide/); [Sadany Khalifa](https://sadanykhalifa.com/en/single-blog/Inheritance%20Lawyer%20in%20Saudi%20Arabia)
- **Waqf companies.** A company whose shares are all waqf; a few waqf shares do not make it a waqf company; any corporate form is possible (**secondary-only**, academic): [SESRIC journal](https://journal.sesric.org/Article/Detail/ART20120803)
- **Offshore succession structures.** Saudi families use offshore trusts and holdcos for Sharia-aligned succession (**secondary-only**, Jersey promotional): [Jersey Finance](https://www.jerseyfinance.com/insights/corporate-asset-restructuring-for-sharia-compliant-succession-planning/)

### Inferences
- Cap-table and registry software should support:
  - Transfer by inheritance (court deed reference, heirs' fractional faraid shares, frozen status pending the deed).
  - Fractional holdings in an LLC, where heirs must appoint one representative. CL Art. 174 [Statute; **verify**]: LLC capital is divided into "equity stakes of equal value", each "indivisible and non-negotiable". Where a stake is held by several persons, the company may suspend its rights until they choose "the sole holder of the stake vis-à-vis the company". After a set time limit, the company may sell the stake for their account, offering it first to the partners.

### Gaps
- No official GAA (General Authority for Awqaf) rules on waqf shareholdings were fetched.
- The NCFB "Family Business Charter" template was not found online.

---

## 7. Ownership by nationality; government ownership

### Takeaway
- Nationality changes the tax treatment (zakat on the Saudi/GCC share, 20% CIT on the foreign share; see the tax reference) and triggers the MISA registration and negative-list checks.
- Saudization (Nitaqat) governs the workforce, not ownership (**inferred**; no source ties Nitaqat to shareholding).
- On government ownership, the 2021 Private Sector Participation (Privatization) Law governs asset sales.
- UBO rules exempt companies wholly state-owned.

### Cited Findings
- **Zakat vs CIT.** Zakat at 2.5% on the Saudi/GCC-owned share; 20% income tax on the non-GCC share; mixed companies pay both (**secondary-only**; authoritative detail in `references/compliance/tax-einvoicing.md`): [saudibusinesssetup](https://saudibusinesssetup.com/saudi-arabia-corporate-tax-2026-guide/)
- **Foreign ownership levels.** Foreign entities can hold 100% in most sectors subject to licence conditions, as of 11 Apr 2025 (**secondary-only**): [Middle East Briefing](https://www.middleeastbriefing.com/news/types-of-business-licenses-in-saudi-arabia-2025/)
- **Private Sector Participation (Privatization) Law:** Council of Ministers Resolution 436 and Royal Decree M/63 (March 2021), in force July 2021, covering PPPs and asset sales. The National Center for Privatization runs the programme (Vision 2030 VRP, approved April 2018) (**secondary-only**): [Global Compliance News](https://www.globalcompliancenews.com/2021/06/11/saudi-arabia-new-privatisation-law-17052021/); [Norton Rose Fulbright](https://nortonrosefulbright.com/en/knowledge/publications/0cb2c59a/the-new-saudi-arabian-private-sector-participation-law-top-ten-considerations)
- **UBO exemption** for companies wholly owned, directly or indirectly, by the state (**secondary-only**): [GT](https://www.gtlaw.com/en/insights/2025/3/ksa-introduces-new-ultimate-beneficial-ownership-rules)
- **Rules reserved to regulators.** The CL does not prejudice SAMA's or the CMA's powers (decree clause Second), so banks, insurers and listed companies follow sector rules on ownership changes [Statute; **verify**]. [CL text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf)

### Inferences
- For a shareholder register, store nationality per holder. It is a statutory field (Art. 112) and drives the zakat/CIT split and MISA obligations.
- When a non-GCC investor buys into a Saudi-owned company, the company newly needs MISA registration and CIT on the foreign share (**inferred**).

### Gaps
- **Golden shares:** I found no source on golden or special shares held by the government in Saudi companies, and no statutory "golden share" mechanism in the CL.
- **PIF:** no reliable sourced data on the PIF portfolio-company count or ownership patterns (searches returned nothing usable); research separately.
- **GCC nationals:** whether they are treated as Saudi for all ownership purposes (sole establishments yes, per operations.md) was not re-verified.
