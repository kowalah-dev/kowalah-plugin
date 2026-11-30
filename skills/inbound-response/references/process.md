# Inbound response and signal follow-up: the short version

A summary of Kowalah's published reference map "Inbound response and signal follow-up"
(version 1, 28 November 2026). When Kowalah is connected, read the map itself with
`kowalah_get_reference_map` and use it over this file.

**Fits:** B2B demand gen teams of 2 to 20, with inbound volume and at least one intent or
signal source. **Owner:** the demand gen manager. **Run by:** demand gen marketers, BDRs or
SDRs.

## Two ways in

| Step | What happens | Who or what runs it | Done when |
|---|---|---|---|
| E1. Capture inbound | Form fills, demo requests, chat and downloads land as leads | Automated: forms and chat post straight into the CRM with source and UTM | Every lead has source, owner and timestamp within 5 minutes |
| E2. Daily signal sweep | Intent surges, target-account visits, job changes, review-site activity | An agent each morning: removes noise, lists the accounts worth a touch today with the signal behind each | Each account has its signal and source attached |

E2 escalates to a person when a source fails or returns nothing, when there are more
accounts than the team can work today, or when a contact has no recorded lawful basis.

## Seven shared steps

| Step | Who or what runs it | Goes to a person when | Check |
|---|---|---|---|
| 3. Enrich and match | An agent enriches person and account, matches to the CRM, removes duplicates, checks for open deals | No confident match, an unresolved duplicate, or an open deal or customer | No outreach into an open deal |
| 4. Score and qualify | An agent scores fit against the ICP tiers and intent against the signal, and says why | A score near the line, a named target account, or anything the ICP doesn't cover | A sample re-checked against the ICP each week |
| 5. Research the "why now" | An agent writes a short brief: who they are, what the account is doing, what triggered this, the one thing worth saying | No specific trigger, or a claim with no source | Every claim sourced |
| 6. Draft the first touch | AI drafts a reply that names the trigger; the marketer approves or edits | Always: a person approves | Names the trigger, one ask, no invented facts, house tone |
| 7. Send and follow up | Sends the approved touch, then drafts each follow-up on the reply or silence; the marketer approves | Always: a person approves each touch | Stops on any reply or opt-out; opt-outs written to the CRM |
| 8. Book the meeting | Automated: a scheduling link books straight into the right seller's calendar | | |
| 9. Hand off to sales with a brief | An agent writes the brief into the CRM and the invite: trigger, research, what was said | Sales rejects, or no owner for the account | Sales accepts or rejects with a reason, which feeds step 4's weekly check |

The follow-up loop runs three touches typically, four at most.

## Five ways out

| From | Label | Outcome |
|---|---|---|
| 3 | Existing customer or open deal | Routed to the account owner |
| 4 | Spam, student, competitor or out of ICP | Disqualified |
| 4 | Fit, but no timing | Nurture |
| 7 | No reply by the end of the sequence | Nurture |
| 9 | Handed off to sales | Success: a meeting with sales |

## KPIs and benchmarks

Benchmarks are what comparable teams report: reference points, not targets. A team sets
its own targets once it has measured its own baseline.

| Step | KPI | Benchmark |
|---|---|---|
| E1 | Speed to lead (minutes, lower is better) | No reliable B2B benchmark. Aim for a first human reply within 5 minutes in working hours, 1 hour at most. Directional only: conversion fell 31% when the first call moved from 5 to 30 minutes (INFORMS, *Operations Research*, 2023; a B2C study) |
| E1 | Inbound with source recorded | Aim for 100% |
| E2 | Signals actioned within one working day | No reliable benchmark yet |
| E2 | Signal-to-meeting rate | No reliable benchmark yet |
| 3 | Match rate to existing CRM records; duplicates created | No reliable benchmark yet |
| 4 | Sales acceptance rate | No reliable benchmark: Forrester holds there's no universal waterfall benchmark. This is the real test of qualification |
| 4 | Disqualification share | About 14% of demo requests are screened out (Chili Piper, 2024 Benchmark Report on Demo Form Conversion Rates, published 2025; vendor data). Context, not a target |
| 5 | Briefs naming a specific trigger | Aim for 100% |
| 6 | Drafts approved without edits; minutes per draft | Measure from your own use |
| 7 | Reply rate | 3% for generic outbound sales sequences, replies per recipient (Hunter, State of Email Outreach 2026). Signal-led outreach is reported at roughly three times that (lemlist, 2026; vendor, observational). No benchmark for replies to inbound leads |
| 8 | Meeting rate, of qualified | 62% median, bookings not meetings held, for 100 to 2,500-employee companies already using instant booking (Chili Piper, 2026 Web Conversion Benchmark, Mid-Market Edition). RevenueHero (2026) gives the same median |
| 8 | Days from first touch to meeting | No reliable benchmark yet |
| 9 | Meetings held, of booked; conversion to opportunity | No reliable benchmark yet |
| Process | Sourced pipeline; hours per booked meeting | Your own figures |

All benchmarks checked 28 November 2026.

## Where it usually goes wrong

1. **Nobody owns the queue.** Leads land in a shared view, everyone assumes someone else
   has it, and the first reply comes the next day.
2. **Speed is measured from the wrong moment.** From when the lead became an MQL, or when
   it was assigned, rather than when they filled in the form. The clock looks fine and the
   buyer has waited hours.
3. **Routing ignores reality.** Round robin to someone on holiday, or no rule for out of
   hours, so the fastest leads wait longest.
4. **Outreach lands on an open deal.** Marketing sequences a contact the account executive
   is already talking to. Check the CRM first, every time.
5. **The reply is generic.** "Thanks for your interest" with no reference to what they
   asked or looked at. Name the trigger.
6. **Qualification isn't agreed with sales.** Marketing passes what it calls qualified,
   sales rejects it with no reason recorded, and nobody learns. Agree the definition, and
   make every rejection carry a reason.
7. **The sequence doesn't stop.** A follow-up goes out after they've replied or opted out.
8. **Signals are worked without a lawful basis.** In the UK, contacting someone found
   through a signal needs the check below first.
9. **The handoff has no context.** Sales gets a name and a time, not the trigger, the
   research and what was said, and opens the call cold.
10. **Nurture is a black hole.** "Fit, but no timing" goes into a list nobody looks at
    again. Agree what brings them back.
11. **Success is counted at booking.** Meetings booked look good; meetings held and
    opportunities created are what count.

## The UK lawful basis check for signal-sourced contacts

Before the first touch to anyone found through a signal (step E2), all five must hold:

1. The address belongs to a corporate subscriber (a limited company, LLP or Scottish
   partnership). Sole traders, ordinary partnerships and personal addresses need consent
   or the soft opt-in. If in doubt, treat them as an individual.
2. They're not on the suppression list and haven't objected.
3. A recorded legitimate interests assessment covers this kind of signal and message
   (purpose, necessity, balance).
4. They'll be told where their data came from, and that they can object, no later than
   the first contact.
5. Every message identifies the sender and carries a working opt-out.

This is a summary of UK GDPR and PECR as they apply here, not legal advice.

## Agent templates

- **Inbound response agent:** captures, enriches, qualifies, researches and drafts for
  hand-raisers, then books and hands off (E1, 3 to 9). Owned by the demand gen manager.
- **Signal research agent:** sweeps signal sources daily and prepares the accounts worth a
  touch (E2, 3 to 6). Owned by the demand gen manager.
