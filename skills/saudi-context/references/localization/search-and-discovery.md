# Search and discovery

Arabic search behaviour, local SEO, app-store discovery, in-site search and domains. Ad and listing copy lengths: `references/language/copywriting.md`; RTL layout: `references/localization/arabic-ui.md`.

## Defaults

1. **Check how customers spell the product.** Look for Modern Standard Arabic, spoken Saudi Arabic, English and Arabizi in actual queries. Include English product and brand names where people use them.
2. **Fold spelling variants at search time only.** Store and show the original text. Normalize only the index and query. If names collide, return both, rank exact spelling first and require a unique record selection before acting (**inferred**).
3. Give Arabic pages their own URL, title, description and structured data, with `hreflang` links to the English page.
4. Choose discovery channels from audience research and current traffic data. Check Google search, app stores, Snapchat, TikTok and Google Maps where relevant.
5. **Local signals:** write the Arabic natively, show SAR prices with VAT, list a Saudi address and phone, and add a Google Business Profile for any physical location.
6. Check trademark conflicts and SAIP filing requirements before settling on a brand name. Time domain and handle reservations with the filing; a reserved domain gives no trademark rights.

## Decision guide

| Task | Do |
|---|---|
| Keyword list for a site, ad group or store listing | Seed in MSA, Saudi spoken, English and Arabizi; expand with spelling variants; check volumes in Google Keyword Planner set to Saudi Arabia |
| URL slugs for Arabic pages | Default: Latin, readable slugs (`/ar/delivery-riyadh`), stable across languages (**product default**). Arabic slugs are valid but percent-encode in shared links |
| Bilingual site structure | Subfolders `/ar/` and `/en/` on one domain (or Arabic at `/` and English at `/en/`, chosen deliberately), `hreflang="ar-SA"` / `en-SA` plus `x-default`, `<html lang="ar-SA" dir="rtl">` |
| In-app or site search | Arabic normaliser below on index and query; synonyms for dialect words; typo tolerance |
| App Store / Google Play listing | Saudi storefront, Arabic listing first; keyword research as above; RTL screenshots with Arabic captions (`references/language/copywriting.md` for limits) |
| Physical stores, restaurants, clinics | Google Business Profile with Arabic and English names, Saudi short address and pin; Snap Map listing; delivery-app listings (`references/business/sales-ecommerce.md`) |
| Choosing a domain | `.com` or `.sa` / `.com.sa` / `.السعودية` (rules below); match the SAIP-registered name |

Check the brand’s official Arabic and English spellings before choosing slugs, domains or keywords. Confirm whether the audience is in Saudi Arabia alone or across the Gulf before setting `hreflang` and choosing wording.

## Core knowledge

### How Saudis search

- **Script and register mix:** «توصيل بقالة», «مقاضي», "grocery delivery", "ta6beeq" (Arabizi, digits for letters) may all lead to one page.
- **Dialect vocabulary:** people search «جوال» not «هاتف محمول», «مقاضي» alongside «بقالة», «عروض» and «تخفيضات» for sales, «قريب مني» for nearby. Add them to keyword lists and synonyms (`references/language/dialects.md`).
- **Spelling variation is normal:** ة/ه at word end, ى/ي, أ/إ/آ/ا, hamza on ؤ/ئ, optional tashkeel and tatweel, and spaces around «ال» or prefixes.
- If research or query logs show voice search, include spoken and longer queries.

### Arabic normaliser for search (index and query only)

Coerce `null`, `undefined` and `None` to `""`. Apply these steps in order to a copy of the text
used for matching:

1. Unicode NFKC first (so decomposed ا + U+0654 composes before folding). Keep Urdu ھ distinct in general search. The plate-specific fold belongs to [license plates](license-plates.md). Map Arabic-Indic and Persian digits to ASCII `0-9`
   (`references/localization/forms-validation-and-ux.md`).
2. Remove tashkeel (`U+064B–U+0652`, `U+0670`) and tatweel (`U+0640`).
3. Fold `أ إ آ ٱ → ا`; `ى` and Persian `ی → ي`; Persian `ک → ك`; `ة → ه`. By default
   (`fold_hamza` enabled) also fold `ؤ → و` and `ئ → ي`. Offer an option that leaves `ؤ` and `ئ`
   unfolded, for a second, higher-precision index field.
4. Lowercase Latin. Strip presentation bidi marks (`U+200E`, `U+200F`, `U+061C`,
   `U+2066–U+2069`).
5. Optional light stemming, described next.

**Light stemming.** Tokenize on the explicit 26-codepoint whitespace set in
`references/localization/forms-validation-and-ux.md` (not the runtime `\s`), drop empty tokens,
stem each token on its own and rejoin with `" "`.

- Match at most one leading prefix, longest first:
  `^(?:[وف]?[بك]ال|[وف]?لل|[وف]ال|ال)`, that is «وبال», «فبال», «وكال», «فكال», «بال», «كال»,
  «ولل», «فلل», «لل», «وال», «فال», «ال».
- Strip the prefix only when at least **3 Unicode code points** remain (`STEM_MIN_REMAINDER = 3`).
- **No fallback to a shorter prefix.** If the longest match leaves fewer than 3 code points, strip
  nothing. «والد» matches «وال» and would leave «د»; «الله» matches «ال» and would leave «له»;
  «لله» matches «لل» and would leave «ه». All three stay unchanged.
- Never strip a lone و ف ب ك ل: «فندق», «بطاقة», «وزارة» keep their first letter.
- Some roots still get cut («والدين» → «دين», «إلكتروني» → «كتروني» after alef folding). Never
  stem names, and keep an unstemmed index for exact matches.

Most search engines ship an Arabic analyser that does steps 2–3 (for example Elasticsearch/OpenSearch `arabic_normalization`); check what it folds and add the missing steps. Never write the folded form back to the record: «مكة» and «مكه» display as typed.

#### Normaliser edge cases and test vectors

Folding and cleanup (no stemming):

| Input | Output |
|---|---|
| `"مكة"` | matches `"مكه"` |
| `"إِسْلامـــيّة"` | `"اسلاميه"` |
| `"مستشفى"` | `"مستشفي"` |
| `"کتابی"` | `"كتابي"` |
| `"مسؤول بيئة"` | `"مسوول بييه"` |
| `"مسؤول"` with hamza unfolded | `"مسؤول"` |
| `"\u200fiPhone ١٦"` | `"iphone 16"` |
| `null` | `""` |

Tokenization and stemming:

| Input | Output |
|---|---|
| `"والمدينة بالرياض"` | `"مدينه رياض"` |
| `"والمدينة\u0085بالرياض"` | `"مدينه رياض"` |
| `"الفندق"` | `"فندق"` |
| `"للمدينة"` | `"مدينه"` |
| `"كالعادة"` | `"عاده"` |
| `"فالبيت"` | `"بيت"` |
| `"وبالرياض"` | `"رياض"` |
| `"وللمدينة"` | `"مدينه"` |

Unchanged by stemming, including the no-fallback cases: `"باب"`, `"فندق"`, `"بطاقة"` (folds to
`"بطاقه"`), `"وزارة"` (folds to `"وزاره"`), `"فيصل"`, `"لبنان"`, `"كتاب"`, `"والد"`, `"بالغ"`,
`"الله"`, `"لله"`.

### Web SEO

- `<html lang="ar-SA" dir="rtl">`; reciprocal `hreflang` for each language plus `x-default`, in the head and the sitemap; canonical per language; `og:locale` `ar_SA` for Arabic; a bilingual 404 marked `noindex`.
- Title and meta description written in Arabic for the Arabic page, not translated from English; put the main keyword early (the right side of the title in RTL is the start).
- Structured data (`Organization`, `LocalBusiness`, `Product`, `FAQPage`) with Arabic `name` and `description` (or an Arabic `alternateName`), SAR prices with VAT, Saudi address.
- Check the [font licence](arabic-typography.md) before subsetting. Preload only the face needed for the first screen.
- Check competition for each Arabic query before planning guides or FAQs. A general claim about Arabic content volume does not establish ranking difficulty.

### App-store discovery

- Set the Saudi storefront's primary language to Arabic where the audience is Arabic-first; add English as a secondary localisation.
- Name and subtitle carry the core benefit in Arabic; the keyword field holds dialect and MSA synonyms and common misspellings (Apple: not visible to users; don't repeat words already in the name).
- Capture the Arabic UI in RTL with Arabic captions; preserve logos, photos and other elements that should not mirror (`references/localization/arabic-ui.md`). Show SAR prices with the riyal sign.
- Reply to Arabic reviews in the reviewer's register (`references/language/communication-defaults.md`).

### Domains and names

- **`.sa` and `.السعودية`** are run by SaudiNIC (nic.sa, under CST). Second-level `.com.sa`, `.net.sa`, `.gov.sa`, `.edu.sa` and others need matching documents, such as a CR for `.com.sa`; direct `.sa` registration has its own eligibility (**verify** current rules on nic.sa).
- **Trademark checks:** consult SAIP (Saudi Authority for Intellectual Property) for filing requirements. Check Arabic and Latin forms of the name and its transliterations.
- **Arabic brand names:** pick one official Latin spelling and use it everywhere (domain, handles, store listing); register common misspellings as redirects where cheap.
- **Social handles:** reserve the same handle on Snapchat, TikTok, Instagram and X before launch.

## Sources

[Sources for this guide](../citations/localization/search-and-discovery.md)
