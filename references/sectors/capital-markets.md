# Sector: Capital markets (KSA)

The Saudi Exchange, foreign access, Saudis investing abroad, and investment content and apps. Initial reference dated 24 Oct 2026; selected claims checked 25 Oct 2026 (see Sources). Orientation, not investment, tax, legal or religious advice. CMA licence types, robo-advice, crowdfunding: `fintech.md`. Tax on shares: `../compliance/tax-einvoicing.md`. Unlisted equity and cap tables: `../business/company-ownership.md`. Property: `real-estate.md`.

## Defaults

- Say "Saudi Exchange" for the market and "Saudi Tadawul Group" for the listed holding company (symbol 1111). "Tadawul" is the everyday name for both (inferred).
- **The QFI regime is gone.** Since 1 Feb 2026 any foreigner, resident or not, may buy listed securities directly through a CMA-licensed Saudi broker (CMA Board Resolution 1-2-2026, verify). Do not ask users for "QFI status" or describe swaps as the only route.
- **The caps still stand.** A non-resident foreigner stays below 10% of an issuer, and all foreigners together at or below 49%. Foreign strategic investors are outside both caps (verify). The CMA's Arabic Rules PDF, rechecked 25 Oct 2026, retains both limits in Art. 6. No adopted change was found; do not describe the reported 2026 review as an adopted relaxation.
- Describe trading routes as "through a CMA-licensed capital market institution" (inferred). Call a firm "CMA-licensed" only when the CMA register shows it on the day.
- **Without a CMA licence, investment content stays general education.** No paid or security-specific buy or sell calls, no model portfolios, no affiliate links to unlicensed brokers, no forex, CFD or crypto promotion (enforcement in CMA_N_4001, verify; the scope is inferred).
- A Sharia label names the screen and the date it was run. Zakat tools offer both the trading and the investment method (inferred).
- Never present IPO oversubscription as a sign of quality (inferred).

## Decision guide

Foreign eligibility, from Art. 6 of the amended Rules for Foreign Investment in Securities (verify):

| Investor | 10% single cap | 49% aggregate cap | Route |
|---|---|---|---|
| Saudi and GCC nationals; GCC legal entities meeting the CMA's GCC conditions (majority owned by GCC nationals or GCC governments, with GCC nationality; Rules for Foreign Investment in Securities, Art. 2, verify) | no | no | Any CMA-licensed broker |
| Foreign residents (Iqama holders) | no | yes | Any CMA-licensed broker |
| Non-resident foreigners, individual or institutional | yes | yes | CMA-licensed broker, direct since 1 Feb 2026 |
| Foreign strategic investors (FSIs) | no | no | 2-year minimum hold, aim of improving the company |

Model eligibility from nationality group (Saudi, GCC, other) and residency (KSA, GCC, non-resident). Legal eligibility does not mean a broker will accept the client, so check onboarding separately (inferred).

Routes abroad for a Saudi resident:

| Route | Status | Note |
|---|---|---|
| International desk of a CMA-licensed Saudi broker | Licensed | Al Rajhi Capital, Derayah Global, Sahm, SNB Capital (secondary-only) |
| Tadawul-listed feeder ETF | Licensed | Albilad CSOP MSCI Hong Kong China ETF (9410), Albilad Gold ETF (9405) (secondary-only) |
| Foreign fund sold through a CMA-licensed distributor | Licensed | Check the distributor, not only the fund |
| Robo-advisor | Licensed for Managing Investments | Framework of 5 Mar 2026: `fintech.md` |
| Foreign app (eToro, Interactive Brokers, Baraka, Saxo) | Licensed elsewhere; no CMA licence found | The user loses CMA protection (inferred). Interactive Brokers reaches Saudi stocks through SNB Capital, which is not a CMA licence in its own name |

**Ask the user when** nationality and residency are unknown, it is unclear whether the product executes trades, advises or only educates, or the content is paid or sponsored.

## Core knowledge

### Structure
- Saudi Tadawul Group owns the Saudi Exchange, Muqassa (clearing house and central counterparty), Edaa (depository) and Wamid (technology and data) (unverified).
- The Exchange runs the Main Market (index: TASI), Nomu (the parallel market for smaller companies, open only to qualified investors as defined in the CMA Glossary) and a derivatives market. Derivatives opened in Aug 2020 with MT30 index futures (secondary-only). Single-stock options on Aramco, Al Rajhi, stc and SABIC followed in 2023 (unverified).
- Securities carry four-digit symbols. Global data vendors append ".SR", as in 2250.SR (secondary-only).
- Size (all secondary-only): market capitalisation about SAR 8.8tn at end-2025. TASI fell about 12.8% in 2025 to close at 10,491, and value traded fell 30% to SAR 1.30tn (Argaam, 1 Jan 2026). The intraday all-time high of 20,967, set on 25 Feb 2006, still stands. Quote dated figures, not folklore about 2006.
- Investors (all unverified): about 7.16m individuals held 14.57m portfolios at end-2025. Saudi retail held about SAR 164.7bn of a SAR 9.64tn market on 23 Oct 2025, and foreigners about 4.7% of market capitalisation at end-2025. "Retail drives volume" is inferred; no official split of traded value was found.

### Trading mechanics
All figures in this table: **verify** (Saudi Exchange notice, 9 Feb 2026).

| Market | Before continuous trading | Continuous | After the close |
|---|---|---|---|
| Main Market and Nomu equities | Opening auction 09:30–10:00 | 10:00–15:00 | Closing auction 15:00–15:10; trade-at-last 15:10–15:20; post-trade 15:20–16:00 |
| ETFs, sukuk and bonds | none | 10:00–15:00 | Post-trade 15:00–16:00 |
| Derivatives | Pre-open 09:00–09:30 | 09:30–15:30 | Post-trade 15:30–16:00 |

- Ramadan 2025 and 2026 kept normal hours, so do not assume a Ramadan timetable (inferred). Holiday closures come from each notice; Eid al-Fitr 2026 closed the market from after 16 Mar to 24 Mar. Use Asia/Riyadh time (`../core/calendar-time.md`).
- The closing-auction price is the official close (inferred).
- Price limits: Main Market ±10% a day, new listings ±30% for their first three days; Nomu ±30% a day (verify). A ±10% move from the reference price triggers a 5-minute volatility auction (secondary-only).
- Commission is capped at 0.155% of trade value per side: 0.105% to the broker, 0.05% to the CMA and the Exchange. It is a ceiling, in place since Jul 2016, with no minimum ticket (verify). Derayah advertises commission-free trading (unverified).
- Settlement is T+2, two business days after the trade (CMA FAQ, verify). Check derivatives and special transactions separately.
- Tick sizes since 29 Jun 2025, per an Exchange factsheet that returned 403 on re-check (Main Market and Nomu equities, not debt instruments; verify): below SAR 25, SAR 0.01; SAR 25–49.98, 0.02; SAR 50–99.95, 0.05; SAR 100–249.90, 0.10; SAR 250–499.80, 0.20; SAR 500 and above, 0.50.
- Live quotes need a Saudi Exchange market-data distribution licence and per-user fees (unverified). Whether a delayed-only display needs one is not stated; tell builders to ask the Exchange.

### IPOs
- 2024 and 2025 each had about 13–15 Main Market IPOs and 24–28 Nomu offerings (secondary-only). 2025 totals conflict across sources; leave them unresolved.
- By 30 Sep 2026 only three companies had listed in 2026, raising $144m. Bloomberg data showed 4 of 17 Main Market listings since 2025 trading above issue price (Fortune, 30 Sep 2026, secondary-only). Retail tranches were still oversubscribed (unverified).
- CMA_N_4123 (consultation 22 Sep–22 Oct 2026, now closed) proposes an underwriting agreement before book-building, underwriting of the whole offering from the start of book-building, funded and binding subscription bids, and at least one year of financial forecasts backed by adviser due diligence. Its 2 Nov 2026 application date applies only if the project is adopted; no adoption notice was found by 26 Oct 2026 (verify).
- Retail mechanics follow precedent: institutional bookbuilding sets the price, retail subscribes for two or three days, each subscriber gets a fixed minimum and the rest pro rata, refunds within about a week (secondary-only). The prospectus governs eligibility and allocation.

### Foreign access and ownership caps
- Resolution 1-2-2026 (16/07/1447H, 5 Jan 2026) took effect on 1 Feb 2026. Art. 5 of the amended Rules: foreign natural and legal persons, "whether residing or not, may invest in all listed securities, debt instruments and units of investment funds" (verify). It ended the swap framework (CMA_N_3974, verify).
- The July 2025 step (GCC-resident foreigners, CMA_N_3837) is superseded. Copy written before 2026 that says "only QFIs or swaps" is out of date (inferred).
- A company's actual limit is the lowest of the CMA cap, its bylaws and any sector rule (inferred). Read it from the Exchange's Foreign Ownership report, not from the 49% default. Bahri appeared there at 0% (secondary-only).
- Listed companies and funds holding Makkah or Madinah property other than their headquarters must have no FSI and keep non-Saudi ownership at or below 49% (CMA controls, Jan 2026, secondary-only).
- A holder reaching 5% notifies the Exchange by the end of the third trading day (secondary-only).
- Buying listed shares needs no MISA registration. A foreign stake in an unlisted company does (`../business/operations.md`).
- Show non-resident dividends net of the 5% withholding, and flag off-market and pre-IPO holdings for a tax adviser (inferred). Withholding and capital-gains rules: `../compliance/tax-einvoicing.md`.

### Investing abroad
- Nobody may carry on securities business "in or for a person in" the Kingdom without a CMA licence. Unlicensed firms may not collect funds, and contracts with them are void (CMA warning, verify). A communication available online to people in KSA counts as made there (secondary-only).
- Reverse inquiry needs client-initiated contact with no marketing in KSA, a client with SAR 10m net assets (institution) or SAR 50m (individual), and securities not issued in KSA (secondary-only). Ordinary retail users fall outside it.
- No CMA licence was found for eToro, Interactive Brokers, Baraka or Saxo. The register (243 entries on 24 Oct 2026) was checked by first page and name search, not by every subsidiary, so this is not proof that no related entity is licensed. Baraka names its operator as baraka Financial Limited, DFSA licence F006586 (DIFC), and eToro lists foreign regulators (vendor pages); neither is CMA authorisation. No penalty on an investor using them was found. The exposure falls on the firm and its promoters (inferred).
- CMA draft on dealing in foreign markets (CMA_N_4127, published 27 Sep 2026, verify): comments close 27 Oct 2026, and 1 Nov 2026 is the intended application date after final approval, not a date already in force. It proposes a suitability check before the foreign-market service starts (not repeated per trade unless circumstances change materially), at least 50% margin on foreign margin trades, and no margin on highly leveraged instruments or on companies whose accumulated losses exceed half their capital. Pinsent Masons adds a 25% maintenance margin, a margin ban on leveraged ETFs and commodity- and volatility-linked products, and consent before firms profit from client assets or orders (secondary-only). Treat all of it as a draft; no final adoption notice was found by 26 Oct 2026.
- Robo-advisors held SAR 6.41bn across 534,571 portfolios at end-2025 (secondary-only). Licensing: `fintech.md`.
- The riyal has been pegged at 3.75 to the dollar since 1986 (verify). Separate the trading currency from the underlying exposure: a USD-traded fund can still hold non-USD assets, and the Hong Kong dollar is itself linked to the USD within a band. State spreads, conversion costs and residual peg risk rather than calling any currency risk-free (inferred). No SAMA rule on outward transfers for investment was found.
- US tax: there is no US–Saudi income tax treaty (IRS list, reviewed 3 Jan 2026, verify). A W-8BEN therefore still leaves 30% withholding on US dividends (inferred). A non-resident's estate must file Form 706-NA when US assets exceed $60,000 at death (verify). The Tax Information Exchange Agreement of 14 Apr 2026 covers information only (secondary-only).
- Crypto: the 12 Aug 2018 interagency committee warning (CMA, SAMA, Interior, Media, Commerce), rechecked on CMA's site 25 Oct 2026, says virtual currencies are "not regulated" and no parties or individuals are licensed for these practices (verify). Describe crypto as not regulated or licensed in KSA, not as "illegal" or "approved". No 2026 licensing regime was found.
- Flows through licensed local firms (all secondary-only): US equities traded SAR 216bn in Q3 2025, about SAR 254bn in Q4 2025 and SAR 241.9bn in Q1 2026. The US took about 28% of all trading by Saudi investors in Q1 2026, and client assets in foreign securities were SAR 36.5bn. Direct accounts at foreign brokers are not counted (de facto).

### Sharia screening and purification
- Secondary-only: no single official Sharia screen exists for Saudi stocks. Broker Shariah boards publish their own lists with purification ratios.
- AAOIFI-style screens cap interest-bearing debt at 30% of market cap and impermissible income at 5% of revenue. Index providers (Dow Jones, S&P, MSCI, FTSE) use about 33%, often against total assets. A stock can pass one and fail another (secondary-only).
- Purification = impermissible-income share × dividends received. Present it as one methodology, not a ruling (inferred).

### Zakat on shares (individuals)
- ZATCA treats individuals' zakat as voluntary; its Zakaty app covers stocks and funds (ZATCA, 26 Mar 2024, verify).
- Rulings relayed from the Permanent Committee and Ibn Uthaymeen: shares held for trading are zakatable at 2.5% of market value each lunar year; for shares held as investments, zakat falls on their income (secondary-only; the alifta.gov.sa text was not read).
- For non-Saudi speculative traders, sources conflict on zakat versus income tax (unverified).
- A zakat tool asks whether the shares are held for trading or investment, shows both methods with sources, and refers the user to Zakaty or a scholar (inferred). Company zakat: `../compliance/tax-einvoicing.md`.

### Investment content, finfluencers and apps
- Saudi Arabia has no finfluencer licence; the CMA enforces the general licensing rule. On 16 Mar 2026 it announced a final SAR 250,000 fine on an individual who sold paid stock advice on Telegram and advertised it on X in 2023–24, under Capital Market Law Art. 31 and Securities Business Regulations Arts. 5 and 17 (CMA_N_4001, verify). Clients may sue to recover fees.
- Earlier tip-sellers on WhatsApp and Twitter were fined SAR 50,000–60,000 (CMA_N_1797), and price-pumping on social media is pursued as manipulation under Art. 49 (CMA_N_2142); both verify.
- The CMA says it bans the advertising and sponsorship of forex promoters (unverified).
- The UAE registers finfluencers; Saudi Arabia does not (UAE SCA, verify, UAE only). Creator ad licensing (Mawthooq): `../business/marketing.md`.
- An app that executes or routes trades, advises or runs portfolios needs a CMA licence or a licensed partner (inferred).
- Arabic disclaimer pattern (inferred; the CMA prescribes no wording):
  «هذا المحتوى لأغراض تعليمية فقط ولا يُعدّ توصية أو استشارة استثمارية. تحقّق من ترخيص أي جهة لدى هيئة السوق المالية قبل التعامل معها.» [verify]
  Where a licensed firm is involved, name it and its CMA licence number. **A disclaimer does not cure an activity that needs a licence**; the Telegram case turned on paid advice.

### Re-check before relying on this (initial list 24 Oct 2026; selected checks 25 Oct 2026)

| Item | Why | Where |
|---|---|---|
| 49% aggregate and 10% single caps | Art. 6 still has both in the CMA Arabic PDF (25 Oct 2026); no adopted change found | cma.gov.sa decisions and Rules PDF; Exchange Foreign Ownership report |
| CMA_N_4127 foreign-markets draft | Comments close 27 Oct 2026; 1 Nov 2026 only after final approval | cma.gov.sa; Istitlaa |
| CMA_N_4123 IPO proposals | Consultation closed 22 Oct 2026; 2 Nov 2026 only if adopted | cma.gov.sa |
| 5% overseas cap for money-market funds | Reported by Reuters 24 Sep 2026; not seen in CMA text | cma.gov.sa consultations |
| Commodities and metals market licence | Application window closes 31 Oct 2026 | CMA_N_4086 |
| Capital-gains exemption for non-residents on Exchange trades | The CMA FAQ says exempt; ZATCA sources reportedly narrower (`../compliance/tax-einvoicing.md`) | ZATCA |
| Zakat on non-Saudi speculative traders | Sources conflict | ZATCA Zakat Implementing Regulations |
| CMA status of eToro, IBKR, Baraka, Saxo, Wahed | Register searched by name only; subsidiaries not checked | CMA licensed-entities register |
| Nomu access for non-resident retail | Non-resident individuals are eligible investors, but Nomu still requires qualified-investor status | CMA Glossary; broker onboarding |

MISA's negative list and the Investment Law date: `../business/operations.md`. Unlisted share-class caps and UBO text: `../business/company-ownership.md`.

## Check before delivering

- [ ] No "QFI" requirement or swap-only access after 1 Feb 2026; the 10% and 49% caps carry verify, and the 2026 review is not described as adopted.
- [ ] Eligibility modelled from nationality group plus residency; FSIs handled separately; broker onboarding checked apart from legal eligibility; a company's foreign limit read from the Foreign Ownership report, not assumed to be 49%.
- [ ] Trading hours, price limits and the 0.155% cap match the current Exchange notice; no Ramadan session change assumed; live quotes only under a market-data licence.
- [ ] No foreign broker or app called "CMA-licensed" without a same-day register check.
- [ ] CMA_N_4127 and CMA_N_4123 checked for final adoption; neither presented as in force without it.
- [ ] Nomu offered only to qualified investors.
- [ ] US holdings mention 30% dividend withholding and US estate tax above $60,000 where relevant; crypto described as not regulated or licensed in KSA.
- [ ] Sharia labels name the screen and date; purification shown; zakat tools offer both methods.
- [ ] Unlicensed content is general education only, with the Arabic disclaimer; oversubscription not presented as quality.

## Sources

Verify on cma.gov.sa (news, rules, licensed-entities register; consultations on Istitlaa), saudiexchange.sa (market notices, Foreign Ownership report), ZATCA and the IRS. saudiexchange.sa returned 403 to the fetcher on 24 Oct 2026; the CMA Forex page and FAQ 206 failed. Research record: `research/reports/Saudi stocks and company ownership.md`.

- CMA Rules for Foreign Investment in Securities (Arabic, checked 25 Oct 2026): https://cma.gov.sa/RulesRegulations/Regulations/Documents/Rules_for_Foreign_Investment_in_Securities_ar.pdf ; English translation: https://cma.gov.sa/en/RulesRegulations/Regulations/Documents/Rules_for_Foreign_Investment_in_Securities_en.pdf
- CMA foreign investment and investor categories: https://cma.gov.sa/en/Market/QFI/Pages/default.aspx ; CMA FAQs (T+2, capital gains): https://cma.gov.sa/en/RulesRegulations/FAQ/Pages/FAQs.aspx ; licensed institutions register: https://cma.gov.sa/en/Market/AuthorisedPersons/Pages/default.aspx ; IPO proposals: https://cma.gov.sa/MediaCenter/NEWS/Pages/CMA_N_4123.aspx
- Saudi Exchange international investor information (49%): https://fi.saudiexchange.sa/wps/portal/international/general-information?locale=en ; tick-size factsheet: https://www.saudiexchange.sa/wps/wcm/connect/c75e713e-1c80-4afb-ac7b-e208eada4f80/W250120%2B-%2BSTG%2B-%2Bfactsheet%2Bdesign%2B-%2BEN%2B-%2BV5.pdf?CACHE=NONE&ContentCache=NONE&MOD=AJPERES ; members directory: https://www.saudiexchange.sa/wps/portal/saudiexchange/trading/participants-directory/members-directory?locale=uk
- Vendor disclosures: IBKR and SNB Capital https://www.interactivebrokers.com/en/general/about/mediaRelations/10-21-24.php ; Baraka https://www.akhbaraka.com/ ; eToro https://www.etoro.com/customer-service/regulation-license/
- CMA news: QFI abolition https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3974.aspx ; GCC residents (2025) https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3837.aspx ; Telegram fine https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_4001.aspx ; foreign-markets draft (Arabic, checked 25 Oct 2026) https://cma.gov.sa/MediaCenter/NEWS/Pages/CMA_N_4127.aspx ; commodities licence https://cma.gov.sa/MediaCenter/NEWS/Pages/CMA_N_4086.aspx ; tip-sellers https://cma.org.sa/en/Market/NEWS/Pages/CMA_N_1797.aspx ; manipulation https://cma.gov.sa/en/Market/NEWS/Pages/CMA_N_2142.aspx
- CMA commission cap: https://cma.gov.sa/en/MediaCenter/PR/Pages/SaleCommissions.aspx ; unlicensed firms: https://cma.gov.sa/MediaCenter/PR/Pages/CMA-Warns-Unauthorized-APs.aspx ; virtual currencies (2018): https://cma.gov.sa/en/MediaCenter/PR/Pages/Virtual_Currencies.aspx ; forex (unreachable): https://cma.org.sa:443/en/MediaCenter/Pages/Forex.aspx
- Saudi Exchange: Ramadan 2026 notice https://www.saudiexchange.sa/wps/wcm/connect/tadawul_en/sa-tadawul/sa-pricesandindeces/sa-news/sa-marketnews/ct-marketnews-2026feb09ramadan ; market overview https://www.saudiexchange.sa/wps/portal/saudiexchange/rules-guidance/capital-market-overview ; Nomu limits https://www.saudiexchange.sa/wps/wcm/connect/tadawul_en/sa-tadawul/sa-pricesandindeces/sa-news/sa-marketnews/ct-marketnews-17-09-2025 ; Foreign Ownership report https://www.saudiexchange.sa/wps/portal/saudiexchange/newsandreports/reports-publications/foreign-ownership?locale=en ; market data https://www.saudiexchange.sa/wps/portal/saudiexchange/trading/market-services/market-information-services/market-data?locale=en
- IRS treaty list: https://www.irs.gov/businesses/international-businesses/united-states-income-tax-treaties-a-to-z ; estate tax: https://www.irs.gov/individuals/international-taxpayers/some-nonresidents-with-us-assets-must-file-estate-tax-returns
- ZATCA Zakaty: https://zatca.gov.sa/en/MediaCenter/News/Pages/news-1219.aspx ; ZATCA FAQ: https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/default.aspx
- SAMA peg paper: https://www.sama.gov.sa/en-US/EconomicResearch/WorkingPapers/Saudi%20Arabia%E2%80%99s%20Exchange%20Rate%20Policy%20Its%20Impact%20on%20Historical%20Economic%20Performance.pdf
- UAE SCA finfluencer list: https://www.uaecma.gov.ae/en/open-data/list-of-authorized-finfluencers
- Secondary-only: Argaam (https://www.argaam.com/en/article/articledetail/id/1869729 ; /1869916 ; /1883267 ; /1885560 ; /1755135 ; /1861140 ; /1538966 ; /1517295); Fortune, 30 Sep 2026 (https://fortune.com/2026/09/30/from-ipo-boom-to-standoff-saudi-arabias-capital-markets-ambitions-meet-reluctant-investor-base/); Arab News (https://www.arabnews.com/node/2631575/amp ; https://www.arabnews.com/node/2646760/amp); Bloomberg Government (https://news.bgov.com/capital-markets/saudi-investors-ramped-up-us-stock-trading-as-home-market-fell); Pinsent Masons (https://www.pinsentmasons.com/out-law/news/saudi-capital-market-authority-consults-on-how-firms-serve-saudi-clients-abroad); Baker McKenzie cross-border guide; Gibson Dunn (https://www.gibsondunn.com/saudi-cma-liberalizes-foreign-investment-access-and-regulates-real-estate-ownership-by-listed-companies-and-funds/); Norton Rose Fulbright; Latham & Watkins; EY TIEA alert; Nasdaq IR; broker pages (Al Rajhi Bank, Sahm). Unverified: Tadawul Group AR22, Argaam Weekend investor counts, AGBI, Halal Terminal, HalalWallet, IslamQA 65722.
- Gaps (unverified until sourced): official traded-value split by investor type; Nomu index name and the sukuk and debt-market structure; corporate-action conventions, lot sizes and ISIN format; KYC lists for non-resident individuals and which brokers onboard them; SAMA rules on outward transfers; retail CFD leverage limits; spot-bitcoin ETF access through Saudi brokers.

- Targeted recheck, 26 Oct 2026: the Arabic CMA_N_4127 and Arabic/English CMA_N_4123 notices still describe consultations, with conditional application dates. No final adoption was found in this pass. CMA_N_4086 still gives 31 Oct 2026 as the application deadline. Arabic and English foreign-investment Rules Art. 6 retain the caps. URLs are listed above; Istitlaa consultation pages timed out.
