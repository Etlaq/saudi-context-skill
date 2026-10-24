# Teach the skill Saudi shares and ownership

As of 24 October 2026, the saudi-context skill is missing four facts that its users will ask about. **The Qualified Foreign Investor (QFI) regime is gone**: since **1 February 2026** any foreigner, institutional or individual, resident or not, can buy Main Market shares directly through a CMA-licensed Saudi broker. **The ownership caps are not gone**: each non-resident foreigner must stay under **10%** of an issuer, and all foreigners together at or under **49%**, and the CMA's promised 2026 review of the 49% cap had produced no decision that this research could find. **Saudis now trade US stocks heavily**, about **SAR 242bn in Q1 2026** through licensed local brokers, and a CMA draft due to take effect on **1 November 2026** would impose margin and suitability rules on that business. **The 2022 Companies Law changed how equity is built**: share classes, drag and tag rights, lock-ups and employee allotments are available, chiefly through the Simplified Joint Stock Company (SJSC), and beneficial-ownership (UBO) registers have been mandatory since April 2025. The skill already routes fintech, tax and company-setup questions, so without these facts it would answer "can a foreigner buy Aramco?" or "how do I set up an ESOP?" from model memory that still describes QFIs, swaps and the 2015 law. These rules come from CMA Board resolutions, ZATCA, Ministry of Commerce (MoC) regulations and fatwas, and several are drafts or reviews that can change within weeks. The skill should therefore teach the stable structure, label every figure, and point to the live text. Nothing here is investment, tax, legal or religious advice.

## A SAR 9tn market where retail trades but the state owns

The Saudi Exchange is one of four subsidiaries of **Saudi Tadawul Group**, itself listed under symbol 1111. Its siblings are **Muqassa**, the clearing house and central counterparty; **Edaa**, the depository that records ownership; and **Wamid**, the technology and data arm ([Tadawul Group AR22](https://annualreport.tadawulgroup.sa/Resources/AnnualReport2022/download/pdf/STG%20AR22_Executive%20Summary%20PDF%20(Spreads)_English.pdf); **unverified**). The Exchange runs the **Main Market** (index: TASI), **Nomu**, the parallel market for smaller companies, and a derivatives market. Derivatives opened in August 2020 with MT30 index futures ([Nasdaq IR](https://ir.nasdaq.com/node/102476); **secondary-only**), and single-stock options on Aramco, Al Rajhi, stc and SABIC followed in 2023 ([Argaam](https://www.argaam.com/en/article/articledetail/id/1687554); **unverified**). The skill should say "Saudi Exchange" for the market and "Saudi Tadawul Group" for the listed holding company, with "Tadawul" as the everyday name for both (**inferred**). Securities carry four-digit symbols, and global data vendors append ".SR", as in 2250.SR ([halalterminal](https://www.halalterminal.com/stocks/2250.SR); **secondary-only**).

The market is large, but little of it trades freely. **TASI fell about 12.8% in 2025 to close at 10,491**, its worst year since 2015, and value traded fell 30% to SAR 1.30tn ([Argaam, 1 Jan 2026](https://www.argaam.com/en/article/articledetail/id/1869729); **secondary-only**). Market capitalisation was about **SAR 8.8tn at end-2025** ([Argaam IPO review](https://www.argaam.com/en/article/articledetail/id/1869916); **secondary-only**). Saudi Exchange "at a glance" pages put it at **SAR 9.45tn in July 2026**, 13th in the world ([saudiexchange.sa](https://www.saudiexchange.sa/wps/portal/tadawul/home/); **unverified**, since two of the monthly figures are identical and one is probably stale). The all-time high of **20,967, set intraday on 25 February 2006**, still stands; on 25 February 2026 the index was 47% below the 2006 close ([Argaam, 26 Feb 2026](https://www.argaam.com/en/article/articledetail/id/1883267); **secondary-only**). Content that invokes the 2006 crash should quote these dated figures rather than folklore.

Ownership and trading run in opposite directions. About **7.16m individual investors held 14.57m portfolios** at end-2025, roughly two each ([Argaam Weekend](https://weekend.argaam.com/95/en/Tadawul_Nomu); **unverified**). Their direct holdings are small, though. On 23 October 2025, Saudi retail investors held about **SAR 164.7bn of a SAR 9.64tn market**. High-net-worth and professional individuals held another SAR 738bn or so ([Argaam](https://www.argaam.com/en/article/articledetail/id/1852844); **unverified**). Foreigners held about **4.7%** of market capitalisation at end-2025 ([Argaam](https://www.argaam.com/en/article/articledetail/id/1825168); **unverified**). The state and institutions own the rest. No 2025–26 figure for retail's share of traded value was found, so "retail drives volume" remains **inferred**.

### Trading mechanics the skill can encode

The Exchange's Ramadan 2026 notice kept normal hours, as the 2025 notice did. Neither Ramadan shortened the session, so the skill should not assume a Ramadan timetable (**inferred** from two notices). The sessions are below ([Saudi Exchange notice, 9 Feb 2026](https://www.saudiexchange.sa/wps/wcm/connect/tadawul_en/sa-tadawul/sa-pricesandindeces/sa-news/sa-marketnews/ct-marketnews-2026feb09ramadan); **verify**):

| Market | Before continuous trading | Continuous trading | After the close |
|---|---|---|---|
| Main Market and Nomu equities | Opening auction 09:30–10:00 | 10:00–15:00 | Closing auction 15:00–15:10; trade-at-last 15:10–15:20; post-trade 15:20–16:00 |
| ETFs, sukuk and bonds | none | 10:00–15:00 | Post-trade 15:00–16:00; no closing auction |
| Derivatives | Pre-open 09:00–09:30 | 09:30–15:30 | Post-trade 15:30–16:00 |

The closing-auction price is the official close, because trade-at-last runs at it (**inferred**). The same notice closed the market for Eid al-Fitr 2026 from after 16 March to 24 March.

**Price limits differ by market.** The Main Market moves at most **±10% a day**, and new listings get **±30% for their first three days** ([Saudi Exchange market overview](https://www.saudiexchange.sa/wps/portal/saudiexchange/rules-guidance/capital-market-overview); **verify**). Nomu allows **±30% a day** ([Saudi Exchange, 17 Sep 2025](https://www.saudiexchange.sa/wps/wcm/connect/tadawul_en/sa-tadawul/sa-pricesandindeces/sa-news/sa-marketnews/ct-marketnews-17-09-2025); **verify**). In both markets, a ±10% move from the reference price triggers a **5-minute volatility auction** ([Argaam, 2020](https://www.argaam.com/en/article/articledetail/id/1416480); **secondary-only**).

**Commission is capped at 0.155% of trade value per side**: 0.105% to the broker and 0.05% to the CMA and the Exchange. The cap has applied since July 2016, it is a ceiling rather than a fixed rate, and there is no minimum ticket ([CMA](https://cma.gov.sa/en/MediaCenter/PR/Pages/SaleCommissions.aspx); **verify**, fetched). Bank brokers such as [Riyad Capital](https://riyadcapital.com/local-trading), [Alinma](https://alinmacapital.com/tadawul-fees) and [SAB Invest](https://sabinvest.com/en/sab-invest/brokerage/commissions) quote exactly that cap (**unverified**). Derayah went commission-free ([Waya Media](https://waya.media/derayah-financial-goes-commission-free-in-the-saudi-stock-market/); **unverified**).

**Some mechanics are unresolved.** T+2 settlement rests on one stale broker page ([EFG Hermes](https://tg.efghermes.com/Market/GetById/1806); **secondary-only**). Two tick-size tables circulate, a 2017 table and an undated draft, and which is in force is not confirmed ([Argaam](https://www.argaam.com/en/article/articledetail/id/1773084); **unverified**).

**Showing live quotes needs a licence.** An app needs a Saudi Exchange distribution licence plus per-user real-time fees, tiered as Best Price, Market Depth and Premium ([Saudi Exchange market data](https://www.saudiexchange.sa/wps/portal/saudiexchange/trading/market-services/market-information-services/market-data?locale=en); **unverified**, because the page did not state its currency). Whether a delayed-only display needs a licence is not stated, so the skill should tell builders to ask the Exchange.

### IPOs: oversubscription is not a quality signal

In 2024 and 2025 the market ran **13–15 Main Market IPOs and 24–28 Nomu offerings a year** ([Argaam](https://www.argaam.com/en/article/articledetail/id/1869916); **secondary-only**). The 2025 figures conflict across sources and should stay unresolved. Argaam counts 13 IPOs raising SAR 14.46bn, or 15 listings. Bloomberg gives about $4.5bn raised ([Gulf News](https://gulfnews.com/business/markets/saudi-ipo-pipeline-expands-toward-100-approvals-despite-12-fall-in-tadawul-benchmark-1.500366703)). Fortune gives $3.7bn.

Then 2026 stalled. By 30 September **only three companies had listed, raising $144m**, about 4% of the same period in 2025. Fortune blames weak debuts, valuation gaps and the US–Iran war. It also cites Bloomberg data showing **only 4 of 17 Main Market listings since 2025 trading above their issue price** ([Fortune, 30 Sep 2026](https://fortune.com/2026/09/30/from-ipo-boom-to-standoff-saudi-arabias-capital-markets-ambitions-meet-reluctant-investor-base/); **secondary-only**). Retail demand held up anyway. Al Rashed's retail tranche was 161% subscribed, and Dar Albalad's 376%, from more than 90,000 subscribers ([AGBI](https://www.agbi.com/markets/2026/05/retail-tranche-of-first-saudi-ipo-since-war-is-in-demand/); **unverified**). Content should never present oversubscription as evidence of quality (**inferred**).

Retail IPO mechanics follow precedent, not one rule. Institutional bookbuilding sets the price, and retail investors then subscribe for two or three days. Each subscriber receives a fixed minimum, the rest is allocated pro rata, and refunds arrive within about a week. Examples are the Tadawul Group IPO in 2021 ([Argaam](https://www.argaam.com/en/article/articledetail/id/1517295); **secondary-only**) and prospectus wording that opens retail tranches to Saudis, GCC nationals and residents with a bank account. Each prospectus governs.

On 24 September 2026, Reuters reported two CMA proposals. Underwriting commitments would start at bookbuilding, so an underwriter could have to take up an entire offering. Issuers would have to disclose forecasts and KPIs for at least a year ahead. Separately, public money-market funds would have to cut overseas assets to 5% (via [Fortune](https://fortune.com/2026/09/30/from-ipo-boom-to-standoff-saudi-arabias-capital-markets-ambitions-meet-reluctant-investor-base/); **secondary-only**, all proposals). These are separate from the foreign-markets draft discussed below.

### Sharia screens, zakat and the finfluencer line

**No single official Sharia screen exists for Saudi stocks.** Broker Shariah boards publish their own lists with purification ratios. Albilad Capital, for example, gave Tadawul Group a ratio of 0.083 in 2022 ([Argaam](https://www.argaam.com/en/article/articledetail/id/1538966); **secondary-only**). Methodologies diverge. AAOIFI-style screens cap interest-bearing debt at 30% of market cap and impermissible income at 5% of revenue. Index providers such as DJIM, S&P, MSCI and FTSE use about 33%, often measured against total assets. A stock can therefore pass one screen and fail another ([Halal Terminal](https://www.halalterminal.com/stocks/2270.SR); [HalalWallet](https://www.halalwallet.us/halal-stock-screening-methodology); vendor sources, **secondary-only** and **unverified**). A Sharia label must name its screening authority and date (**inferred**).

Zakat on listed shares has three layers. For individuals, ZATCA treats zakat as **voluntary** and offers the Zakaty app, which covers stocks and funds ([ZATCA, 26 Mar 2024](https://zatca.gov.sa/en/MediaCenter/News/Pages/news-1219.aspx); **verify**). In Saudi scholarship, rulings relayed from the Permanent Committee and Ibn Uthaymeen make shares held for trading zakatable at **2.5% of market value** each lunar year. For shares held as investments, Ibn Uthaymeen placed the zakat on their income instead ([IslamQA 65722](https://islamqa.info/ar/answers/65722); **secondary-only**, since the alifta.gov.sa text was not read). For non-Saudi holders, ZATCA's FAQ puts non-Saudi shareholders in listed joint-stock companies under the zakat regulation ([ZATCA FAQ](https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/default.aspx); **verify**). For non-Saudi speculative traders, [Dariba](https://www.dariba.co/how-zakat-applies-to-shares-on-the-saudi-stock-exchange/) says zakat applies and [ClearTax](https://www.cleartax.com/sa/corporate-tax-saudi-arabia) says income tax applies instead. The conflict is unresolved. A zakat calculator should therefore ask whether the shares are held for trading or investment, show both methods with their sources, and refer the user to Zakaty or a scholar rather than choosing a ruling (**inferred**).

**Saudi Arabia has no finfluencer licence; it enforces the general licensing rule.** On 16 March 2026 the CMA announced a final **SAR 250,000** fine against an individual who sold paid stock advice on Telegram and advertised it on X during 2023–24. The fine rests on Capital Market Law Art. 31 and Securities Business Regulations Arts. 5 and 17, and the clients may sue to recover their fees ([CMA_N_4001](https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_4001.aspx); **verify**, fetched). Earlier tip-sellers on WhatsApp and Twitter drew fines of SAR 50,000–60,000 ([CMA_N_1797](https://cma.org.sa/en/Market/NEWS/Pages/CMA_N_1797.aspx); **verify**). Price-pumping on Twitter is pursued as manipulation under Art. 49 ([CMA_N_2142](https://cma.gov.sa/en/Market/NEWS/Pages/CMA_N_2142.aspx); **verify**).

The workable line, **inferred** from these cases, is that general education carries lower risk, while paid, security-specific buy and sell calls need a licence. A disclaimer does not cure an activity that needs one. The UAE, by contrast, registers finfluencers ([UAE SCA](https://www.uaecma.gov.ae/en/open-data/list-of-authorized-finfluencers); **verify**, UAE only).

## QFI is gone; the 10% and 49% caps are not

The instrument is **CMA Board Resolution 1-2-2026, dated 16/07/1447H (5 January 2026)**. It was announced on 6 January and took effect on **1 February 2026**. It rewrote the Rules for Foreign Investment in Securities as a seven-article text with no QFI or swap provisions. **Art. 5** now reads: "Foreign natural and legal persons, whether residing or not, may invest in all listed securities, debt instruments and units of investment funds" ([CMA Rules, as amended](https://cma.gov.sa/en/RulesRegulations/Regulations/Documents/Rules_for_Foreign_Investment_in_Securities_en.pdf); **verify**). The CMA's announcement says the reform "eliminated the concept of the Qualified Foreign Investor". It also ended the swap framework, through which non-residents had held only economic exposure ([CMA_N_3974](https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3974.aspx); **verify**). The old QFI bar was about $500m in assets under management ([Latham & Watkins](https://www.lw.com/en/insights/saudi-cma-broadens-main-market-access-for-foreign-investors); **secondary-only**).

The interim step came on 10 July 2025. It gave foreign individuals resident in a GCC country direct Main Market access, and let former KSA or GCC residents keep the accounts they had opened ([CMA_N_3837](https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3837.aspx); **verify**). Some law-firm notes still describe that 2025 position; Art. 5 supersedes it. Products should stop asking for "QFI status", and copy written before 2026 that says "only QFIs or swaps" is out of date (**inferred**).

**The caps survived the reform unchanged.** Under Art. 6(a) of the amended Rules, a **non-resident** foreign investor may not own **10% or more** of any listed issuer, counting convertible debt; **all foreign investors, resident or not**, may hold at most **49%** in aggregate; and company bylaws and sector regulators may set lower limits. **Foreign strategic investors (FSIs)** fall outside both caps. In return they must hold for at least two years, with the aim of improving the company's performance (Arts. 2 and 6(c)). GCC nationals, and GCC entities majority-owned by GCC nationals, are not "foreign" at all (Art. 1(e)). Foreign issuers listed in Riyadh are outside the caps (Art. 6(d)) ([CMA Rules](https://cma.gov.sa/en/RulesRegulations/Regulations/Documents/Rules_for_Foreign_Investment_in_Securities_en.pdf); **verify**). The result is four investor buckets:

| Investor | 10% single cap | 49% aggregate cap |
|---|---|---|
| Saudi and GCC nationals | no | no |
| Foreign residents (Iqama holders) | no | yes |
| Non-resident foreigners, individual or institutional | yes | yes |
| Foreign strategic investors | no | no |

**A company's actual limit is the lowest of the CMA cap, its own bylaws and any sector rule** (**inferred**). Bahri, for example, appeared at **0%** in snippets of the Exchange's Foreign Ownership report ([Saudi Exchange](https://www.saudiexchange.sa/wps/portal/saudiexchange/newsandreports/reports-publications/foreign-ownership?locale=en); **secondary-only**). Under CMA real-estate controls, a listed company that holds Makkah or Madinah property for anything other than its headquarters must have no FSI and keep non-Saudi ownership at or below 49% ([Gibson Dunn](https://www.gibsondunn.com/saudi-cma-liberalizes-foreign-investment-access-and-regulates-real-estate-ownership-by-listed-companies-and-funds/); **secondary-only**). A holder who reaches **5%** must notify the Exchange by the end of the third trading day ([Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/knowledge/publications/b6915253/saudi-arabias-capital-market-opens-to-all-foreign-investors-key-reforms); **secondary-only**).

**The 49% review is the item most likely to change.** On 2 February 2026 a CMA board member said the limits were "under review", that the options were full removal or phasing, and that the CMA hoped to finish "this year" ([Arab News](https://www.arabnews.com/node/2631575/amp); **secondary-only**). Fortune still reported the cap in force on 30 September 2026, and noted that Saudi Arabia is the only major Gulf market with one ([Fortune](https://fortune.com/2026/09/30/from-ipo-boom-to-standoff-saudi-arabias-capital-markets-ambitions-meet-reluctant-investor-base/); **secondary-only**). There are two separate estimates of the inflows full removal would bring: **$7.4bn from Morgan Stanley** and **about $10bn from Goldman Sachs and JPMorgan**. The CMA-hosted Rules PDF still said 49% and 10% on 24 October 2026. The CMA news pages for February–August 2026 were not read, though, so a decision in that period could have been missed. Because the cap sits in CMA rules, a Board resolution can change it without a Royal Decree (**inferred**).

Two foreign-holding figures circulate, and they measure different things. The CMA counts **SAR 590bn of Saudi "listed securities"** held by foreigners at end-Q3 2025 ([CMA_N_3974](https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3974.aspx); **verify**). That figure likely includes debt and fund units (**inferred**). Argaam's share-ownership tables put foreign holdings at about SAR 416bn, or 4.7% of market capitalisation (**unverified**).

### Unlisted companies, tax and onboarding

**Buying listed shares does not require MISA registration; a foreign stake in an unlisted company does.** The **Investment Law (Royal Decree M/19, 11 August 2024)** replaced the old MISA licence with registration from February 2025, although sources disagree on the date (7 or 12 February). Its Implementing Regulations were issued by Ministerial Decision 1086 ([Greenberg Traurig](https://www.gtlaw.com/en/insights/2024/8/kingdom-of-saudi-arabia-unveils-new-law-to-enhance-investment-landscape); [Clyde & Co](https://www.clydeco.com/en/insights/2025/09/ksa-investment-law-implementing-regulations); **secondary-only**). Each "Competent Entity" sets its excluded or conditional activities, and MISA publishes them. The current list was **not retrieved**, and MISA's own profile PDF still shows the older 13-activity list ([MISA](https://misa.gov.sa/app/uploads/2024/08/Saudi-Investment-Law-Profile-En.pdf); **verify**, outdated). The property side, including the Non-Saudis Law in force since 22 January 2026 and the limits in the holy cities, already belongs to `references/sectors/real-estate.md`.

A non-resident holder's tax position comes from secondary sources only. **Dividends bear 5% withholding at source**, which treaties can reduce and which the payer may apply at the treaty rate ([PwC Tax Summaries](https://taxsummaries.pwc.com/saudi-arabia/corporate/withholding-taxes), reviewed 29 July 2026; **secondary-only**). **Gains on Saudi shares are taxed at 20%**, with the seller notifying ZATCA and paying within 60 days ([Moore Global](https://www.moore-global.com/services/tax/international-corporate-tax/saudi-arabia/); **secondary-only**), but gains on shares traded on the Exchange are "exempt, subject to certain conditions" ([PwC](https://taxsummaries.pwc.com/saudi-arabia/corporate/income-determination); **secondary-only**). The sources conflict on what the conditions are. One ties the exemption to shares bought after 30 June 2004; another limits it to resident individuals ([Dariba](https://www.dariba.co/?p=265); **unverified**). No ZATCA text was read.

The safe default is to show dividends net of 5% and to flag off-market and pre-IPO holdings for a tax adviser (**inferred**). Three practical questions stayed open. No source was found for Nafath and Iqama onboarding steps or for KYC document lists for non-resident individuals. Nor did the research establish which brokers actually onboard non-resident retail clients, so legal eligibility should not be presented as broker acceptance.

## Saudis now trade SAR 240bn of US stock a quarter

**The lawful retail route abroad is a CMA-licensed Saudi broker with an international desk.** Examples include Al Rajhi Capital (37+ markets), Derayah Global (46 markets, with Alpaca as a partner), Sahm (licence 22251-25, US options and a built-in Shariah list) and SNB Capital Global Pro ([Al Rajhi Bank](https://www.alrajhibank.com.sa/en/Investment/Product-and-Services/Brokerage-Management---Global-Stock-Markets); [Sahm](https://www.alsahm.com/company-news/detail/sahm-capital-becomes-the-first-fintech-driven-financial-company-granted-full-licenses-by-the-cma); broker marketing, **secondary-only**).

The CMA's rule is that nobody may do securities business "in or for a person in" the Kingdom without a licence. Unlicensed firms may not collect funds, and contracts with them "are considered void" ([CMA warning](https://cma.gov.sa/MediaCenter/PR/Pages/CMA-Warns-Unauthorized-APs.aspx); **verify**). A communication available online to people in KSA counts as made there ([Baker McKenzie](https://resourcehub.bakermckenzie.com/en/resources/global-financial-services-regulatory-guide/europe-middle-east-and-africa/saudi-arabia/topics/how-do-the-licensing-requirements-apply-to-cross-border-business-in-your-jurisdiction); **secondary-only**). The reverse-inquiry exemption needs the client to initiate contact with no marketing in KSA, the client to be an institution with **SAR 10m** in net assets or an individual with **SAR 50m**, and the securities not to be issued in KSA (same source), so ordinary retail users fall outside it.

**eToro, Interactive Brokers, Baraka and Saxo serve Saudis under licences from other jurisdictions.** eToro lists an ADGM licence ([eToro](https://www.etoro.com/news-and-analysis/press-releases/etoro-announces-singapore-expansion-with-activation-of-cms-licence-extending-global-footprint); **unverified**), and Baraka holds a DFSA licence ([Gulf News](https://gulfnews.com/business/markets/dubai-trading-platform-baraka-nets-20m-including-from-us-billionaire-peter-thiel-backed-valar-1.1668578401366); **secondary-only**). No CMA licence was found for any of them, but the CMA register itself was not queried. No source shows a penalty on an investor who uses them. The legal exposure falls on the firm and whoever promotes it, and the investor loses CMA protection (**inferred**). The skill should never call these apps "CMA-licensed" unless the register confirms it on the day.

**A live CMA draft may change the rules on 1 November 2026.** On 27 September 2026 the CMA published "Draft Regulatory Provisions for Conducting Dealing Activities in Financial Markets Outside the Kingdom" ([CMA_N_4127](https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_4127.aspx); **verify**). Comments close on 27 October. The draft would apply suitability checks once before dealing starts, require at least **50% initial margin** on foreign margin trades, and ban margin for highly leveraged instruments and for companies whose accumulated losses exceed half their capital. Pinsent Masons reports a 25% maintenance margin, a margin ban on leveraged ETFs and commodity- and volatility-linked products, and a bar on firms profiting from client assets or orders, including securities lending and payment for order flow by foreign brokers, without disclosure and separate written consent ([Out-Law, 13 Oct 2026](https://www.pinsentmasons.com/out-law/news/saudi-capital-market-authority-consults-on-how-firms-serve-saudi-clients-abroad); **secondary-only**). Sahm's advertised 1:2 US margin ([Sahm launch release](https://www.alsahm.com/company-news/detail/sahm-the-first-all-in-one-trading-app-is-launched-by-cma-licensed-corp-in-ksa); **secondary-only**) would sit exactly at the proposed floor (**inferred**).

Residents can also get foreign exposure without a foreign account. **Tadawul-listed feeder ETFs** include the Albilad CSOP MSCI Hong Kong China ETF (**9410**, listed 30 October 2024) and the Albilad Gold ETF (**9405**) ([Argaam](https://www.argaam.com/en/article/articledetail/id/1755135); **secondary-only**). **Foreign funds** can be sold through CMA-licensed distributors ([HK SFC guide](https://sfc.hk/TC/faqs/Publicly-offered-investment-products/Guide-on-Offering-of-Hong-Kong-Domiciled-Funds-in-Saudi-Arabia); **secondary-only**). **Robo-advisors** came under a CMA framework approved on **5 March 2026**: only firms licensed for Managing Investments may offer the service. Strategies must be notified to the CMA, algorithms tested 10 days before clients get access, and performance disclosed net of fees. Robo-advisors held **SAR 6.41bn across 534,571 portfolios** at end-2025 ([Argaam, 5 Mar 2026](https://www.argaam.com/en/article/articledetail/id/1885560); **secondary-only**).

The riyal has been pegged at **3.75 to the dollar since 1986**, so dollar assets carry a spread cost but almost no currency risk ([SAMA working paper](https://www.sama.gov.sa/en-US/EconomicResearch/WorkingPapers/Saudi%20Arabia%E2%80%99s%20Exchange%20Rate%20Policy%20Its%20Impact%20on%20Historical%20Economic%20Performance.pdf); **verify**). Holdings in Hong Kong dollars or euros carry real currency risk. No SAMA rule on outward transfers for investment was found.

**US tax falls hardest on direct holders.** The IRS treaty list, reviewed 3 January 2026, contains **no US–Saudi income tax treaty** ([IRS](https://www.irs.gov/businesses/international-businesses/united-states-income-tax-treaties-a-to-z); **verify**). The Tax Information Exchange Agreement signed on 14 April 2026 covers information exchange only, including on zakat ([EY](https://taxnews.ey.com/news/2026-1053-saudi-arabia-and-united-states-enter-into-tax-information-exchange-agreement); **secondary-only**). A W-8BEN therefore still leaves the default **30% withholding on US dividends**; this rate is **inferred** from the absence of a treaty. US shares are also US-situs assets for estate tax: a non-resident's estate must file Form 706-NA when US assets exceed **$60,000** at death ([IRS](https://www.irs.gov/individuals/international-taxpayers/some-nonresidents-with-us-assets-must-file-estate-tax-returns); **verify**). None of the cited material describes a Saudi personal income tax on investment income, but no source says so explicitly either.

Companies compute zakat on foreign investments under **Arts. 44–47 of the 2024 Zakat Bylaws** ([KPMG](https://kpmg.com/sa/en/insights/tax-insights/tax-alert-saudi-minister-of-finance-approves-new-zakat-implementing-regulation.html); **secondary-only**). Halal screening of US stocks splits the same way as on the Exchange. Zoya and Musaffa follow AAOIFI-aligned thresholds, while index providers use about 33% ([HalalWallet](https://www.halalwallet.us/compare/zoya-vs-musaffa); **unverified**). Purification equals the impermissible-income share multiplied by the dividends received.

**Crypto is unregulated and unlicensed, but not shown to be criminal.** On 12 August 2018 an interagency committee of the CMA, SAMA and the Interior, Media and Commerce ministries stated that virtual currencies are "not regulated" and that "no parties or individuals are licensed" to deal in them ([CMA](https://cma.gov.sa/en/MediaCenter/PR/Pages/Virtual_Currencies.aspx); **secondary-only**, as the SAMA page failed TLS). The press called this "illegal"; the official wording does not. No 2026 licensing regime for virtual assets and no CMA consultation on crypto were found. Separately, the CMA is accepting applications for a single commodities and metals market licence until **31 October 2026** ([CMA_N_4086](https://cma.gov.sa/MediaCenter/NEWS/Pages/CMA_N_4086.aspx); **verify**).

The flows show why this matters. CMA data, which counts licensed local firms only, puts Saudi trading in US equities at:

| Quarter | US equities traded | Source |
|---|---|---|
| Q3 2025 | SAR 216bn | [Argaam](https://www.argaam.com/en/article/articledetail/id/1861140) |
| Q4 2025 | about SAR 254bn | [Bloomberg Government](https://news.bgov.com/capital-markets/saudi-investors-ramped-up-us-stock-trading-as-home-market-fell) |
| Q1 2026 | SAR 241.9bn | [Arab News, 11 Jun 2026](https://www.arabnews.com/node/2646760/amp) |

All three figures are **secondary-only**. In Q1 2026 the US took about **28% of all trading by Saudi investors**, against 18% a year earlier, and client assets in foreign securities were SAR 36.5bn (Arab News).

The headline "+47% YoY" for Q1 2026 uses the unrevised Q1 2025 base; against the revised base, growth is about +39% (**inferred**). Trading SAR 242bn in a quarter on SAR 36.5bn of assets is a turnover of about 6.6× per quarter, which points to active trading rather than buy-and-hold (**inferred**). Direct accounts at foreign brokers are not measured, so total offshore exposure is higher than these figures show (**de facto**).

## The 2022 Companies Law gives founders VC-grade equity tools

The **Companies Law (Royal Decree M/132, in force 19 January 2023)** models ownership differently by entity, and software should do the same ([CL English text](https://gccbdi.org/sites/default/files/content-files/Resources/Governance%20%26%20Director%20Information/KSA/Company%20Law%202022%20-%20(English).pdf); **verify**; the Arabic text governs).

| Entity | Unit | Ownership passes on | Minimum capital |
|---|---|---|---|
| LLC | stakes (حصص) | registration in the commercial register (Art. 25) | none in the statute (**secondary-only**) |
| Unlisted JSC | shares (أسهم) | entry in the company's shareholders' register (Art. 25) | **SAR 500,000**, a quarter paid up (Art. 59) |
| SJSC | shares (أسهم) | entry in the company's shareholders' register (Art. 25) | none (Art. 139) |
| Listed JSC | shares | Capital Market Law rules | — |

All three unlisted forms may have a single owner (Arts. 98, 150 and 156). The old 50-partner cap on LLCs appears to be gone (**inferred** from a search of the text). Figures such as "SAR 5m for a single-person JSC", which still circulate online, come from the 2015 law (**inferred**). Existing companies had two years to conform, which ran to about 19 January 2025. One law firm counts from 30 December 2022 instead (**secondary-only**).

**Share classes are now statutory.** JSCs and SJSCs may issue ordinary, preferred and redeemable shares, with class rights set in the articles (Art. 108). Automatic conversion on conditions set in the issue resolution is lawful, but converting shares *into* redeemable shares needs unanimity (Art. 109). Varying a class's rights, or issuing shares that rank ahead of it, needs a special assembly of the affected holders (Art. 110), which is the statutory basis for class consents. A company may buy back or pledge its own shares if its articles allow, and repurchased shares cannot vote (Art. 114). Convertible debt or sukuk need an EGM resolution that sets the maximum number of conversion shares (Art. 117). A regulation text relayed by Nova Legal adds three limits: preferred plus redeemable shares capped at **50% of capital**, treasury shares capped at **10% of a class**, and buybacks executed within 12 months ([Nova Legal](https://novalegal.sa/en/blog/amending-share-capital-joint-stock-company-treasury-shares-saudi-arabia); **secondary-only**). Those articles may come from the CMA's regulation for *listed* companies. Whether they bind unlisted JSCs and SJSCs is unresolved. It matters because a VC round with a large preferred class would hit a 50% cap, so the skill should send that question to Saudi counsel.

**Transfer rules differ by entity.** LLC partners hold a **30-day statutory right of first refusal** on sales to outsiders, which the MoA may lengthen and which does not apply to inheritance (Art. 178). JSC shareholders instead have pre-emption on cash capital increases, but not on shares allotted to employees (Arts. 127(2) and 128–131). Drag and tag rights are statutory for JSCs (Art. 113) and LLCs (Art. 181), and inserting them needs **90%** approval. SJSC articles may impose lock-ups of up to **10 years**, consent clauses and compulsory transfer at fair value, with breaching disposals void, but adding or changing these clauses needs **unanimity** (Arts. 151–154). Shareholder agreements and family charters are recognised under Art. 11, though secondary sources read them as unable to override the law or the articles ([CMS](https://cms.law/en/are/legal-updates/the-legal-framework-for-sustainable-family-businesses-in-the-kingdom); **secondary-only**). The practical rule is to write investor protections into the **articles** as well as the shareholder agreement. Do it at incorporation or at a new round, while unanimity is still easy to get (**inferred**).

**Registers sit in the Kingdom.** Unlisted JSCs and SJSCs keep a shareholders' register in KSA, recording names, nationality, residence, shares and amounts paid, and file every change with the commercial register office within **15 days** (Art. 112). Shareholders can view their holdings through an MoC e-service ([MoC sID=150](https://mc.gov.sa/en/eservices/Pages/ServiceDetails.aspx?sID=150); **verify**). Edaa sells an optional register service to closed JSCs ([Edaa](https://fi.saudiexchange.sa/wps/portal/edaa/services/unlistedissuersservices?locale=en); **secondary-only**).

The **UBO Rules**, in force since **3 April 2025**, apply to every company that is neither listed nor wholly state-owned ([Greenberg Traurig](https://www.gtlaw.com/en/insights/2025/3/ksa-introduces-new-ultimate-beneficial-ownership-rules); [Gibson Dunn](https://www.gibsondunn.com/publication-of-ultimate-beneficial-ownership-rules-in-saudi-arabia/?pdf=display); **secondary-only**). The company identifies any natural person with **25%** of capital or votes, or with control, keeps the UBO register in KSA, confirms it every year in the 30 days before its registration anniversary, and updates it within 15 days of a change; fines run up to **SAR 500,000**. The official MoC text was not retrieved.

**For startups, the SJSC is the onshore VC vehicle.** Employee equity comes from EGM-approved allotments outside pre-emption, or from a treasury pool. Vesting is enforced by contract and through compulsory transfer under Art. 152. The law has **no concept of a share option**, so an ESOP "option" is a contractual promise to allot shares later (**inferred**). An LLC has no ESOP route short of making the employee a registered partner (**inferred**).

No statute or official model covers SAFEs or convertible notes, and interest-bearing notes raise riba problems. The Saudi angel network OQAL publishes the **OQAL Note**, a Sharia-adapted instrument modelled on KISS and SAFE, with a Qard Hassan variant ([OQAL](https://oqal.org/en/our-services-and-program/oqal-note/); [Wamda](https://www.wamda.com/2021/11/oqal-launches-shariah-compliant-oqal-note-fund-early-stage-startups); **secondary-only**). The Saudi VC and PE association offers a term-sheet template ([VCPEA](https://vcpea.org.sa/en/newsletter/understanding-term-sheets-during-fundraising/); **secondary-only**). No SVC model document set and no ZATCA guidance on ESOPs were found.

Funding has fallen sharply. Saudi startups raised **$1.72bn across 257 deals in 2025**, then only **$219m across 72 deals in H1 2026**, down 74% ([Arab News](https://www.arabnews.com/node/2651440/amp); [MAGNiTT](https://www.magnitt.com/research/KSA-Venture-Capital-The-H1-2026-Review-51048); **secondary-only**).

**Crowdfunding splits between regulators.** Equity crowdfunding runs through CMA-licensed arranging firms ([TradeArabia](https://www.tradearabia.com/News/298272/Saudi-Arabia-approves-crowdfunding-via-capital-market-institutions-); **secondary-only**). Crowdfunding of CMA debt instruments and sukuk moved out of the FinTech Lab into the arranging licence in September 2025 ([CMA_N_3862](https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3862.aspx); **verify**), while SAMA's debt-based lending platforms form a separate regime. The Offer Rules contain a **SAR 25,000** per-offering limit for retail clients, but whether it applies to crowdfunding offers is unconfirmed ([CMA Offer Rules](https://cma.gov.sa/en/RulesRegulations/Regulations/Documents/Rules_on_the_offer_of_securities_and_continuing_obligations_11_2025_EN.pdf); **verify**).

**Family firms** number about **538,000 establishments, 63% of the total** ([Arab News](https://arabnews.com/node/2119721/); **secondary-only**). The law recognises binding family charters covering ownership, dividends, employment and disputes (Art. 11). Shares pass under Sharia inheritance rules (faraid), which buy-sell clauses cannot override ([Batic](https://baticfirm.com/estate-distribution-saudi-arabia-faraid-law-guide/); **secondary-only**). An LLC stake is indivisible: co-heirs must name one holder, or the company may suspend the stake's rights and eventually sell it (Art. 174). A waqf company is one whose shares are *all* waqf ([SESRIC](https://journal.sesric.org/Article/Detail/ART20120803); **secondary-only**). A shareholder register therefore needs inheritance transfers that reference the court deed, fractional heir interests, and a frozen status until the deed issues (**inferred**).

## Conclusion

The common thread is that the rules split along three lines older material blurs: **access versus ownership**, **statute versus regulation**, and **listed versus unlisted**. The 2026 reform widened access but left the ownership caps untouched. The Companies Law's statutory tools are solid, while the caps on preferred and treasury shares rest on a regulation whose scope is unclear. Listed shares need no MISA registration, but a foreign stake in an unlisted company does. A skill that keeps these lines apart will be right more often than one that memorises figures.

The CMA governs by fast Board resolution, consultation and draft, and two consequential changes may land within days or months: the foreign-markets margin draft due on 1 November 2026, and the 49% review. The skill should encode them as dated, labelled items with an explicit re-check, not as settled law. Saudis trade US stocks at high turnover through licensed desks, and recent IPOs show that heavy demand does not predict returns. The skill adds most value by getting three things right: precise licensing language, honest risk framing and the 30% US withholding fact. Market colour adds little.

## Re-check before relying on this

| Item | Why | Where |
|---|---|---|
| 49% aggregate and 10% single foreign caps | CMA review promised for 2026; the Feb–Aug 2026 news pages were not read | cma.gov.sa news and the Rules PDF; Saudi Exchange Foreign Ownership report |
| CMA draft on dealing in foreign markets (CMA_N_4127) | Comments close 27 Oct 2026; planned effective date 1 Nov 2026; final text unknown | cma.gov.sa; Istitlaa |
| IPO underwriting and forecast proposals; 5% overseas cap for money-market funds | Reported 18–24 Sep 2026 by Reuters and Bloomberg; not seen in CMA text | cma.gov.sa consultations |
| Commodities and metals market licence window | Closes 31 Oct 2026 | CMA_N_4086 |
| Capital-gains exemption on Tadawul trades for non-residents | Conditions conflict across sources | ZATCA Income Tax Law and Implementing Regulations |
| Zakat on non-Saudi speculative traders | Secondary sources contradict each other | ZATCA Zakat Implementing Regulations |
| UBO Rules | Official MoC text and decision number not retrieved | mc.gov.sa |
| 50% preferred and redeemable cap; 10% treasury cap | Unclear whether they bind unlisted JSCs and SJSCs | MoC Implementing Regulations (Arabic) |
| MISA negative list | Current list not retrieved; MISA PDF outdated | misa.gov.sa |
| CMA licence status of eToro, IBKR, Baraka, Saxo and Wahed | CMA register not queried | CMA licensed-entities register |
| Nomu access for non-resident retail | Art. 5 says "all listed securities"; Nomu Qualified Investor rules may still bind | Saudi Exchange Nomu rules |
| Tick-size table and T+2 | Status unresolved; the T+2 source is stale | Saudi Exchange trading rules |
| Investment Law effective date | 7 Feb vs 12 Feb 2025 | MISA |

---

## Proposal: changes to the skill

The proposal follows the README conventions. Each rule has one owner file and other files point to it. New files use the standard sections: Defaults, Decision guide, Core knowledge, Check before delivering, Sources (opening with where to verify). Claims carry the `references/core/sources.md` labels.

**Relabelling rule.** Several recommendations in the notes are tagged **product default**: foreign-headroom display, dividends shown net of 5%, the two-field eligibility model, the zakat-intent question, the Arabic disclaimer and the licensed-route wording. None comes from a shipped Saudi product, so each becomes **inferred** when promoted. Broker features stay **secondary-only** facts about that broker, for example Sahm's Shariah list and 1:2 margin, and Derayah's commission-free trading.

### New file: `references/sectors/capital-markets.md`

Scope: the Saudi Exchange, foreign access into it, outbound investing, and investment content. It owns these rules. It points to `fintech.md` for CMA licence types and robo-advice, to `tax-einvoicing.md` for tax, and to `real-estate.md` for property.

1. **Defaults**
   - Say "Saudi Exchange" for the market and "Saudi Tadawul Group" for the holding company.
   - QFI was abolished on 1 Feb 2026 (Resolution 1-2-2026, **verify**). The caps stand: under 10% per non-resident and 49% for all foreigners, FSIs excluded (**verify**; the review is pending).
   - Describe trading routes as "through a CMA-licensed capital market institution". Call a firm "CMA-licensed" only when the CMA register shows it.
   - Investment content without a CMA licence stays general education: no paid or security-specific buy or sell calls, no model portfolios, no affiliate links to unlicensed brokers, no forex, CFD or crypto promotion (CMA_N_4001, **verify**; scope **inferred**).
   - Sharia labels name the screen and its date; zakat tools offer both methods.
   - Oversubscription is never presented as a quality signal.
2. **Decision guide**
   - Investor-bucket table: Saudi or GCC; resident foreigner; non-resident; FSI. Columns for each cap and the route.
   - "Which route abroad" table: licensed international desk; Tadawul-listed feeder ETF; distributed foreign fund; robo-advisor (Managing Investments licence); foreign app (no CMA protection).
   - Ask the user when: nationality and residency are unknown; the product executes, advises or only educates; the content is paid or sponsored.
3. **Core knowledge**
   - Structure: group, markets, symbols and ".SR".
   - Trading hours table, price limits, the 0.155% cap; tick size and T+2 marked **unverified** and **secondary-only**.
   - Market-data licensing.
   - IPO mechanics and the 2025–26 cycle, with dated figures.
   - Investor base: 7.16m investors; retail held about SAR 165bn of a SAR 9.64tn market (Oct 2025, **unverified**); foreigners about 4.7%.
   - Foreign access and caps: the investor-bucket table, the Bahri and holy-cities examples, 5% disclosure.
   - Outbound: licensed desks, the reverse-inquiry thresholds, the CMA_N_4127 draft with its date, feeder ETFs, robo figures, the peg, US 30% withholding and the $60k estate threshold, crypto status, Q3 2025–Q1 2026 flows.
   - Sharia screening: AAOIFI vs index thresholds; purification.
   - Zakat on shares: ZATCA voluntary/Zakaty; trading vs investment intent. Point to `tax-einvoicing.md` for company zakat.
   - Finfluencer enforcement and the UAE contrast.
   - Arabic disclaimer, as an **inferred** pattern tagged **[verify]**: «هذا المحتوى لأغراض تعليمية فقط ولا يُعدّ توصية أو استشارة استثمارية. تحقّق من ترخيص أي جهة لدى هيئة السوق المالية قبل التعامل معها.» Add the line that a disclaimer does not cure a licensable activity.
4. **Check before delivering:** the items tagged (CM) below.
5. **Sources:** cma.gov.sa (Rules PDF, CMA_N_3974, 3837, 4001, 4127, 4086, the commission PR); the Saudi Exchange notices and Foreign Ownership report; IRS treaty list and estate-tax page; ZATCA Zakaty news; SAMA peg paper. Then the secondary list: Argaam, Fortune, AGBI, Arab News, PwC, the law-firm notes. Record that saudiexchange.sa returned 403 and that the CMA Forex and FAQ 206 pages failed.

### New file: `references/business/company-ownership.md`

Scope: equity in unlisted LLCs, JSCs and SJSCs. It owns these rules. `operations.md` keeps setup, MISA, the CR Law and SVC. A new file is better than another `operations.md` section because that file is already long and centred on HR and admin.

1. **Defaults**
   - Model stakes (LLC) and shares (JSC/SJSC) separately. Date each transfer from CR registration or register entry, not from signing.
   - Put investor protections in the articles, not only the shareholder agreement.
   - Use the SJSC for VC.
   - Keep a 25% UBO register in KSA.
   - Store nationality for every holder.
2. **Decision guide**
   - Entity → unit, transfer mechanics, minimum capital, class availability (the table in this report).
   - Clause → statutory basis and approval threshold: drag and tag 90%; SJSC lock-up and compulsory transfer unanimous; conversion into redeemable unanimous; class variation by special assembly.
   - Ask the user when: the entity type is unknown; there is a foreign holder (MISA, CIT); the company is regulated (SAMA or CMA rules override); an heir is involved.
3. **Core knowledge**
   - Companies Law dates and the transition period.
   - Arts. 25, 59, 98/150/156, 108–117, 127(2), 128–131, 137, 151–154, 174, 178, 180–181.
   - Regulation caps (50% and 10%), marked **secondary-only** with the scope question.
   - Art. 112 register and 15-day filing; MoC e-service; Edaa optional service.
   - UBO Rules.
   - ESOP and options note; LLC limitation; OQAL Note and riba; VCPEA template; VC figures.
   - Crowdfunding (CMA equity and debt; SAMA lending pointer).
   - Family charter, faraid, Art. 174, waqf companies.
   - Privatization Law pointer; Nitaqat governs the workforce, not ownership (**inferred**).
4. **Check before delivering:** the items tagged (CO) below.
5. **Sources:** the Arabic CL on mc.gov.sa or the Bureau of Experts site; the English translation (gccbdi.org, MISA); MoC e-services; CMA_N_3862; law-firm notes (Nova Legal, GT, Gibson Dunn, CMS); OQAL; MAGNiTT. Record that MoC regulation pages and the MISA-hosted CL returned HTML or errors.

### Corrections to existing files

**`references/sectors/fintech.md`**
- **Defaults, bullet 1:** after "The CMA covers securities…", add "robo-advice (since 5 Mar 2026, only firms licensed for Managing Investments; **secondary-only**)". Add a pointer: "Stock trading, foreign access and outbound investing: `capital-markets.md`".
- **Decision guide**, row "Equity crowdfunding, robo-advice, investment app": change to "CMA authorisation: arranging (crowdfunding, including debt instruments and sukuk since Sep 2025, CMA_N_3862 **verify**); Managing Investments (robo-advice, framework of 5 Mar 2026); dealing (brokerage). FinTech Lab permit for models outside these."
- **Decision guide**, row "Debt crowdfunding (lenders fund businesses)": add "(SAMA lending platforms; crowdfunding of CMA debt instruments and sukuk is a CMA arranging activity)".
- **Core knowledge › Crowdfunding and investment:** replace the "CMA FinTech Experimental Permit: the route for robo-advice" bullet with the 2026 robo framework (strategy notification, 10-day algorithm testing, net-of-fee performance disclosure, SAR 6.41bn AUM at end-2025, all **secondary-only**). Add the debt-crowdfunding move (CMA_N_3862).
- **Check before delivering:** add "Robo-advice and portfolio apps sit with a Managing Investments licence holder."
- **Sources:** add Argaam 5 Mar 2026 and CMA_N_3862.

**`references/compliance/tax-einvoicing.md`** (owns all tax)
- **Core knowledge › Other taxes**, "Withholding tax" bullet: expand it to "5% on dividends to non-residents, reducible by treaty (payer may apply the treaty rate with a DTT form and residence certificate; PwC, reviewed Jul 2026; **secondary-only**)".
- **Other taxes:** add a "Capital gains (non-residents)" bullet: "20% on gains from Saudi shares; the seller notifies ZATCA and pays within 60 days; gains on Exchange-traded shares are exempt subject to conditions that conflict across sources (**secondary-only**, **verify** with ZATCA)".
- **Other taxes:** add a zakat sub-bullet on individuals: "Individuals' zakat is voluntary; ZATCA's Zakaty app covers stocks and funds (ZATCA, Mar 2024, **verify**). Companies' foreign investments follow Zakat Bylaws Arts. 44–47 (2024; **secondary-only**). Non-Saudi holders of listed shares fall under the zakat regulation per ZATCA's FAQ (**verify**)." Add a pointer to `capital-markets.md` for the trading-vs-investment fatwa split.
- **Check before delivering:** add "Non-resident dividends shown net of 5% WHT with treaty note; no capital-gains tax shown on Exchange trades without the conditions flag."

**`references/business/operations.md`**
- **Decision guide**, "Company setup?" bullet: add "Buying listed shares on the Saudi Exchange needs no MISA registration (`../sectors/capital-markets.md`). Equity, share classes, transfers and UBO: `company-ownership.md`."
- **Core knowledge › Company setup, Entity types:** add "single-owner LLC, JSC and SJSC are allowed; the JSC needs SAR 500k (Companies Law Art. 59, **verify**), the SJSC has no minimum (Art. 139, **verify**) and the LLC has none in the statute (**secondary-only**)".
- **Core knowledge › Small business and startups, "Entity for VC":** add the pointer "(share classes, ESOP, OQAL Note: `company-ownership.md`)".
- **Core knowledge › Finance basics, "Corporate bank accounts":** after "beneficial ownership details", add "(UBO Rules in force 3 Apr 2025; register kept in KSA; `company-ownership.md`)".
- **Check before delivering:** add "Ownership changes dated from CR registration (LLC) or register entry (JSC/SJSC), with the UBO register updated within 15 days."

**`references/sectors/real-estate.md`**
- **Non-Saudi ownership:** add one line: "Listed companies and funds: CMA controls (Jan 2026) limit Makkah and Madinah property to headquarters use unless no FSI holds shares and non-Saudi ownership stays ≤ 49% (**secondary-only**, Gibson Dunn; owner: `capital-markets.md`)."

**`references/core/sources.md`:** in the "Where to look first" table, change the row `| Capital markets | CMA |` to `| Capital markets, listed companies, investment licences | CMA (consultations on Istitlaa), Saudi Exchange (market notices, Foreign Ownership report), Edaa |`, and add a row `| Foreign investment registration | MISA |`. In Sources, add `CMA: https://cma.gov.sa/en ; Saudi Exchange: https://www.saudiexchange.sa`.

### `SKILL.md`

**Frontmatter description.** The current text has no investing or ownership trigger, so new rows would rarely fire. Append before "and Ramadan": "stocks, Tadawul, investing abroad or company ownership and shares;". Keep the whole description under the skill-creator length limits.

**References table.** Leave the existing `sectors/*.md` row as it is (it already routes fintech) and add two rows after it, so each topic has one router:

```
| Saudi stocks, Tadawul, IPOs, foreign ownership caps, investing abroad, finfluencer and investment content | `references/sectors/capital-markets.md` |
| Cap tables, share classes, share transfers, UBO registers, ESOPs, SAFEs, family-company equity | `references/business/company-ownership.md` |
```

Also extend the "Tasks often span files" line: "an investing app needs `references/sectors/capital-markets.md`, `references/sectors/fintech.md` and `references/compliance/tax-einvoicing.md`; a cap table needs `references/business/company-ownership.md` and `references/business/operations.md`."

**Before delivering.** Add one bullet:

```
- [ ] Investment or ownership content: CMA licence status checked for any named firm; foreign caps and pending CMA drafts carry "verify" with their date; no buy/sell calls without a licence; tax and zakat figures point to tax-einvoicing.md.
```

### New checklist items

Tags: (CM) `capital-markets.md`, (CO) `company-ownership.md`, (FT) `fintech.md`, (TX) `tax-einvoicing.md`.

```
- [ ] (CM) No "QFI" requirement or "swap-only" access for foreigners after 1 Feb 2026; the 10% non-resident and 49% aggregate caps stated with "verify" and the review flagged.
- [ ] (CM) Foreign eligibility modelled from nationality group (Saudi, GCC, other) plus residency (KSA, GCC, non-resident); FSIs handled separately; broker onboarding checked separately from legal eligibility.
- [ ] (CM) Company-specific foreign limit read from the Saudi Exchange Foreign Ownership report, not assumed to be 49%.
- [ ] (CM) Trading hours, price limits and the 0.155% commission cap match the current Saudi Exchange notice; no Ramadan session change assumed.
- [ ] (CM) Live quotes only under a Saudi Exchange market-data licence.
- [ ] (CM) Foreign brokers and apps never called "CMA-licensed" without a same-day register check; routes described via CMA-licensed institutions.
- [ ] (CM) CMA_N_4127 foreign-markets rules (50% initial margin, suitability, leveraged-ETF margin ban) checked for final status after 1 Nov 2026.
- [ ] (CM) US holdings: 30% dividend withholding (no US–Saudi treaty) and US estate tax above $60,000 mentioned where relevant.
- [ ] (CM) Crypto described as "not regulated or licensed in KSA" (2018 committee statement), not as "illegal" or "approved".
- [ ] (CM) Sharia labels name the screen (AAOIFI, S&P, MSCI, broker board) and date; purification shown; zakat tools offer trading vs investment methods.
- [ ] (CM) Unlicensed content is general education only; Arabic disclaimer present; IPO oversubscription not presented as quality.
- [ ] (CO) Stakes vs shares modelled per entity; transfer effective date = CR registration (LLC) or register entry (JSC/SJSC).
- [ ] (CO) Drag/tag clauses meet the 90% approval; SJSC lock-up and compulsory-transfer clauses had unanimous consent; investor protections are in the articles.
- [ ] (CO) Preferred plus redeemable ≤ 50% and treasury ≤ 10% flagged for counsel (scope unconfirmed for unlisted companies).
- [ ] (CO) Shareholders' register and UBO register kept in KSA; 15-day change filings and the annual UBO confirmation scheduled.
- [ ] (CO) ESOPs described as allotment promises or treasury pools, not "options"; convertibles checked for interest (riba); OQAL Note named as the local Sharia-adapted model.
- [ ] (CO) Inheritance transfers reference the court deed and faraid shares; co-heirs of an LLC stake name one holder.
- [ ] (FT) Robo-advice sits with a Managing Investments licence holder; CMA debt-instrument crowdfunding sits under arranging.
- [ ] (TX) Non-resident dividends net of 5% WHT; capital-gains exemption on Exchange trades flagged as conditional.
```

### Gaps to record rather than fill

List these under the new files' unverified sources until they are sourced:

- official traded-value split by investor type;
- the Nomu index name and the sukuk and debt-market structure;
- corporate-action and dividend conventions, lot sizes, and the ISIN format;
- KYC document lists for non-resident individuals, and which brokers onboard them;
- SAMA rules on outward transfers;
- retail CFD leverage limits;
- spot-bitcoin ETF access through Saudi brokers;
- ZATCA guidance on ESOPs;
- golden shares and PIF ownership patterns;
- the Commercial Pledge Law mechanics for share pledges;
- whether the 2023 regulations required UBO data before April 2025.
