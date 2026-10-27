# Saudi online and digital behaviour (as of 24 Oct 2026)

How to read these notes:

- **Scope.** Research covered only what the repo references (`references/business/marketing.md`, `content-production.md`, `localization/search-and-discovery.md`, `digital-product-launch.md`) and the `Saudi culture and differences 2026/` notes do not already cover or source.
- **Labels.** Each claim carries a label and a date:
  - **verify**: from a primary source, but check before quoting.
  - **secondary-only**: seen only through news or aggregator coverage, not the primary document.
  - **unverified**: a single weak or indirect source.
  - **inferred**: my reasoning, not a source.
  - **vendor claim**: marketing or a company's self-report.
  - **de facto** and **product default**: practice or a design default, not measured data.
- **Two main datasets, which measure different things. Do not merge them.**
  - **CST, *Saudi Internet 2025*:** a survey of internet users, reporting share who *use* each platform. The data is 2025; the report came out around Jul–Aug 2026. I could not open the PDF (the CST page returned only navigation), so every CST figure below comes from press coverage and is **secondary-only**.
  - **DataReportal / Kepios, *Digital 2026: Saudi Arabia*:** platform **ad-reach** figures, data from late 2025 (Oct 2025 for some). Ad reach counts targetable accounts, not unique active people. It can exceed population and includes non-Saudi residents.
- **Population.** About 45% of residents are non-Saudi (marketing.md). Most datasets below cover all residents unless they say "Saudis". SCOP surveys cover Saudi citizens only.

---

## 1. Platform usage 2025–2026 by age and gender, time spent, peak hours (incl. Ramadan)

### Takeaway
WhatsApp is near-universal, at about 90–94% of internet users. Snapchat comes second and leads among women (88% of women vs 80% of men in CST 2025). TikTok and YouTube follow at roughly 70–80%, with YouTube skewed male. Instagram is used by only about 40% in the CST survey, though its ad reach is about 52%. X is the one major platform losing reach (−6.8% YoY). Heavy use is the norm: 61% of users are online 7+ hours a day. CST puts the daily peak at **21:00–23:00**, the busiest weekday at **Friday** and the busiest month at **March**, the month Ramadan 2025 fell in.

### Cited Findings

**Overall connectivity**

- Internet penetration figures (the methods differ, so the numbers do not conflict):
  - CST: 99.6%, data 2025 [unverified] — [MIT Sloan ME headline](https://www.mitsloanme.com/article/ai-adoption-doubles-as-saudi-internet-penetration-reaches-99-6/) (page returned HTTP 500 on fetch; headline from search result). Arrajol reports CST's *smartphone* use as exactly 99.6%, so the headline may have relabelled the device figure as penetration. Use DataReportal's 99.0% as the verified figure.
  - DataReportal: 34.4M users, 99.0% (Kepios caps at 99%), Oct 2025 [verify] — [DataReportal Digital 2026 KSA](https://datareportal.com/reports/digital-2026-saudi-arabia).
- Mobile connections are 48.7M, 140% of population, late 2025, from GSMA Intelligence [verify] — [DataReportal](https://datareportal.com/reports/digital-2026-saudi-arabia).
- Median mobile download speed:
  - Ookla via DataReportal: 194.49 Mbps, end-2025, cellular only [verify] — [DataReportal](https://datareportal.com/reports/digital-2026-saudi-arabia).
  - CST: 216 Mbps [secondary-only] — [Middle East AI News, 19 Jul 2026](https://www.middleeastainews.com/p/45-of-saudi-internet-users-now-use).
  - Mobile data use is 53 GB per month, about 3x the global average (CST 2025) [secondary-only] — same source.
- Social media user identities: 38.6M, Oct 2025, split 39.1% female / 60.9% male [verify] — [DataReportal](https://datareportal.com/reports/digital-2026-saudi-arabia).
  - This number equals TikTok's 18+ ad reach exactly. Kepios says the count "may sometimes only factor users of the social media platform that has the largest active audience". In effect it is TikTok's ad audience, not a count of people [verify, inferred].

**CST *Saudi Internet 2025*: share of internet users who use each platform** [secondary-only; Arrajol, 27 Aug 2026; Sabq] — [Arrajol](https://www.arrajol.com/content/407416/%D9%85%D9%86%D9%88%D8%B9%D8%A7%D8%AA/%D8%AA%D9%82%D8%B1%D9%8A%D8%B1-%D8%A5%D9%86%D8%AA%D8%B1%D9%86%D8%AA-%D8%A7%D9%84%D8%B3%D8%B9%D9%88%D8%AF%D9%8A%D8%A9-2025-%D9%8A%D9%86%D8%B4%D8%B1-%D8%AA%D9%81%D8%A7%D8%B5%D9%8A%D9%84-%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85-%D8%A7%D9%84%D9%85%D9%86%D8%B5%D8%A7%D8%AA-%D9%88%D8%B9%D8%AF%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%B9%D8%A7%D8%AA); [Sabq](https://sabq.org/article/tG81duS)

| Platform | Men | Women | Note |
|---|---|---|---|
| WhatsApp | 94.4% | 90.4% | #1 |
| Snapchat | 80.2% | 88.2% | #2; women ahead |
| TikTok | 76.5% | 77.6% | near parity |
| YouTube | 81.1% | 68.8% | men ahead |
| Instagram | 39.5% | 42.4% | 5th |

- X, Telegram, LinkedIn, Discord and Facebook figures and age breakdowns were not in the coverage I could reach (see Gaps).
- **Voice and video calling apps** are used by 89.7% of users. Snapchat leads calling at 72.4%, then FaceTime at 17.3% and Telegram at 11.9% (CST 2025) [unverified: search snippet only, page not fetched; WhatsApp's absence suggests the category definition is unclear] — [Sada Tabuk](https://www.sada-tabuk.com/?p=356819).
- **Most-visited websites (CST 2025), in order:** Wikipedia, YouTube, Instagram, the Ministry of Education site, WhatsApp, Absher, ChatGPT [secondary-only] — [Arrajol](https://www.arrajol.com/content/407416/).

**DataReportal ad reach, late 2025** [verify; ad audiences, not users] — [DataReportal](https://datareportal.com/reports/digital-2026-saudi-arabia)

| Platform | Ad reach | % pop. | F / M | Change |
|---|---|---|---|---|
| TikTok (18+) | 38.6M | 154.3% of 18+ (flagged implausible by Kepios) | 39.1 / 60.9 | +5.81M (+17.7%) end-2024 → late-2025 |
| YouTube | 27.5M | 79.2% | 41.0 / 59.0 | +1.1% |
| Snapchat | 25.3M | 72.9% (89% of 18+) | 43.5 / 55.5 | +4.1% |
| Instagram | 18.2M | 52.4% | 41.1 / 58.9 | +13.8% |
| Facebook | 17.7M | 50.8% | 22.9 / 75.7 | +17.3% |
| X | 15.0M | 43.1% | 38.5 / 61.4 | **−1.10M (−6.8%)** |
| LinkedIn | 12.0M members | 34.6% | 24.7 / 75.3 | +9.1% (registered members, not active users) |
| Messenger | 11.1M | 32.0% | 21.6 / 78.4 | +10.4% |
| Reddit | 1.70M | 4.9% | — | +117% (flagged as unusual) |
| Threads | 1.55M | 4.5% | — | — |

- The male skew in ad reach mostly reflects the male-heavy expat population.
  - Facebook (76% male) and Messenger (78% male) skew furthest. This fits the marketing.md view that Facebook is an expat channel [inferred].
  - CST survey data shows women using Snapchat and TikTok at or above men's rates.

**Time spent and peaks (CST 2025)** [secondary-only] — [Arrajol](https://www.arrajol.com/content/407416/)

- **Time online per day:** 61.3% are online 7+ hours, 34.1% 3–6 hours, 4.6% under 3 hours.
- **Peaks:**
  - Daily peak: **21:00–23:00**.
  - Busiest weekday: **Friday**.
  - Busiest month: **March**.
- **Where people go online:** on the move 84%, at home 77.5%, at work 41.4%.
- **Devices:** smartphone 99.6%, computer 47.4%, tablet 39.2%, other (watch, console) 30.7%.

**Other sources**

- **Older daily-use benchmark (Arab Youth Survey 2022, ages 18–24, Saudi sample):** WhatsApp 98% daily, Snapchat 84% daily. Facebook daily use fell from 82% to 55% over two years [secondary-only; 2022, dated] — [Arab News PK](https://www.arabnews.pk/node/2167336).
- **Snap Saudi user counts** (20–25M "daily users" and the like) appear only on agency and SEO blogs. They are not Snap disclosures [vendor claim / unverified]. Examples:
  - [adselams](https://adselams.com/en/why-snapchat-ads-ksa-still-rule-saudi-market-2026/)
  - [ekoinnovations](https://ekoinnovations.com/blog/snapchat-ads-saudi-arabia-2026)
- **Snap global context:** a third-party roundup cites 971M MAU and 493M DAU for Q2 2026. Sources disagree on the quarter, and there is no Middle East breakout [secondary-only] — [socialpilot](https://www.socialpilot.co/blog/snapchat-statistics).

### Inferences

- **Peak timing in marketing.md.** marketing.md says "Thursday night and evenings (~20:00–01:00) are peak".
  - CST 2025 data gives the peak hour block as 21:00–23:00 and the busiest day as **Friday**.
  - Suggested update: "evenings, peaking 21:00–23:00; Friday the busiest day; Thursday night and the weekend strong."
  - Keep the late-night tail (to ~01:00) as **de facto**. CST does not report it.
- **Ramadan peak.** In 2025 Ramadan ran from about 1 to 30 March, so CST's "busiest month = March" very likely reflects Ramadan usage.
  - This is the only measured, Ramadan-linked usage datum found. It supports, but does not quantify, the existing "after iftar to late night" guidance [inferred].
  - Ramadan hourly curves were not found.
- **Instagram.** Instagram is weaker in Saudi use (about 40% of users, CST) than ad reach (52%) suggests. Treat it as mid-tier for Saudis, stronger for expats and women's lifestyle niches [inferred].
- **Women.** For women-targeted consumer reach, Snapchat is the measured #1 social platform after WhatsApp (CST 2025) [secondary-only data; inference on targeting].
- **X decline.** X's reach decline is now measured (−6.8% YoY). This matches marketing.md's "influential but declining in reach".

### Gaps

- **Missing CST figures.** The CST PDF itself could not be opened. Still missing from it:
  - X, Telegram, LinkedIn and Discord usage.
  - Age breakdowns per platform.
  - Any Ramadan or hourly curves.
- **Saudi daily-use figures from Snap.** No Snap-published Saudi DAU or reach figure was found for 2025–26. Snap's Saudi numbers circulate only through agencies.
- **Discord, Telegram usage, LinkedIn by age.** No reliable Saudi data found.
- **Daily time per platform** (minutes per day on TikTok and so on) for KSA. Not found; DataReportal's Saudi page has no time-spent figures.

---

## 2. Content consumption: formats, podcasts, Arabic vs English, streaming, gaming and esports

### Takeaway

- **Gaming.** The best primary data is SCOP's Jan 2026 survey of Saudi adults. 52% played a game in the past 12 months: 60% of men, 45% of women and 72% of 18–34s. PlayStation and smartphones are the main devices. **Language: 60% prefer both Arabic and English, 27% Arabic, 12% English.** TikTok is the top platform for discovering games.
- **Podcasts.** The boom is real, but measured by platform view counts, not audited listener surveys.
- **Streaming.** Shahid leads MENA subscription video, and in Jul 2025 Netflix and Shahid launched a joint bundle in KSA.

### Cited Findings

**Gaming: SCOP *Electronic Gaming Survey 2025***

All figures in this subsection are [verify; primary] from the same source: [SCOP landing page](https://scop.sa/en/egaming2025/); [PDF](https://scop.sa/wp-content/uploads/2026/01/eGaming-english-1-1.pdf).

- **Method:** n=1,098 Saudi mobile users aged 18+, sampled online through a probability panel and RDD. Published 22 Jan 2026, fieldwork 2025.
  - The landing page gives the margin of error as ±2.6%. The PDF says ±2.06% in one place and ±2.6% in another.
- **Who played a game in the past 12 months:** 52% overall.
  - By gender: men 60%, women 45%.
  - By age: 18–34 72%, 35–49 38%, 50+ 24%.
  - By region: 43% (Qassim) to 56% (Madinah).
- **Self-identification:** 48% of players call themselves "gamers" (men 56%, women 36%; 18–34 57%, 35–49 about 27%, 50+ 23%).
- **Devices:**
  - Devices used: PlayStation 63%, smartphone 62%, PC 30%, tablet 19%, Xbox 12%.
  - Preferred device: PlayStation 38%, smartphone 26%, PC 22%.
  - Men prefer PlayStation (33%); women prefer smartphones (37%).
- **How they play:**
  - 78% mostly play online; 50% mostly play with others.
  - 37% mostly play paid games, 35% free, 25% free with in-app purchases.
- **Weekly play time:** 49% play 0–7 hours, 20% 8–14 hours, 10% 15–21 hours, 5% 22–28 hours, 16% 29+ hours.
- **Monthly spending:**
  - 35% spend nothing, 23% under SAR 50, 21% SAR 50–150, 11% SAR 151–250, 6% SAR 251–350, 5% over SAR 350.
  - So 65% spend something each month; SCOP's headline rounds this to "about 7 in 10 pay monthly".
- **Top titles:** EA Sports FC 14%, Call of Duty 11%, PUBG 7%, then PUBG Mobile, Roblox, Elden Ring and Fortnite at 4% each. Baloot 2% and Tarbeea 1% are local card games.
- **Streaming their play:** 13% of gamers stream. Of those, Twitch 30%, YouTube 23%, Kick 16%.
- **Preferred play language: Both 60%, Arabic 27%, English 12%.**
- **How players choose games:** personal research 33%, family and friends 26%, social media 26%.
  - Top discovery platforms: **TikTok 35%**, YouTube 25%, Snapchat 15%, WhatsApp 9%, X 9%, Instagram 5%.
- **Attitudes:**
  - 65% say gaming has a positive effect on society.
  - 82% are interested in suggesting locally themed games. Suggested themes include AlUla, Diriyah, unification history and customs.
- **Other gamer-share figures conflict with SCOP and are older or loosely sourced:**
  - 23.5M gamers, about 67% of population, PwC (no date in snippet; includes residents and all ages) [secondary-only] — [PwC ME](https://www.pwc.com/m1/en/media-centre/articles/saudi-arabia-economic-potential-in-the-gaming-and-esports.html).
  - "89% are gamers", attributed to a regulator official [unverified] — [PocketGamer.biz](https://www.pocketgamer.biz/89-of-the-saudi-arabian-population-are-gamers-what-does-that-mean-for-the-future-of-the-saudi-and-wider-mena-games-industry/).
  - Savvy Games CEO: "70% are already gamers" [vendor claim] — [GamesBeat](https://gamesbeat.com/why-saudi-arabias-savvy-gaming-group-is-diving-into-esports-and-games/).
  - The gap with SCOP is mostly definitional. SCOP asks adult Saudis about the last 12 months; the others count all ages and residents with broad definitions [inferred].

**Podcasts and Thmanyah**

- Thmanyah's episode "Secrets to Thriving Relationships" was recognised by Guinness as the most-viewed podcast episode on YouTube [secondary-only; Arab News]. Sources differ on the count:
  - Arab News reports about 110–113M views, with 74% of views from outside KSA and the core audience aged 25–34 — [Arab News](https://www.arabnews.com/media/saudi-podcast-episode-becomes-most-watched-on-youtube-globally-2569904).
  - RadioInfo Asia — [RadioInfo Asia](https://radioinfo.asia/news/saudi-arabian-podcast-breaks-record-for-most-audience/).
- "More than 351M listeners and viewers across the network" is cumulative, not unique [vendor claim / secondary-only, Apr 2026] — [Saudi Streets](https://saudistreets.com/2026/04/15/thmanyah-saudi-podcast-company-arabic-media-empire/).
- Carnegie (Jun 2025) analyses how Saudi podcasts handle political constraints. Fnjan is the established flagship; other shows draw around 120k YouTube views per episode [secondary-only] — [Carnegie](https://carnegieendowment.org/research/2025/06/saudi-arabia-podcasts-media-political-constraints).
- **Older listening data:** 67% of Saudi podcast listeners listen at least weekly (2021 study) [secondary-only; dated] — [Arab News](https://www.arabnews.com/media/new-report-explores-podcast-consumption-in-saudi-arabia-1960016).
- **Video-first podcasts:** Saudi podcasts are consumed largely as video on YouTube; that is where the records are counted. Sounds Profitable notes the small Arabic catalogue concentrates listeners on a few shows [secondary-only] — [Sounds Profitable](https://soundsprofitable.com/insights/saudi-arabias-podcast-boom-breaking-records-and-boosting-brands/).

**Streaming**

- **Omdia (MENA, not KSA-only):** Shahid 4.4M subscribers, YouTube Premium 3.7M, Netflix 3.0M [secondary-only, ~2025] — [Broadband TV News, 13 May 2025](https://www.broadbandtvnews.com/2025/05/13/svod-growth-to-take-mena-streaming-market-past-1-5-billion-in-2025/).
  - Al-Monitor puts Shahid's paying base at about 5M (+25.6%) [secondary-only] — [Al-Monitor, Jul 2025](https://www.al-monitor.com/originals/2025/07/netflix-teams-mbcs-shahid-saudi-arabia-end-streaming-wars).
- **Netflix + Shahid bundle:** launched in Saudi Arabia in Jul 2025 through MBC, with about 21% savings vs separate subscriptions. It is the first such bundle in the region [verify] — [The National, 28 Jul 2025](https://www.thenationalnews.com/arts-culture/film-tv/2025/07/28/netflix-and-mbcs-shahid-team-up-for-first-joint-subscription-in-middle-east/); [Arab News](https://www.arabnews.com/node/2609855/media).
- **KSA subscriber estimates** (FlixPatrol: Netflix about 1.95M Dec 2025, Shahid about 1.75M Dec 2024) are third-party modelled estimates [unverified] — [FlixPatrol](https://flixpatrol.com/streaming-service/netflix/subscribers/saudi-arabia/).
- **YouTube** is the #2 most-visited site in KSA (CST 2025) and used by 81% of men and 69% of women [secondary-only] — [Arrajol](https://www.arrajol.com/content/407416/).

**Arabic vs English**

- **Top search terms (CST 2025), in order:** "Translator", "Absher", "Noor" (the Ministry of Education school system), "Translation" [secondary-only] — [Arrajol](https://www.arrajol.com/content/407416/).
- **Gaming:** a majority of Saudi gamers (60%) want both Arabic and English; 27% Arabic-only, 12% English-only (SCOP 2025) [verify] — [SCOP PDF](https://scop.sa/wp-content/uploads/2026/01/eGaming-english-1-1.pdf).

### Inferences

- **Bilingual default.** "Both" is the modal language preference among gamers. Combined with "Translator" as the #1 search term, this supports a **bilingual toggle** default rather than Arabic-only or English-only.
  - Arabic must be first-class, but many users move between the two languages [inferred from SCOP + CST].
- **Gaming audience.** PlayStation is as important as mobile for Saudi male gamers. Gaming is not "mobile-only" in KSA. Women and over-35s skew to mobile [inferred from SCOP].
- **Game discovery.** TikTok, YouTube and Snapchat lead game discovery, ahead of gaming sites. Creator content on short video is the main route [inferred].
- **Long-form audience.** The podcast boom shows long-form talk video (60–180 min) has a large Saudi audience on YouTube. This tempers a "short video only" reading of content-production.md: short for reach, long-form for depth and trust [inferred].

### Gaps

- **Arabic vs English, general content.** No 2025–26 survey found of general content-language preference (outside gaming). The Arab Youth Survey 2025 Saudi results could not be found.
- **Podcasts.** No audited 2025–26 survey of Saudi podcast listening (reach, frequency, platform split).
- **Esports World Cup 2026 venue.** marketing.md says the event moved from Riyadh to Paris; not re-verified in this pass.
- **Streaming.** No official KSA-only subscriber counts for Shahid, Netflix or OSN+. OSN+ data not found.
- **Preferred formats.** No measured share of time on short-form vs long-form video for KSA.

---

## 3. Online privacy behaviour (names, women's photos, family privacy, location and data, private accounts)

### Takeaway
Peer-reviewed evidence exists, but it is **old (2011–2019) and from small qualitative samples**. It shows some Saudi women participants managing visibility through privacy settings, nicknames, non-face profile pictures and separate accounts, driven by concern about family reputation, "context collapse" and blackmail. Report it as findings of specific studies, not as a generalisation. No 2024–26 survey was found.

### Cited Findings

- **Alsaggaf 2019 (ethnographic study of Saudi women on Facebook):** many participants did not use personal photos as profile pictures. They used posters, family photos, body parts or default images, and managed different imagined audiences [verify; 2019, small sample] — [Wiley, EJISDC](https://onlinelibrary.wiley.com/doi/full/10.1002/isd2.12070).
- **Young Saudi women in another study:** reported using nicknames, hiding their images and using first names only, so they could not be traced to their families [secondary-only via search snippet; older study] — [ResearchGate](https://www.researchgate.net/publication/250310681_Saudi_females_on_Facebook_An_ethnographic_study).
- **Exploratory study (about 2017; 16 interviewees plus a focus group of 10):** participants were concerned about privacy and blackmail, knew how to use privacy settings, and linked sharing an address or school to blackmail risk [secondary-only; tiny sample] — [ResearchGate](https://www.researchgate.net/publication/313368147_An_Exploratory_Study_of_Attitudes_Towards_Privacy_in_Social_Media_and_the_Threat_of_Blackmail_The_Views_of_a_Group_of_Saudi_Women).
- **Abokhodair (Arab Gulf, about 2016):** photos carry more weight than text. An image spread beyond its intended audience can harm a user's and family's reputation [secondary-only] — [arXiv 1604.03626](https://arxiv.org/pdf/1604.03626).
- **Legal backdrop (already in repo notes):** the Public Decency rules on photographing people without consent, and the Anti-Cyber Crime Law — see `../Saudi culture and differences 2026/content_adaptation_pitfalls.md` and `../Saudi culture and differences 2026/everyday_norms_identity.md` in `Saudi culture and differences 2026/`.

### Inferences

- **Product defaults** [product default; inferred from the studies above plus the existing legal notes]:
  - Make profiles private-by-default or audience-selectable.
  - Make the profile photo optional, with a non-face avatar allowed.
  - Do not require real full names in public display.
  - Never auto-tag people or publish location.
  - Ask before exposing contacts.
- **Women's visibility varies widely.** Many Saudi women are highly visible creators. Others keep tight audience control. Offer controls; do not assume either behaviour.
- **Snapchat's appeal** among women (88% use) plausibly relates to its closed-audience, ephemeral design. This is a plausible link, not a measured cause [inferred].

### Gaps

- No 2024–26 representative survey on the questions below:
  - real-name vs pseudonym use
  - women's profile-photo choices
  - private-account rates
  - attitudes to sharing location
  - attitudes to PDPL data
- **Not found:** X anonymity rates for KSA, and figures on family-account sharing.

---

## 4. Reviews and social proof (where, response expectations, MoC complaints, public complaints on X)

### Takeaway
The measured, official complaint channel is the Ministry of Commerce «بلاغ تجاري» app and the 1900 hotline. It handled **210,901 reports in Q3 2026, averaging about 36 hours, with e-stores the largest category (101,657)**. I found no measured Saudi data on where people read or write reviews, or on expected response times from brands.

### Cited Findings

- **MoC Q3 2026:** about 210,901 commercial reports handled, average handling time about 36 hours, online stores the top category at 101,657. About 15,744 reports were reopened; the source puts this at 0.7% of the total, but 15,744 is about 7.5% of 210,901, so verify which figure is right [secondary-only, Oct 2026] — [Sabq](https://sabq.org/article/7omswt4); [Slaati, 20 Oct 2026](https://slaati.com/2026/10/20/p2874618.html); [Ajel](https://ajel.sa/local/5ft9hunw2).
- **MoC Q2 2026:** more than 137k reports and more than 151k inspection visits. A report is not proof of a violation [secondary-only] — [Saudi Nabd](https://saudinabd.com/local/2708/75679/).
  - The same article says e-store reports "exceeded 166k in Q2 2025". That conflicts in scale with the 2026 e-store figure, so it may be a misreport [unverified].
- **AI triage:** MoC says AI "smart classification" sorted 70% of reports (more than 82k) [secondary-only] — [Akhbaar24](https://www.akhbaar24.com/%D8%A7%D9%82%D8%AA%D8%B5%D8%A7%D8%AF/%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1-%D8%A7%D9%84%D8%A7%D8%B5%D8%B7%D9%86%D8%A7%D8%B9%D9%8A-%D9%8A%D8%B5%D9%86%D9%81-70-%D9%85%D9%86-%D8%A7%D9%84%D8%A8%D9%84%D8%A7%D8%BA%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%AC%D8%A7%D8%B1%D9%8A%D8%A9-%D8%A8%D8%AF%D9%82%D8%A9-772949).
- **How to file:** the «بلاغ تجاري» app or the unified number 1900. Free, with a stated service target of 7 working days. One outlet totals about 443k reports processed in 2026 so far [secondary-only, Egyptian expat outlet] — [Al-Masry in Gulf](https://www.almasryingulf.com/%D9%85%D8%B9%D8%A7%D9%84%D8%AC%D8%A9-443-%D8%A3%D9%84%D9%81-%D8%A8%D9%84%D8%A7%D8%BA-%D8%AA%D8%AC%D8%A7%D8%B1%D9%8A-%D8%A8%D8%A7%D9%84%D8%B3%D8%B9%D9%88%D8%AF%D9%8A%D8%A9-%D9%81%D9%8A-2026-%D9%83/).
- **Already covered elsewhere:** review legality (negative factual reviews are lawful; defamation risk under the Anti-Cyber Crime Law) and WhatsApp service response — `../Saudi culture and differences 2026/everyday_norms_identity.md` §5.

### Inferences

- **Complaint escalation.** Customers have a fast, free, state-backed channel. With e-commerce the top category, an unresolved delivery or refund complaint can escalate to MoC within days. Brands should resolve faster than MoC's ~36-hour average [inferred].
- **Response-time guidance.** content-production.md's "acknowledge publicly within hours, move to DM or WhatsApp" stays a **product default**. No measured expectation was found to replace it.

### Gaps

- **No measured data on:**
  - share of Saudis reading or writing reviews on Google Maps, app stores, X, TikTok or Snap
  - review volumes
  - expected brand response times
- **X complaint dynamics:** no measured data (e.g. share of complaints first aired on X).
- **Full-year MoC totals for 2025:** not found.

---

## 5. Mobile behaviour (iOS vs Android, devices, app vs web, super-apps, notifications, voice notes, keyboards and Arabizi)

### Takeaway
KSA is roughly an **iOS/Android 50/50 market** (StatCounter, Sep 2026: iOS 51.6%, Android 48.4%). Smartphones are near-universal (99.6%). The other questions (super-apps, notifications, voice notes, Arabizi) have no measured Saudi data.

### Cited Findings

- **Mobile OS share, Sep 2026:** iOS 51.6%, Android 48.37% [verify; web-traffic based] — [StatCounter OS share KSA](https://gs.statcounter.com/os-market-share/mobile/saudi-arabia).
  - StatCounter's **vendor** pages swing widely: Apple 31–52% between Jun and Sep 2026, because of a large "Unknown" bucket. Do not read vendor share as OS share [verify] — [StatCounter vendor](https://gs.statcounter.com/vendor-market-share/mobile/saudi-arabia).
  - **Samsung** is consistently the #2 vendor at about 13–16%, with Xiaomi, Vivo and Honor behind it [secondary-only] — same source.
- **Device use (CST 2025):** smartphone 99.6%, computer 47.4%, tablet 39.2%; 84% go online while on the move [secondary-only] — [Arrajol](https://www.arrajol.com/content/407416/).
- **Speeds and data:** mobile median of 194–216 Mbps and 53 GB per month per user (see §1). Heavy video in apps is not bandwidth-constrained for most users [inferred from cited data].

### Inferences

- **Device testing.** Test both iOS and Android equally. Many high-value users are on iPhone, so Sign in with Apple and Apple Pay matter. The mid-range Android checklist item in digital-product-launch.md stays valid [inferred].
- **Web as a channel.** About 47% use a computer, so desktop web is a secondary but real channel, mainly for work, government and education. Wikipedia, the MoE site and Absher are among the top sites [inferred].

### Gaps

- **No measured Saudi data found on:**
  - app vs mobile-web preference
  - super-app usage (e.g. STC Pay/urpay, Jahez, HungerStation as multi-service apps)
  - notification tolerance or opt-out rates
  - WhatsApp voice-note frequency
  - Arabic vs English keyboard use
  - Arabizi prevalence

  Keep the existing practitioner statements in search-and-discovery.md (Arabizi, voice search) labelled **de facto / unverified**.

---

## 6. AI adoption (usage, trust, Arabic AI)

### Takeaway
CST's 2025 data shows **45.2% of Saudi internet users use AI tools**, up from 21.5% in the 2024 edition. Women use AI more than men (52.8% vs 39.4%), and use falls steeply with age. The main use is information search (80.8%). ChatGPT is the most-downloaded AI app. The Saudi Arabic-first app HUMAIN Chat (ALLaM 34B, launched Aug 2025) ranks only **10th**.

### Cited Findings

**CST *Saudi Internet 2025*: AI use** [secondary-only; Middle East AI News, 19 Jul 2026 (AI-assisted article); Saudi Gazette] — [Middle East AI News](https://www.middleeastainews.com/p/45-of-saudi-internet-users-now-use); [Saudi Gazette](https://saudigazette.com.sa/article/663089) (paywalled; headline only); [Saudi Gazette on X](https://x.com/Saudi_Gazette/status/2078872492555509880)

- **Overall:** 45.2% use AI tools, vs 21.5% in the 2024 report.
- **By gender:** women 52.8%, men 39.4%.
- **By age:** 10–19 58.4%, 20–29 55.7%, 50–59 27.4%, 60–74 14.8%.
- **Purposes (share of AI users):**

  | Purpose | Share |
  |---|---|
  | Information search | 80.8% |
  | Idea generation | 40.1% |
  | Study | 37.7% |
  | Image, video or presentation creation | 25.7% |
  | Work tasks | 17.3% |
  | Writing | 14.3% |
  | Programming | 13.5% |

- **Most-downloaded AI apps, in order:** ChatGPT, Google Gemini, DeepSeek, Grok, Microsoft Copilot … **HUMAIN 10th**.
- **ChatGPT on the web:** ChatGPT is the 7th most-visited website in KSA (CST 2025) [secondary-only] — [Arrajol](https://www.arrajol.com/content/407416/).

**HUMAIN Chat**

- Launched 25 Aug 2025 on ALLaM 34B, at first available only in Saudi Arabia. Features include Arabic speech input across dialects, Arabic–English switching and web search [verify] — [Saudi Gazette](https://saudigazette.com.sa/article/654444/SAUDI-ARABIA/HUMAIN-launches-Arabic-first-AI-app-HUMAIN-Chat-powered-by-ALLAM-34B); [Middle East AI News](https://www.middleeastainews.com/p/humain-chat-live-allam-34b-llm); [Fast Company ME](https://fastcompanyme.com/news/saudi-arabia-launches-humain-chat-first-arabic-conversational-ai-app/).
- No download or user figures have been published for HUMAIN Chat.

### Inferences

- **What users expect from AI.** AI is mainly a search replacement for Saudi users, so AI features should answer factual questions in Arabic with sources [inferred].
- **Young and female audiences.** Younger and female users are the heaviest AI adopters. AI features in consumer apps aimed at these groups will meet an already-familiar audience [inferred].
- **Arabic AI and global tools.** Local Arabic AI has not displaced global tools: HUMAIN is 10th by downloads. Do not assume users prefer a "Saudi AI" for its own sake; quality and dialect handling decide [inferred].

### Gaps

- **Trust in AI:** no Saudi measured data on trust, accuracy concerns or willingness to share data with AI found in this pass (Ipsos and KPMG trust studies not reached).
- **SDAIA "Year of AI 2026":** programmes and metrics not researched in this pass. Treat as **unverified** until sourced.
- **AI tool use shares:** no share-of-users figure per tool (only download rank).

---

## 7. Government digital behaviour (Absher, Tawakkalna, Nafath)

### Takeaway
Government apps are mass-scale, daily-life infrastructure:

- **Absher:** 448M transactions in 2025, with 32M+ individual beneficiaries and 28M+ digital IDs.
- **Search and web traffic:** "Absher" is the #2 search term and Absher the #6 most-visited site in KSA.

These services set users' baseline expectations for identity verification and service completion.

### Cited Findings

- **Absher in 2025:**
  - 448,243,708 transactions in total: 417.4M Absher Individuals, 30.9M Absher Business.
  - Beneficiaries: more than 32M individuals and more than 1.8M businesses.

  [secondary-only; MOI via Saudi Gazette, early 2026] — [Saudi Gazette](https://saudigazette.com.sa/article/661351/saudi-arabia/ministry-of-interiors-absher-records-over-448-million-digital-transactions-in-2025)
- **Absher monthly volume:** about 33M "Absher Individuals" operations in Jun 2025 alone [secondary-only] — [Saudi Gazette](https://saudigazette.com.sa/article/653475/SAUDI-ARABIA/Absher-processed-over-35-million-transactions-in-June-2025).
- **Absher digital IDs:** more than 28M issued [secondary-only, 2025] — [Zawya](https://www.zawya.com/en/business/technology-and-telecom/over-28mln-digital-identities-issued-via-absher-saudi-ministry-hzw1094y); [ID Tech](https://idtechwire.com/saudi-arabias-absher-platform-reaches-28-million-digital-identities-milestone/).
- **Absher in search and web traffic (CST 2025):** "Absher" is the #2 search term after "Translator", and the Absher portal is the #6 most-visited site [secondary-only] — [Arrajol](https://www.arrajol.com/content/407416/).
- **Tawakkalna:** 13.3M active users and 4.4B monthly transactions, per an official's statement [unverified; seen only as an X-post excerpt, Sep 2026] — [Saudi Gazette on X](https://x.com/Saudi_Gazette/status/2095066701767577960).
- **Nafath:** the MOI says more than 500 government and private entities use Nafath through Absher digital identities [secondary-only] — [Saudi Gazette](https://saudigazette.com.sa/article/661351/saudi-arabia/ministry-of-interiors-absher-records-over-448-million-digital-transactions-in-2025).

### Inferences

- **Users already know Nafath and Absher.** Most adult residents have used Absher-backed identity, so a "verify with Nafath" step is familiar, not a hurdle. This supports digital-product-launch.md's guidance to use Nafath where identity assurance is needed [inferred].
- **Government apps set the bar.** Users who renew IDs, licences and permits in-app will expect private-sector flows to be equally fast and fully online [inferred; no satisfaction survey found].
- **Absher in AI and agent features.** "Absher" as a top search term means Saudi users often search for government procedures. AI and agent features should route government-procedure questions to official sources [inferred].

### Gaps

- **Missing official figures:**
  - an official 2025 Nafath authentication total (the "4.2M requests per day" figure circulates only on unsourced aggregator sites, so it is not used)
  - Tawakkalna figures from the original article
- **No user trust or satisfaction survey found** for Absher, Tawakkalna or Nafath (DGA indices not reached).
