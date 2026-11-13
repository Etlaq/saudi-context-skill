# Search and discovery

How Saudi users find things: Arabic search behaviour, SEO for Saudi sites, app-store discovery, in-site search, domains. Ad and listing copy lengths: `references/language/copywriting.md`; RTL layout: `references/localization/arabic-ui.md`.

## Defaults

1. **Research keywords in both scripts and both registers.** Saudis search in MSA-ish Arabic, Saudi spoken Arabic, English, and Arabizi; product and brand names often in English. A keyword list has all four where they occur.
2. **Fold spelling variants at search time, never in stored text.** Show and store the original; normalise only the index and the query (below).
3. Give Arabic pages their own URL, title, description and structured data, with `hreflang` links to the English page.
4. Choose discovery channels from audience research and current traffic data. Check Google search, app stores, Snapchat, TikTok and Google Maps where relevant; verify current usage before setting priorities.
5. **Local signals:** Arabic content written natively, SAR prices VAT-inclusive, a Saudi address and phone, and a Google Business Profile for physical locations.
6. Check trademark conflicts and SAIP filing requirements before committing to a brand. Coordinate domain and handle reservations with the filing; a reserved domain does not establish trademark rights.

## Decision guide

| Task | Do |
|---|---|
| Keyword list for a site, ad group or store listing | Seed in MSA, Saudi spoken, English and Arabizi; expand with spelling variants; check volumes in Google Keyword Planner set to Saudi Arabia |
| URL slugs for Arabic pages | Default: Latin, readable slugs (`/ar/delivery-riyadh`), stable across languages (**product default**). Arabic slugs are valid but percent-encode in shared links |
| Bilingual site structure | Subfolders `/ar/` and `/en/` on one domain (or Arabic at `/` and English at `/en/`, chosen deliberately), `hreflang="ar-SA"` / `en-SA` plus `x-default`, `<html lang="ar" dir="rtl">` |
| In-app or site search | Arabic normaliser below on index and query; synonyms for dialect words; typo tolerance |
| App Store / Google Play listing | Saudi storefront, Arabic listing first; keyword research as above; RTL screenshots with Arabic captions (`references/language/copywriting.md` for limits) |
| Physical stores, restaurants, clinics | Google Business Profile with Arabic and English names, Saudi short address and pin; Snap Map listing; delivery-app listings (`references/business/sales-ecommerce.md`) |
| Choosing a domain | `.com` or `.sa` / `.com.sa` / `.السعودية` (rules below); match the SAIP-registered name |

**Ask the user when:** the brand name is Arabic, English or both (affects slugs, domain and keywords); the site targets Saudi only or the wider Gulf (`hreflang` and wording).

## Core knowledge

### How Saudis search

- **Script and register mix:** «توصيل بقالة», «مقاضي», "grocery delivery", "ta6beeq" (Arabizi, digits for letters) may all lead to one page.
- **Dialect vocabulary:** people search «جوال» not «هاتف محمول», «مقاضي» alongside «بقالة», «عروض» and «تخفيضات» for sales, «قريب مني» for nearby. Add them to keyword lists and synonyms (`references/language/dialects.md`).
- **Spelling variation is normal:** ة/ه at word end, ى/ي, أ/إ/آ/ا, hamza on ؤ/ئ, optional tashkeel and tatweel, and spaces around «ال» or prefixes.
- Include spoken and longer queries when voice search appears in the product's research or query logs.

### Arabic normaliser for search (index and query only)

Apply in this order to a copy of the text used for matching:
1. Unicode NFKC; digits to ASCII (`references/localization/arabic-ui.md`).
2. Remove tashkeel (U+064B–U+0652, U+0670) and tatweel (U+0640).
3. Fold alef forms أ إ آ ٱ → ا; ى and Persian ی → ي; Persian ک → ك; ة → ه; ؤ → و and ئ → ي (or keep hamza forms in a second field for precision).
4. Lowercase Latin; strip bidi marks (U+200E, U+200F, U+061C, U+2066–U+2069).
5. Optional light stemming: strip at most one article prefix, longest first («وبال», «فبال», «وكال», «فكال», «بال», «كال», «ولل», «فلل», «لل», «وال», «فال», «ال»), only when at least 3 letters remain. Never strip a lone و ف ب ك ل: «فندق», «بطاقة», «وزارة» keep their first letter. Some roots still get cut («والدين» → «دين», «إلكتروني» → «كتروني» after alef folding), so never stem names and keep an unstemmed index for exact matches.

Most search engines ship an Arabic analyser that does steps 2–3 (for example Elasticsearch/OpenSearch `arabic_normalization`); check what it folds and add the missing steps. Never write the folded form back to the record: «مكة» and «مكه» display as typed.

### Web SEO

- `<html lang="ar" dir="rtl">`; reciprocal `hreflang` for each language plus `x-default`, in the head and the sitemap; canonical per language; `og:locale` `ar_SA` for Arabic; a bilingual 404 marked `noindex`.
- Title and meta description written in Arabic for the Arabic page, not translated from English; put the main keyword early (the right side of the title in RTL is the start).
- Structured data (`Organization`, `LocalBusiness`, `Product`, `FAQPage`) with Arabic `name` and `description` (or an Arabic `alternateName`), SAR prices with VAT, Saudi address.
- Arabic web fonts subset and preloaded so text renders fast on mobile (`references/localization/arabic-ui.md` typography).
- Check competition for each Arabic query before planning guides or FAQs. A general claim about Arabic content volume does not establish ranking difficulty.

### App-store discovery

- Set the Saudi storefront's primary language to Arabic where the audience is Arabic-first; add English as a secondary localisation.
- Name and subtitle carry the core benefit in Arabic; the keyword field holds dialect and MSA synonyms and common misspellings (Apple: not visible to users; don't repeat words already in the name).
- Capture the Arabic UI in RTL with Arabic captions; preserve logos, photos and other elements that should not mirror (`references/localization/arabic-ui.md`). Show SAR prices with the riyal sign.
- Reviews in Arabic matter: reply in the reviewer's register (`references/language/communication-defaults.md`).

### Domains and names

- **`.sa` and `.السعودية`** are run by SaudiNIC (nic.sa, under CST). Second-level `.com.sa`, `.net.sa`, `.gov.sa`, `.edu.sa` and others need matching documents, such as a CR for `.com.sa`; direct `.sa` registration has its own eligibility (**verify** current rules on nic.sa).
- **Trademark checks:** consult SAIP (Saudi Authority for Intellectual Property) for filing requirements. Check Arabic and Latin forms of the name and its transliterations.
- **Arabic brand names:** pick one official Latin spelling and use it everywhere (domain, handles, store listing); register common misspellings as redirects where cheap.
- **Social handles:** reserve the same handle on Snapchat, TikTok, Instagram and X before launch.

## Check before delivering

- [ ] Keyword lists include MSA, Saudi spoken, English and Arabizi variants where they occur.
- [ ] Search folds variants on index and query only; stored and displayed text keeps the original spelling.
- [ ] Arabic pages have their own title, description, structured data and `hreflang` pair; `lang="ar" dir="rtl"`.
- [ ] Store listings: Saudi storefront in Arabic, RTL screenshots, SAR prices.
- [ ] Domain and handles match the SAIP-filed name; `.sa`-family eligibility checked.

## Sources

Citations: `references/citations/localization/search-and-discovery.md`. Open only to verify or cite a claim.
