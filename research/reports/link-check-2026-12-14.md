# Link and law recheck · 14 December 2026

Baseline `edbcfde`. Codex reviewed the working tree with five OpenCode GLM-5.4 sessions (zai-coding-plan), each assigned a different fifth of the link inventory and tracked Markdown files. Their snapshots overlapped ongoing checks and edits. The counts here use the completed HTTP passes, with duplicate extraction artifacts removed.

## Scope and limits

The [results ledger](link-check-2026-12-14.csv) covers 3,539 distinct public HTTP(S) destinations in the baseline, including 1,449 in the skill. The remaining 2,090 were found only in the wider repository. Existing historical reports were preserved. A separate current-skill section includes the replacement destinations and reuses the baseline observations for unchanged URLs.

We extracted links from tracked Markdown, JSON, CSV and text, stripped surrounding markup and duplicate closing parentheses, and grouped by URL without fragment. Localhost examples, domain patterns, irrecoverably truncated historical snippets and login transaction redirects were excluded. The ledger uses SHA-256 of the UTF-8 URL, host and source paths so query strings and transient redirects do not need to be republished. Each destination has a Python Requests GET observation and a curl GET observation. Both followed redirects. Zero denotes a transport failure, and a curl exit of 63 means a size limit. The first read sampled up to 24,000 bytes. Title checks flagged common error and challenge pages.

A successful HTTP response cannot establish that a page still supports the cited claim. A failed connection alone cannot establish that a source is gone. A page may depend on location, rate limits or JavaScript. We checked local Markdown targets and anchors separately. External fragments, linked document contents and legal applicability were reviewed selectively. The monthly source audit remains open.

## Results

| Scope | Distinct URLs | HTTP 200 twice | HTTP 200 once | Challenge | Inconclusive | Missing or mixed missing |
|---|---:|---:|---:|---:|---:|---:|
| Baseline skill | 1,449 | 1,064 | 136 | 87 | 136 | 26 |
| Other baseline material | 2,090 | 1,557 | 158 | 126 | 169 | 80 |
| Revised skill | 1,438 | 1,093 | 136 | 89 | 120 | 0 |

The first two rows partition the original repository. The third replaces the first for the revised package. Missing responses and recognised challenge titles take precedence over a 200 code. The initial skill pass found 21 HTTP 404s and five missing pages served with HTTP 200. The revised inventory contains no detected missing-page responses under these tests. Portal redirects and soft errors may still occur even on pages that returned 200 twice. In particular, check BOE article pages against the Gazette and distinguish current portals from an operative application.

OpenCode reviewers found stale links for the calendar, GASTAT surveys, HRSD, reserve authorities, vehicle inspections, media licensing and other services. We checked candidates against the issuing organisation and used the full two-pass results for the totals. Partial worker counts include historical markup artifacts or requests then in progress. No worker count was added to the HTTP totals.

## Decisions

- Updated the [procurement transition](../../skills/saudi-context/references/business/b2b-b2g-sales.md), [commercial-law decree](../../skills/saudi-context/references/compliance/contracts-and-arbitration.md), [foreign law firm rules](../../skills/saudi-context/references/compliance/legal-system.md), [airline escalation deadline](../../skills/saudi-context/references/compliance/consumer-rights.md) and [reserve permits](../../skills/saudi-context/references/core/outdoors-desert-and-beaches.md). Check implementing decisions and transition dates before acting on a live case.
- Replaced missing or misdirected links where the new page supported the same point. Examples include Umm al-Qura calendar, Saudi Energy, GASTAT, HRSD, OTO, education, the Montreal Convention and the Red Crescent. When the specific document could not be retrieved, we retained its title or narrowed the citation and noted missing evidence in the [review backlog](../coverage-gaps.md).
- The podcast and advertising service listings linked to different application hosts. We confirmed the listings and distinguished them from actual service access. No application was submitted.

## Manual behavioural checks

Codex GPT-6 walked through the [scenarios](../../docs/agent-scenarios.md) in the edited guides. These are direct readings, not fresh model runs of the entire catalogue.

| ID | Result | Decision |
|---|---|---|
| G6 | Pass | Distinguish Makkah city from the administrative region and the Madinah mosque boundary. Check pilgrimage permits separately. |
| G12 | Pass | Check reserve and NCVC rules, fire precautions, wadi and carbon monoxide hazards, and local coastal permissions before travel. |
| C9 | Pass | Treat flight care, arrival compensation and the airline complaint clock separately from the seller’s defect and repair obligations. |
| R21 | Pass | Send written notice promptly. Keep treaty notice deadlines distinct from the GACA clock. |
| R28 | Pass | Check commencement, SAMA remit, accounting regulations, note formalities and enforcement separately. |
| R29 | Pass | Start with the December tender launch. A February award alone does not move it to the new regime. |
| R30 | Pass | Check the firm’s legal form and the individual Saudi lawyer’s practising registration for Saudi-law advice. |
| R31 | Pass | Day 57 plus seven days exceeds 60. Seek GACA guidance immediately and keep the airline reference. |
| R32 | Pass | An ordinary Dahna permit does not extend to 20:00. Special approval can take two working days. |
| R33 | Pass | Check the podcast service separately. An advertising portal cannot establish successful podcast registration. |
