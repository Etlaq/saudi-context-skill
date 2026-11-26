# Scams and fraud (victim response)

Victim-side guidance on bank, SMS, Nafath, OTP, delivery and investment scams, reporting
channels and agent limits (as of 26 November 2026). Sources and access failures are in
[the citation file](../citations/compliance/scams-and-fraud.md); claim status is in the
[claim register](../../../../research/notes/scams-and-fraud/claims.md).

CST publishes the fraud SMS reporting number and SAMA publishes the complaint follow-up line. Other channels carry their individual evidence labels. Verify phone numbers and URLs before a user dials or submits a report.

## Quick answer (first hour after a loss or leak)

1. **Freeze cards and accounts first.** Call the bank's 24/7 fraud line using the number on the
   back of the card or inside the official banking app, not any number in an SMS or caller ID
   (**secondary-only**). Ask for a dispute reference number.
2. **Stop approving and change credentials.** Reject any pending Nafath prompt, revoke unknown
   devices, and change Absher, bank and email passwords (**secondary-only**).
3. **Preserve evidence before blocking.** Screenshot chats, caller IDs, SMS sender names, URLs,
   transfer receipts and timestamps before deleting threads or blocking accounts
   (**secondary-only**).
4. **Report through official channels.** Forward scam SMS to `330330`, file
   a cybercrime report via Kollona Amn (كلنا أمن) or the national cybercrime reporting service, and ask the
   bank whether it requires a police report number (**unverified**).
5. **Warn against recovery scams.** Anyone offering to recover stolen funds or speed up a report
   for a fee is a second scam (**secondary-only**).

## Defaults

- **Never read, relay, enter or approve an OTP, PIN, CVV, password or Nafath request.** Banks,
  SAMA and government agencies never ask for these over a call, SMS or chat (**secondary-only**).
  Agent autonomy rules for OTP and Nafath: [agent operations](../core/agent-operations.md).
- **Treat caller ID and sender names as spoofable.** Fraudsters spoof bank and SAMA numbers; hang
  up and call the number on the card (**secondary-only**).
- **Never click payment or "update data" links in SMS or WhatsApp.** Open the official app or
  type the `.gov.sa` domain directly (**secondary-only**).
- **State no legal outcome or refund guarantee.** Bank liability vs customer negligence is a bank
  and SAMA dispute matter (**unverified**).

## Decision guide

| Situation | Immediate action |
|---|---|
| Suspicious SMS or WhatsApp link, no data shared | Do not tap the link. Forward the SMS to `330330`. |
| Caller claims to be a bank, SAMA or police and asks for OTP or card details | Hang up. Call the number on the back of the card (**secondary-only**). |
| Unsolicited Nafath push notification appears | Reject it. Check that you initiated the login and the numbers match (**secondary-only**). |
| Shared OTP, card details or approved a Nafath prompt | Call the bank immediately to freeze cards and accounts, then change Absher and email passwords (**secondary-only**). |
| Money already transferred or card charged | Freeze account, get a bank reference number, save all evidence, report in Kollona Amn or `my.gov.sa`, escalate to SAMA Cares if unresolved (**secondary-only**). |
| WhatsApp hijacked via 6-digit code | Warn close contacts by phone or SMS so they ignore money requests, then recover the account via WhatsApp (**secondary-only**). |
| Physical threat or active extortion | Call `911` (where operating) or `999`; see [emergencies and safety](../core/emergencies-and-safety.md). |

## Core knowledge

### Common scam patterns

- **Fake Absher and traffic-fine SMS:** messages claiming unpaid Saher fines or an account freeze,
  linking to cloned portals to steal ID, passwords and Nafath approvals. Absher states it does
  not send direct links to pay fines or update data (**secondary-only**).
- **Fake delivery and customs SMS:** messages impersonating SPL, Aramex, SMSA or other couriers
  asking for a small re-delivery or customs fee to capture card numbers and OTPs. Couriers state
  they do not request payments via text links (**secondary-only**).
- **Bank and SAMA impersonation:** spoofed calls claiming an account needs "updating" or has
  unclaimed funds, then asking for OTP or card details (**secondary-only**).
- **Nafath approval hijacking:** triggering a login and urging the victim by phone or chat to
  tap Accept without checking that the session is theirs and the number matches
  (**secondary-only**).
- **WhatsApp verification-code theft:** posing as a friend, telecom or support to extract the
  6-digit registration code, then messaging the victim's contacts for money (**secondary-only**).
- **Fake investment and trading platforms:** social-media ads and WhatsApp groups promising
  guaranteed returns, showing fake dashboard profits, then demanding "taxes" or "fees" to
  withdraw (**secondary-only**).

### Identifying legitimate SMS and domains

- Legitimate promotional SMS use a registered sender tag ending in `-AD` (**secondary-only**).
- Government services sit on `.gov.sa` domains (**secondary-only**).
- Keep numbers and short codes verified before surfacing them in UI:
  [contact and address](../localization/fields/contact-and-address.md).

### Reporting and escalation channels

- **Scam SMS:** report by SMS to `330330`. CST lists `19966` for support.
- **Bank fraud:** call the bank's 24/7 line first. If the bank does not resolve the complaint, submit it through SAMA e-services. For enquiries or follow-up, use `800 125 6666` or `CPDC@sama.gov.sa`. Verify the applicable bank complaint window.
- **Cybercrime and extortion:** file via the **Kollona Amn** (كلنا أمن) app under Cyber Crimes
  (الجرائم المعلوماتية), or the national cybercrime reporting service. Banks often
  require a police or cybercrime report number (**unverified**).
- **Physical danger:** `911` in Makkah, Madinah, Riyadh and the Eastern Region (SPA Jun 2026);
  `999` police elsewhere (`my.gov.sa` 10 Dec 2024, via
  [contact and address](../localization/fields/contact-and-address.md)).

### Legal and liability context

- **Anti-Cyber Crime Law (Royal Decree M/17, 2007):** Article 4 (up to 3
  years' prison and/or SAR 2m fine for online fraud and unauthorised access to bank or credit
  data) and Article 3 (up to 1 year and/or SAR 500,000 for unlawful access involving threats or
  blackmail) under the BOE text.
- **Bank vs customer liability:** SAMA's Counter-Fraud Fundamental Requirements mandate phone
  ownership checks and multi-factor authentication beyond SMS OTP (**secondary-only**,
  [fintech](../sectors/fintech.md)). Secondary summaries say banks bear loss for system failures,
  while sharing an OTP or delaying a report can shift liability to the customer (**unverified**).
  Never tell a user they are guaranteed a refund or that they have lost their claim.

### What an agent must never do

- Never ask for, store, log or repeat an OTP, PIN, CVV, bank password or Nafath code.
- Never approve a Nafath prompt on a user's behalf, even if instructed to monitor or auto-clear
  notifications ([agent operations](../core/agent-operations.md)).
- Never click, fetch or preview shortened or unverified links from suspicious SMS, emails or
  WhatsApp messages.
- Never send money, freeze an account or file a police report without explicit human confirmation;
  for active fraud, surface the bank's official card-back instruction and stop.
- Never advise paying a third party to recover funds or expedite a government report.

## Sources

[Sources for this guide](../citations/compliance/scams-and-fraud.md)
