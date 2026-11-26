# External Link & Reference Check — Gemini (2026-11-27)

> **Author:** Gemini (`link-checker-gemini`, NOT Astra)  
> **Date checked:** 2026-11-27  
> **Scope:** Read-only external-link and reference audit across `skills/saudi-context/references/**/*.md` and `skills/saudi-context/references/citations/**/*.md` (1,204 unique URLs in corpus; ~490+ high-risk and representative URLs probed via `curl` HTTP HEAD/GET and `search_web`).

## Summary of Findings

- **Broken (404 / Soft 404 / NXDOMAIN / Timeout):**
  - **3 CMA URLs (404):** `cma.gov.sa/en/Market/NEWS/Pages/CMA_N_2142.aspx`, `cma.org.sa/en/Market/NEWS/Pages/CMA_N_1797.aspx` (redirects to `cma.gov.sa` then 404).
  - **3 CST URLs (404):** `Document-1551`, `registered-cloud-computing-services-providers`, `ReductionofSPAM/Pages/default.aspx`.
  - **1 ArchitSaudi URL (404):** East Coast guideline slug has typo `اشرقي` instead of `الشرقي`.
  - **3 Soft 404s (HTTP 200 to NotFound page):** `www.moj.gov.sa/en/eServices/Pages/default.aspx` → `filenotfoundpage.aspx`; `www.zatca.gov.sa/.../Income%20tax%20on%20capital%20gains%20from%20restructuring%20events.pdf` → `PageNotFound.aspx`; `zatca.gov.sa/en/HelpCenter/FAQs/Pages/default.aspx` → `PageNotFound.aspx`.
  - **2 DNS failures (NXDOMAIN):** `prod.hrsd.gov.sa/knowledge-centre/articles/64453` and `gcmgm.moh.gov.sa/.../Salem%20Tool%20Guidelines%20V.1%2024.pdf`.
  - **3 ZATCA eServices timeouts (8s on HEAD & GET):** `eServices-273.aspx`, `eServices-002.aspx`, `eServices_032.aspx`.
  - **GitHub repo links (404 unauthenticated):** `github.com/Etlaq/saudi-context-skill/blob/main/research/...` (private repo or unmerged paths).
  - **`www.sehhaty.sa/` (404):** Apex `https://sehhaty.sa/` is live (`200`), whereas `www.sehhaty.sa` returns `404`.
- **Moved / Redirected Domains:**
  - `https://business.sa` → `https://scbc.gov.sa/` (200 with `-k`; missing intermediate CA in strict curl).
  - `https://musaned.com.sa/ar/faqs` → `https://musaned.gov.sa/ar/faqs` (200; `.gov.sa` is primary portal, `.com.sa` still used for some sub-services).
  - `https://cma.org.sa/...` → `https://cma.gov.sa/...` (already noted in `government-directory.md`).
  - `https://new.ncm.gov.sa/...` → `https://www.ncm.gov.sa/...` (200).
- **WAF / Bot-Blocked (403 / Connection Reset / 429) — Live in Browsers / Search:**
  - `www.hrsd.gov.sa/*` (403), `my.gov.sa/*` (403), `dga.gov.sa/*` (403), `sakani.sa/*` (403), `www.vision2030.gov.sa` root/pages (403, though `/media/*.pdf` returns 200), `ejar.sa` / `www.ejar.sa` (403 Cloudflare), `www.saudiexchange.sa/*` & `fi.saudiexchange.sa/*` (403), `visa.visitsaudi.com/Home/TermsConditions` (403).
  - `sama.gov.sa` / `www.sama.gov.sa` (TLS/connection reset `curl (56)` on all paths, though `rulebook.sama.gov.sa` and `www.openbanking.sama.gov.sa` return 200; `search_web` confirms `www.sama.gov.sa` is live).
  - `www.absher.sa` / `absher.sa` (302 to `landing.html?v=1`, then `curl (56)` connection reset).
  - `adabworld.com/tools` (429 rate-limited).
- **JS-Only Shells (HTTP 200, minimal HTML):**
  - `https://design.dga.gov.sa/` (4,417 bytes, `<title>platforms code design system</title>` — SPA shell, unreadable without JS).
  - `https://saudiproperties.rega.gov.sa/zones?lang=en` (200 on GET, JS app; returns 404 on HEAD).
- **SSL Chain Issue (Missing Intermediate CA in Strict `curl`, HTTP 200 with `-k`):**
  - `laws.boe.gov.sa` (also rejects `HEAD` by redirecting to `/Error?code=404`, but returns `200` / 106 KB on `GET`), `mc.gov.sa`, `business.sa`, `chi.gov.sa`.
- **MCP Endpoints & Design/Standard References:**
  - `https://mcp.quran.ai` → 200 (`Documentation — quran.ai`).
  - `https://mcp.qafiyah.com/mcp` → 405 on GET/HEAD (expected for Streamable HTTP POST-only MCP endpoint).
  - `https://www.etlaq.sa/api/mcp` → 401 (OAuth-protected MCP endpoint, expected); `https://www.etlaq.sa/en/connect` → 200.
  - `https://fonts.google.com/` & `https://fonts.googleapis.com/css2?family=Cairo:wght@400&display=swap` → 200.
  - `https://www.w3.org/TR/alreq/` & `qa-html-dir` & `authoring-html#direction` → 200 (Group Draft Note updated Oct 2025).
  - `https://developer.apple.com/app-store/review/guidelines/` → 200; Apple HIG RTL guidelines confirmed live via `search_web`.

---

## 1. Broken Links (404, Soft 404, NXDOMAIN, Timeout)

| URL | Status (2026-11-27) | Notes | Relying Guides / Citations |
| :--- | :--- | :--- | :--- |
| `https://cma.gov.sa/en/Market/NEWS/Pages/CMA_N_2142.aspx` | **404** (HEAD & GET) | Dead CMA news link | `citations/sectors/capital-markets.md` |
| `https://cma.org.sa/en/Market/NEWS/Pages/CMA_N_1797.aspx` | **404** (redirects to `cma.gov.sa`, then 404) | Dead CMA news link | `citations/sectors/capital-markets.md` |
| `https://www.cst.gov.sa/en/regulations-and-licenses/other-documents/Document-1551` | **404** (HEAD & GET) | Dead CST document link | `citations/localization/cloud-and-ai-providers.md` |
| `https://www.cst.gov.sa/en/knowledge-center/digital-knowledge/cloud-computing/registered-cloud-computing-services-providers` | **404** (HEAD & GET) | Already noted as non-rendering | `citations/localization/cloud-and-ai-providers.md` |
| `https://www.cst.gov.sa/ar/RulesandSystems/RegulatoryDocuments/ReductionofSPAM/Pages/default.aspx` | **404** (HEAD & GET) | STC-hosted PDF mirror in same citation is live | `citations/language/communication-defaults.md` |
| `https://architsaudi.dasc.gov.sa/ar/design-guidelines/%D8%B9%D9%90%D9%85%D9%8E%D8%A7%D8%B1%D9%8E%D8%A9-%D8%A7%D9%84%D8%B3%D8%A7%D8%AD%D9%84-%D8%A7%D8%B4%D8%B1%D9%82%D9%8A` | **404** | Typo in Arabic slug (`اشرقي` missing `ل` for `الشرقي`) | `business/cultural-differences.md` |
| `https://www.moj.gov.sa/en/eServices/Pages/default.aspx` | **Soft 404** (200 → `filenotfoundpage.aspx`) | English eServices index removed/moved | `citations/compliance/legal-system.md` |
| `https://www.zatca.gov.sa/en/MediaCenter/Publications/Documents/Income%20tax%20on%20capital%20gains%20from%20restructuring%20events.pdf` | **Soft 404** (200 → `PageNotFound.aspx`) | Removed ZATCA PDF | `citations/compliance/tax-einvoicing.md` |
| `https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/default.aspx` | **Soft 404** (200 → `PageNotFound.aspx`) | ZATCA FAQ landing page moved | `citations/sectors/capital-markets.md` |
| `https://prod.hrsd.gov.sa/knowledge-centre/articles/64453` | **NXDOMAIN** (DNS error) | `prod.hrsd.gov.sa` staging/old host does not resolve | `citations/business/hr-and-workforce.md`, `citations/business/operations.md` |
| `https://gcmgm.moh.gov.sa/en/Tools-Resources/salemtool/Salem%20Tool%20Guidelines%20V.1%2024.pdf` | **NXDOMAIN** (DNS error) | Already marked "(download failed)" | `citations/business/events-weather-and-safety.md` |
| `https://zatca.gov.sa/ar/eServices/Pages/eServices-273.aspx` | **Timeout** (8s HEAD & GET) | Already marked "(seen in search, not opened)" | `citations/business/events.md` |
| `https://zatca.gov.sa/en/eServices/Pages/eServices-002.aspx` | **Timeout** (8s HEAD & GET) | ZATCA eServices page hangs/blocks | `citations/compliance/tax-einvoicing.md` |
| `https://zatca.gov.sa/en/eServices/Pages/eServices_032.aspx` | **Timeout** (8s HEAD & GET) | ZATCA eServices page hangs/blocks | `citations/compliance/tax-einvoicing.md` |
| `https://github.com/Etlaq/saudi-context-skill/blob/main/research/...` | **404** (unauthenticated) | Private repo or unmerged `main` paths | `core/sources.md`, `core/calendar-time.md`, `core/government-directory.md`, `localization/arabic-nlp-and-test-data.md`, `sectors/food-delivery-safety.md`, and multiple `citations/**/*.md` |
| `http://nphies.sa/terminology/CodeSystem/patient-identifier-type` & `ValueSet/patient-identifier-type` | **Timeout** (8s) | Expected for FHIR canonical URIs (`https://portal.nphies.sa/ig/ValueSet-patient-identifier-type.html` is **200**) | `localization/fields/lists.md` |

---

## 2. Moved Domains & Notable Redirects

| URL | Status (2026-11-27) | Effective Destination | Relying Guides / Citations |
| :--- | :--- | :--- | :--- |
| `https://business.sa` | **Moved domain** (200 with `-k`) | `https://scbc.gov.sa/` (Saudi Business Center) | `business/marketing-channels-and-compliance.md`, `business/sales-ecommerce.md`, `business/operations.md`, `core/government-directory.md`, `examples/landing-page.md`, `citations/business/best-practices.md`, `citations/business/operations.md` |
| `https://musaned.com.sa/ar/faqs` | **Moved domain** (200) | `https://musaned.gov.sa/ar/faqs` (`musaned.gov.sa` is primary official portal) | `business/employment-rights-and-domestic-workers.md`, `citations/business/employment-rights-and-domestic-workers.md` |
| `https://cma.org.sa:443/en/MediaCenter/Pages/Forex.aspx` | **Moved domain** (200) | `https://cma.gov.sa/en/MediaCenter/Pages/Forex.aspx` | `core/government-directory.md`, `citations/sectors/capital-markets.md` |
| `https://new.ncm.gov.sa/ar/climate/climate-of-kingdom` | **Redirect** (200) | `https://www.ncm.gov.sa/ar/climate/climate-of-kingdom` | `citations/sectors/food-delivery-safety.md` |
| `https://www.visitsaudi.com/ar/see-do/destinations/riyadh/riyadh-season` | **Redirect** (200) | `https://www.visitsaudi.com/ar/seasons/riyadh-season` | `citations/sectors/tourism-hospitality.md` |
| `https://rulebook.sama.gov.sa/en/node/2420`, `6439`, `1430`, `10428` | **Redirect** (200) | Slug URLs on `rulebook.sama.gov.sa/en/...` | `citations/business/operations.md`, `citations/localization/fields/...` |

---

## 3. Blocked / WAF / TLS / JS-Only / Special Endpoints

| Portal / URL | Probe Result (2026-11-27) | Verification via `GET` / `search_web` | Relying Guides / Citations |
| :--- | :--- | :--- | :--- |
| `https://www.hrsd.gov.sa/*` | **403** (WAF) | Confirmed live portal via `search_web` | `sectors/tourism-hospitality.md`, `citations/business/operations.md`, `citations/business/hr-and-workforce.md`, `citations/core/social-support-and-residency.md` |
| `https://my.gov.sa/*` | **403** (WAF) | Confirmed live National Portal via `search_web` | `citations/core/government-services.md`, `citations/core/everyday-life.md` |
| `https://dga.gov.sa` / `/en` / PDFs | **403** (WAF) | Confirmed live DGA portal via `search_web` | `citations/core/government-directory.md`, `citations/localization/digital-product-launch.md` |
| `https://ejar.sa/` & `https://www.ejar.sa/` | **403** (Cloudflare `"Just a moment..."`) | Already documented in `citations/sectors/tenant-and-housing-rights.md` | `core/government-directory.md`, `sectors/tenant-and-housing-rights.md`, `citations/sectors/tenant-and-housing-rights.md` |
| `https://sakani.sa/*` | **403** (WAF) | Bot-protected | `citations/sectors/real-estate.md`, `citations/sectors/tenant-and-housing-rights.md` |
| `https://www.vision2030.gov.sa` / `/ar/` / `/en/explore/programs` | **403** (WAF) | `/media/*.pdf` endpoints return **200** | `citations/business/vision-2030.md` |
| `https://www.saudiexchange.sa/*` & `https://fi.saudiexchange.sa/*` | **403** (WAF) | Bot-protected | `citations/sectors/capital-markets.md` |
| `https://visa.visitsaudi.com/Home/TermsConditions` | **403** (WAF) | Bot-protected | `sectors/tourism-hospitality.md` |
| `https://www.sama.gov.sa/*` & `https://sama.gov.sa/*` | **Connection reset** (`curl (56)`) | Confirmed live via `search_web`; `rulebook.sama.gov.sa` & `www.openbanking.sama.gov.sa` return **200** | `citations/business/sales-ecommerce.md`, `citations/localization/fields/business-and-money.md`, `citations/sectors/capital-markets.md` |
| `https://absher.sa` / `https://www.absher.sa/*` | **302** → `landing.html?v=1`, then `curl (56)` | WAF/TLS reset on automated client | `citations/core/government-services.md`, `citations/business/official-documents.md` |
| `https://design.dga.gov.sa/` & `/guidelines/templates/page-not-found` | **JS-only shell** (200, 4,417 bytes) | SPA shell; already noted as JS-rendered | `localization/arabic-design.md`, `localization/arabic-typography.md`, `citations/localization/arabic-design.md`, `citations/localization/arabic-typography.md`, `citations/localization/digital-product-launch.md`, `citations/language/arabic-slop.md` |
| `https://saudiproperties.rega.gov.sa/zones?lang=en` | **JS-only app** (200 on GET, 404 on HEAD) | Root `saudiproperties.rega.gov.sa/` also **200**; confirmed live via `search_web` | `citations/sectors/real-estate.md` |
| `https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/*` | **SSL chain issue** (`curl (60)`) + **HEAD 302 loop** to `/Error?code=404` | **200** (106 KB HTML) on `GET -k` | `citations/business/sales-ecommerce.md`, `citations/compliance/legal-system.md`, `citations/business/best-practices.md` |
| `https://mc.gov.sa/*`, `https://chi.gov.sa/` | **SSL chain issue** (`curl (60)`) | **200** with `-k` (missing intermediate CA in server chain; `mc.gov.sa/ar/about/pages/rb.aspx` and `08-12-25-01.aspx` timed out at 8s) | `citations/business/operations.md`, `citations/business/sales-ecommerce.md`, `core/government-directory.md`, `citations/core/government-directory.md` |
| `https://adabworld.com/tools` | **429** (Rate-limited) | Temporary rate limit on probe | `language/poetry.md` |
| `https://mcp.qafiyah.com/mcp` | **405** on GET/HEAD | Expected for Streamable HTTP POST-only MCP endpoint | `core/tools.md`, `language/poetry.md`, `citations/language/poetry.md` |
| `https://www.etlaq.sa/api/mcp` | **401** | Expected OAuth-protected MCP endpoint (`https://www.etlaq.sa/en/connect` is **200**) | `localization/digital-product-launch.md` |
| `https://mcp.quran.ai` | **200** (133 KB docs/endpoint) | Live | `core/tools.md`, `language/religious-text.md`, `citations/language/religious-text.md` |

---

## 4. Verified Live (HTTP 200) Sampled Portals & Standards

Checked on `2026-11-27` and returning **200 OK** (directly or via normal redirect):

- **Government & Regulatory Portals:**
  - `https://rulebook.sama.gov.sa/en` and tested rulebook nodes (`200`)
  - `https://www.openbanking.sama.gov.sa/index-en.html` (`200`)
  - `https://zatca.gov.sa/`, `/en/`, E-Invoicing PDFs, XML/Security PDFs, `Wave25-E-invoicing.aspx`, `SolutionProvidersDirectory.aspx`, `DownloadSDK.aspx`, `FAQArchiveEservices.aspx` (`200`)
  - `https://momah.gov.sa/` → `/ar`, `/ar/node/14986`, `/ar/node/15123`, `/en/initiatives/sakani` (`200`; confirmed via `search_web`)
  - `https://balady.gov.sa` (200 on GET → `/ar`), `https://balady.gov.sa/ar` (`200`)
  - `https://sfda.gov.sa`, `https://cds.sfda.gov.sa`, `https://mwasfah.sfda.gov.sa/Home`, `https://oldsfda.sfda.gov.sa/en/news/4714987`, `https://www.sfda.gov.sa/ar/node/19532`, tested SFDA PDFs/circulars (`200`)
  - `https://rega.gov.sa/en/rega-services/platforms/ejar/`, `fal-real-estate-brokerage/`, `wafi-off-plan-sales-and-lease/`, `non-saudi-real-estate-ownership-in-saudi-arabia/`, `real-estate-brokerage-law/` (`200`)
  - `https://gaca.gov.sa/` → `/ar/`, tested GACA PDFs (`200`)
  - `https://cst.gov.sa/` → `www.cst.gov.sa/`, `saudi-internet-25` (`200`)
  - `https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3974.aspx`, `3837`, `4001`, `4086`, `4127`, `QFI/Pages/default.aspx`, `AuthorisedPersons/Pages/default.aspx`, `Circular150.pdf`, `Rules_for_Foreign_Investment_in_Securities_en.pdf` (`200`)
  - `https://ncm.gov.sa/` → `www.ncm.gov.sa/ar`, `/en/climate/climate-of-kingdom`, `/en/early-warning`, `anwaa-application`, `meteoKSA`, `direct-api-integration` (`200`)
  - `https://najiz.sa/applications/landing`, `https://www.najiz.sa/applications/landing`, `https://developers.najiz.sa/` (`200`)
  - `https://www.moj.gov.sa` → `/ar/pages/default.aspx`, `ProofSystem.pdf`, `Implementing Regulation...pdf` (`200`)
  - `https://www.iam.gov.sa/` → `/idpinit/process?lang=ar`, `contact.html` (`200`)
  - `https://sehhaty.sa/` (`200`; note `www.sehhaty.sa/` is 404)
  - `https://www.moh.gov.sa/en/eServices/Sehhaty/Pages/default.aspx`, `937`, `Seha-Virtual-Hospital.aspx`, tested MOH PDFs (`200`)
  - `https://www.nphies.sa/`, `https://portal.nphies.sa/ig/ValueSet-patient-identifier-type.html` (`200`)
  - `https://sdaia.gov.sa/Documents/RegulationonPersonalDataEN.pdf`, `SDAIAPublications.aspx`, `ai-year.aspx` (`200`)
  - `https://www.uqn.gov.sa/`, `/decisions-and-regulations/*`, `/details?p=*` (`200`)
  - `https://gosi.gov.sa/` → `www.gosi.gov.sa/`, `Emirati_Workers`, `Omani_Workers` (`200` on GET)
  - `https://sbis.hrsd.gov.sa/` (`200` on GET)
  - `https://misa.gov.sa`, `E-Commerce-Law.pdf`, `Companies-Law.pdf`, `Law-of-Evidence.pdf` (`200`)
  - `https://qiwa.sa`, `https://mudad.com.sa`, `https://muqeem.sa`, `https://stats.gov.sa/` → `/en/`, `https://saso.gov.sa/`, `https://splonline.com.sa/en/national-address-1/`, `https://gmedia.gov.sa/en`, `https://www.haj.gov.sa/en`, `https://www.ncw.gov.sa/en/protected-areas` (`200`)
  - `https://architsaudi.dasc.gov.sa/ar/guides` and 21 regional architecture pages (`200`; only East Coast typo slug 404s)
- **Standards, Typography, Dev Docs, Research:**
  - `https://fonts.google.com/`, `https://fonts.googleapis.com/css2?family=Cairo:wght@400&display=swap` (`200`)
  - `https://www.w3.org/TR/alreq/`, `https://www.w3.org/International/questions/qa-html-dir`, `https://www.w3.org/International/techniques/authoring-html#direction`, `http://www.w3.org/2000/svg` (`200`)
  - `https://developer.apple.com/app-store/review/guidelines/`, `https://apps.apple.com/us/app/hungerstation/id596011949?l=ar` (`200`), Apple HIG RTL (`search_web` live)
  - `https://developers.tap.company`, `https://docs.moyasar.com`, `https://docs.paytabs.com`, `https://docs.tabby.ai`, `https://docs.tamara.co` (`200`)
  - `https://api.qafiyah.com/v1/docs`, `https://api.qafiyah.com/v1/poem-types`, `https://elyoxe.com/en/tools/heritage/nabati-meter/` (`200`)
  - `https://saudipedia.com/*` (all sampled pages `200`), `https://arxiv.org/*` (all sampled papers `200`), `https://huggingface.co/blog/tiiuae/falcon-h1-arabic` (`200`)
