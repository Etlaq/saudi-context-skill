# Emergencies and safety

Who to call, first actions, heat and flood safety, and road accidents. Written for agents helping someone in trouble and products showing help numbers. Status as of 26 Nov 2026. Claim register: `research/notes/emergencies-and-safety/claims.md`; sources and labels in [the companion](../citations/core/emergencies-and-safety.md).

Most authority sites (moi.gov.sa, my.gov.sa, srca.org.sa, najm.sa) returned 403, no connection or script-only pages. Numbers below carry the label of the best source reached; re-check before shipping.

## Quick answer

1. Danger to life now (not breathing, collapse, severe bleeding, fire, weapon): call **911** where it operates, else **997** (ambulance), **998** (Civil Defence) or **999** (police). If one fails, try another. Do not search first.
2. Give location before what happened: city, district, street or landmark, building or floor. Stay on the line until the operator ends the call.
3. An agent never replaces the call. Give the number and one-line script first, then help with everything else (find address, tell family, gather ID) while the user speaks to the operator.
4. Road accident with injuries, no insurance on either car, or hit-and-run: call traffic police, not Najm (see "Road accidents").
5. Heat illness with confusion, collapse or very hot body: treat as an emergency and call 997 or 911 while cooling the person. Do not wait to see if it passes.

## Defaults

- **Never claim 911 works everywhere.** SPA (22 Nov 2026) named operating 911 centres in Makkah, Madinah, Riyadh and the Eastern Region and said expansion continues. Where unsure, show the specialist number beside 911 (`references/localization/fields/contact-and-address.md`).
- **Emergency numbers are not form data.** Reject them as contact numbers and keep them out of SMS flows (same file).
- **Do not diagnose.** Give first-aid steps and say when to call; do not give drug doses.
- **Do not message or call on the person's behalf in an emergency** unless they asked and the contact is on their own list. Never send location or medical history to a third party unprompted (`references/core/agent-operations.md`).
- **Keep the call script in the person's language.** Arabic first for dispatchers; offer an English line too, but do not assume the operator speaks English.
- **Cite numbers with their scope.** Name the service and region, not "the emergency number".

## Decision guide

| Situation | Call first | Then |
|---|---|---|
| Not breathing, chest pain, stroke signs, severe bleeding, seizure, collapse | 997 (or 911) | Location, age, what happened; follow operator instructions |
| Fire, smoke, gas smell, building damage, trapped person, flood rescue | 998 (or 911) | Leave building first, call from outside |
| Crime in progress, threat, break-in | 999 (or 911) | Stay safe; do not confront |
| Road accident with injury, no insurance on either car, driver left | 993 traffic (or 911) | Stay at scene; no Najm |
| Minor accident, no injury, at least one insured car | Najm (app or call) | Photos before moving; see below |
| Poisoning, overdose, swallowed chemical or medicine | 997 (or 911) if unwell or unconscious | MOH 937 or poison centre line for advice (**secondary-only**) |
| Violence or abuse at home | 999 or 911 if in danger now | HRSD 1919 report line; child helpline 116111 (**secondary-only**) |
| Power cut, downed cable, water main burst | Utility line (933 electricity, 939 water, **secondary-only**) | 998 if fire or live-wire danger |
| Heat illness, mild | Shade or AC, cool, sip water | Call 997 or 911 for confusion or collapse. Seek medical care for vomiting, worsening symptoms or symptoms lasting over an hour (MOH). |
| Severe weather alert | Follow alert and Civil Defence | 998 or 911 if trapped or in water |
| Non-urgent health advice | MOH 937 | Not for emergencies |
| Non-urgent security report | Kollona Amn app (Nafath login; **secondary-only**) | Not for crimes in progress |

**Ask the user when:** where they are (city and district), whether anyone is in danger now, and whether the person is a resident, citizen or visitor (language, insurance, and who to inform differ). Never ask for personal details before giving the number.

## Core knowledge

### Numbers

| Number | Service | Scope and label |
|---|---|---|
| 911 | Unified emergency centre | Operating in Makkah, Madinah, Riyadh and the Eastern Region as of 22 Nov 2026 (SPA). Not confirmed nationwide: **verify** |
| 997 | Saudi Red Crescent ambulance | my.gov.sa directory (10 Dec 2024), recorded in repo; srca.org.sa unreachable on 26 Nov 2026 |
| 998 | Civil Defence: fire, rescue, hazmat | Same; 998.gov.sa loads and is the safety portal |
| 999 | Police | Same |
| 993 | Traffic accidents | Same |
| 994 | Border Guard (coastal/marine emergencies) | **secondary-only** (where 911 is not active) |
| 937 | Ministry of Health advice and complaints | Repo: `references/core/social-support-and-residency.md`; never for emergencies |
| 920033360 | National mental-health line | Hours 08:00–20:00 and Sat 13:00–20:00, not 24h (repo, **secondary-only**) |
| 1919 | HRSD domestic-violence report line | HRSD confirms a free, nationwide 24-hour line |
| 116111 | Child helpline (National Family Safety Program) | **secondary-only** |
| 19911 | HRSD service line, incl. midday-ban reports | Repo: `references/business/hr-and-workforce.md`; search summary agrees |
| 933 / 939 | Electricity / water emergency | **secondary-only**. Confirm on utility's site |
| 920000560 | Najm | **secondary-only** |

Not endorsed: 996 (road security) and any 800 poison-centre number; search summaries mention them, no official page reached (**unverified**).

### Apps

- **Asefni (أسعفني)**, Red Crescent: sends caller location to ambulance dispatch, stores medical details, has options for callers who cannot speak (**secondary-only**).
- **Kollona Amn (كلنا أمن)**, MOI: non-urgent security reports, Nafath login (**secondary-only**).
- **Anwaa (أنواء)**, NCM: forecasts and alerts (`references/business/events-weather-and-safety.md`).
- **Absher**: minor-accident reporting under vehicle services (**secondary-only**; `references/core/government-services.md`).

Apps do not replace calling in life-threatening situations; an agent must not install, open or sign in to them on the user's behalf during an emergency.

### What to say on the call

Short script, Arabic first, **[verify]** with a native speaker before shipping:

- «أحتاج إسعافًا. الموقع: [المدينة، الحي، الشارع أو المعلم].» (I need an ambulance. Location: …)
- «حريق في [المبنى/الطابق].» (Fire in …)
- «حادث مروري، يوجد مصابون.» (Traffic accident, there are injured people.)
- «الشخص لا يستجيب / لا يتنفس / ينزف.» (The person is not responding / not breathing / bleeding.)

Give location, what happened, how many people, breathing status and a callback number. Do not hang up first. Read phone digits one by one.

### Heat

- **Illness ladder** (**general knowledge**; WHO "Heat and health" fact sheet, 31 Jul 2026): heat exhaustion can cause heavy sweating, thirst, headache, dizziness, nausea. Heat stroke adds confusion, fainting, seizures or hot, dry or very sweaty skin (emergency). Call immediately on suspicion, without waiting for a temperature reading.
- **First aid:** shade or AC, remove outer clothing, use cold water and compresses. For heat exhaustion, offer cool water if the person can drink safely. For suspected heat stroke, call 997 or 911 immediately, cool continuously and give nothing by mouth (MOH).
- **Higher risk:** infants, older people, outdoor workers, people on some medicines, pilgrims. Never leave a child or pet in a parked car; a closed car heats far above outside air within minutes—do not rely on a cracked window (**general knowledge**).
- **Workers:** midday work ban (12:00–15:00, 15 Jun–15 Sep, private sector) is an HRSD rule (`references/business/hr-and-workforce.md`, 19911 line); covers direct sun, not indoor/non-private work. Humid heat is worse than dry heat at the same reading (`references/business/events-weather-and-safety.md`).

### Floods and storms

- NCM uses yellow, orange and red alerts by governorate (`references/business/events-weather-and-safety.md`). Red means severe weather or floods: follow Civil Defence instructions.
- **Do not cross flooded roads or wadis** on foot or by car; water depth and road damage are hidden (**general knowledge**). Move away from wadi beds, underpasses and low parking; do not film from the water's edge.
- Cell-broadcast alerts with a loud tone warn of severe weather (**secondary-only**); follow them, then check Anwaa or NCM. If trapped or in water: 998 or 911, then 997 for injuries.
- Dust storms cut visibility: pull over, lights off, do not stop on the road (**general knowledge**; check traffic authority advice).

### Road accidents

Najm records minor accidents for insurance and assigns fault shares; it needs >=1 insured vehicle, no injury and a covered location, and is an insurance assessor, not traffic police (`references/core/government-services.md`, **secondary-only**).

Minor accident, no injury:
1. Stop, hazard lights on, check everyone is unhurt.
2. Photograph both cars, plates, damage and road layout before moving.
3. Move cars only if blocking traffic or creating danger (traffic-code article number **unverified**).
4. Report via Najm app/hotline or Absher Vehicle Services (**secondary-only**). Have licence, registration, ID and insurance ready.
5. Do not agree a fault share by chat or hand over money at the scene.

Call traffic police (993) or 911 and wait if anyone is hurt, neither car is insured, a driver left or the site is outside Najm coverage. Injury/death cases follow traffic authority rules; give no fault or compensation advice. Fines and objections: `references/core/government-services.md`.

### What an agent must not do

- Delay a call to gather facts; give the number first.
- Tell someone to ignore symptoms, drive while unwell, or take medicine for them.
- Say help is "on the way" or promise response times (no source gives guaranteed times).
- Share location, ID, medical data or family details without explicit permission, including in group chats.
- Treat any message asking for a Nafath code, OTP or payment "for rescue" or "for a fine" as real ([scams and fraud](../compliance/scams-and-fraud.md)).
- Rely on a number from a search summary or forum without its label.

## Sources

[Sources for this guide](../citations/core/emergencies-and-safety.md)