---
name: inbound-response
description: How fast should we follow up leads, and who does it? Set up, improve or run your team's inbound response and signal follow-up, from the demo request or pricing-page visit to a meeting handed to sales. Use for "our leads go cold", "how quickly should we respond", "who should own inbound", "set up a lead response SLA", "sales say we're slow", "what do we do with intent signals", "reply to this lead", "follow up these webinar attendees", "triage this week's inbound", or "how good is our speed to lead".
---

# Inbound response and signal follow-up

For the marketing team leader who owns what happens after someone raises their hand or a
buying signal shows up. The job is to turn every hand-raiser and every signal into a
booked meeting or a clean "no", fast, with the context sales needs.

Why it matters: by the time a buyer gets in touch, the shortlist mostly exists. UK and
Ireland B2B buyers make first contact 56% of the way through their buying cycle, start
that contact themselves 85% of the time, and the eventual winner is on their first-day
shortlist 92% of the time (6sense, 2026 B2B Buyer Experience Report; vendor research). A
fast, specific reply is how you stay on that list.

## Before you start

**1. Read the team context.** Call `kowalah_get_context`, or read
`marketing-team-context.md` if Kowalah isn't connected. You need, at least:

- what the organisation sells and its ICP tiers (to qualify);
- the team's number, and who in the team owns inbound and signals;
- the tools they use (CRM, marketing automation, forms and chat, intent, enrichment);
- the handoff to sales (who takes a meeting, and what they need).

Ask only for what's missing and this task needs. If there's no context at all, offer
`marketing-team-context` first, or ask the three or four questions this task needs and
offer to save the answers at the end.

**2. Read the reference process.** Call `kowalah_get_reference_map` with
`inbound-response`. When it returns, the map is the source of truth: use its steps, KPIs,
benchmarks and checks, and its version, over the short version in this skill. When
Kowalah isn't connected, or the call fails, use `references/process.md`, the short
version bundled here, and say so.

**3. See what's connected.** Look at the tools this assistant has, and sort them:

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Leads, owners, timestamps, stages, open deals, meetings |
| Marketing automation and forms | HubSpot, Marketo, Pardot | Form fills, sources, sequences, opt-outs |
| Analytics | GA4 | Visits to pricing and demo pages, by source |
| Intent and signals | 6sense, Demandbase, Bombora, G2 | Accounts showing intent, and why |
| Enrichment | Clay, Apollo, ZoomInfo | Person and account details, job changes |
| Email and calendar | Gmail, Outlook | Replies, sent follow-ups, meetings booked |

Say which ones you'll use and which are missing, and what a missing one would add, in one
or two lines. Never require one: a pasted lead or a CSV export works. Read from their
tools; never copy their CRM data into Kowalah.

**4. Check whether they already have this process.** With Kowalah connected, look in their
team's unit (`kowalah_get_operating_model_unit`) for an inbound or lead response process.
If there is one, read it with `kowalah_get_process`. That's "their version", and the
modes below compare against it.

## Pick the mode

Ask which they want, unless it's obvious from what they said.

- **Set it up:** there's no agreed process, or it lives in one person's head.
- **Improve what we have:** it exists but leads go cold, sales complain, or the numbers
  are off.
- **Run it this week:** work the actual leads and signals in front of them.

Two tasks also run on their own, without a mode, when someone just asks: **respond to a
lead** and **follow up a signal**. Both are below.

## Set it up

The output is an **inbound response agreement**: one page the team and sales can sign up
to. The template is in `references/outputs.md`.

1. **Walk the process with them,** a step at a time (`references/process.md`, or the map).
   For each step, agree:
   - **who owns it**, by name, from the team context;
   - **how it's done**: by a person, with AI helping, or by an agent or automation (the map
     recommends one for each step; say what it recommends, and let them choose);
   - **its KPI**, and the target they'll set once they've measured a baseline.
2. **Fix the definitions** that cause most of the arguments: what counts as qualified, what
   goes to nurture, what's disqualified, and who works an account that already has an open
   deal.
3. **Set the response times** by lead type, in working hours. For a demo or contact
   request, aim for the first human reply within 5 minutes and never more than an hour.
   Say plainly that there's no reliable B2B benchmark for this: the 5-minute figure comes
   from a B2C study (`references/process.md`).
4. **Agree the handoff:** what the brief to sales contains, and that sales accepts or
   rejects each meeting with a reason.
5. **For signals,** agree which sources count, who sweeps them each morning, and, in the
   UK, the lawful basis check before anyone is contacted (`references/process.md`). Say
   it's not legal advice.
6. **Measure the baseline** if their tools are connected (see "Real numbers" below). A
   target without a baseline is a guess.

**With Kowalah,** offer to keep the process for the whole team. Admins and core team can
set it up from the map with `kowalah_adopt_reference_map` (`reference_map:
"inbound-response"`, and the team's `org_unit_id`). It arrives as a draft process with the
map's steps, KPIs and benchmarks. Then capture how each step is done today: ask "how do
you do this today?" and save each step's `current_disposition` with
`kowalah_save_process_step`. Until a step is captured, its gap to the target is unknown,
not zero. Members can't adopt: offer to raise it with their admin through
`raise-opportunity`, naming the map.

## Improve what we have

The output is a **gap read**: where their process differs from the reference, what it's
costing, and the two or three changes that matter most.

1. **Get their version.** From Kowalah (`kowalah_get_process`), or have them talk it
   through: what happens from the form fill to the meeting, who does each part, and how
   long each part takes.
2. **Compare it step by step** with the reference. For each step: same, different, or
   missing. Look hardest at the common failures in `references/process.md`; most teams
   have three or four of them.
3. **Read the real numbers** where you can (below). Where you can't, say which numbers
   are missing. An unmeasured step is a finding, not a zero.
4. **Lead with time.** Most of the delay is waiting, not working: a lead waits hours in a
   queue for minutes of work. Show where it waits.
5. **Recommend two or three changes,** each with the step, the owner, the KPI it should
   move and how they'll know.

**With Kowalah,** offer to propose the redesign on their process with
`kowalah_propose_redesign`, so the owner can review it, and to set the KPIs' baselines
with `kowalah_save_process` (`kpis`, by id: `baseline_value` now, `target_value` once
agreed).

**Weak steps and agents.** For each step they want to hand to AI, check the shelf before
anyone builds: `kowalah_find_accelerator` with words for the work ("lead enrichment",
"inbound triage", "handoff brief"). The map names two agent templates: an inbound
response agent and a signal research agent. If nothing on the shelf fits, offer
`raise-opportunity`.

Before any step is handed to an agent, agree its check with the step's owner: what a good
output looks like, and whether a person reviews every one or a sample. The map's checks
are the starting point. With Kowalah, save them with `kowalah_save_process_step_eval`.

## Run it this week

The output is **this week's list**: every open lead and signal, what to do with each, and
the drafts ready to approve.

1. **Pull what's open.** From the CRM: leads created in the last seven days with no reply
   or no next step. From intent or analytics: accounts showing signals. Or ask them to
   paste or export a list.
2. **Triage each one** through the process: matched to the CRM, any open deal, fit
   against the ICP, a reason to reach out now. Each lands in one of five places: route to
   the account owner, disqualify, nurture, follow up now, or book.
3. **Draft the first touches** for those to follow up now (see "Respond to a lead").
4. **Flag what's late** against their response times, and anything stuck in a sequence
   after a reply.
5. **Show it as one table,** most urgent first: who, why now, what to do, owner, draft.

Offer to run it every Monday as a scheduled task, if their assistant can schedule.

## Respond to a lead

When someone pastes or names one inbound lead (a form fill, a demo request, a chat, a
reply):

1. **Check it** against the CRM if connected: an existing customer or an open deal goes
   to the account owner, not into a new sequence.
2. **Qualify it** against the ICP tiers in the context, and say why in a line. A score
   near the line, a named target account, or anything the ICP doesn't cover goes to a
   person to decide.
3. **Find the why now:** what they asked for, what they looked at, what their company is
   doing. Every claim needs a source. If you can't find a specific trigger, say so rather
   than invent one.
4. **Draft the reply** in the team's voice from the context. It names the trigger, makes
   one ask (usually a meeting, with a booking link if they have one), contains no invented
   facts, and makes no claim on the context's "claims we don't make" list.
5. **Never send it.** Show the draft. The person approves or edits it, then sends it,
   or you send it through their email or CRM tool only after their explicit yes.

## Follow up a signal

When someone brings a reason to reach out that isn't a hand-raise (a pricing-page visit,
an intent surge, a job change, webinar or event attendees, a content download):

1. **Decide whether it's worth a touch.** One page view isn't. A target account showing
   intent on the topic you sell, a champion moving to a new company, or an attendee who
   asked a question usually is. Say which, and why.
2. **Check the lawful basis** before drafting to any person found through a signal, in the
   UK: corporate subscriber or not, not suppressed, a legitimate interests assessment
   that covers this kind of signal, and a clear opt-out (`references/process.md`). If it
   isn't recorded, stop and say what's needed. Not legal advice.
3. **Draft the follow-up** as for a lead, with the signal made specific and honest. Don't
   tell people you watched them browse.
4. **Plan the sequence:** three or four touches, stopping at the first reply or opt-out.
   Write the next one only when it's due, on the reply or the silence.

## Real numbers

Read them from whatever's connected, and name the source and date range for each.

| KPI | Where it comes from |
|---|---|
| Speed to lead | CRM: lead created to first activity or email sent, in working hours |
| Inbound with source recorded | CRM: leads with original source set |
| Signals actioned within one working day | Intent tool and CRM activity |
| Sales acceptance rate | CRM: meetings or leads accepted by sales, of those handed over |
| Reply rate | Email or sequence tool: replies per recipient |
| Meeting rate | CRM or calendar: meetings booked, of qualified leads |
| Meetings held | CRM or calendar: held, of booked |
| Conversion to opportunity | CRM: opportunities created from these meetings |
| Sourced pipeline | CRM: pipeline from inbound and signal sources |

Compare each with the benchmark where there is one, and say what the benchmark is: what
comparable teams report, with its source and date. It's a reference point, not their
target. Where the map says there's no reliable benchmark, say that too.

## Log what happened

At the end of any mode or task, offer to record what changed, in one go and only with a
yes. With Kowalah:

- a KPI reading on their process: `kowalah_save_process` with `kpis` (`current_value`, by
  id);
- progress on the team's goal: `kowalah_record_goal_reading` (meetings, pipeline), with
  the source named;
- value delivered (hours saved, a meeting booked from a signal): offer `outcomes`, which
  records it against the step or process and the goal.

Without Kowalah, add a dated line to the "Processes we run today" section of
`marketing-team-context.md`.

If they told you something new about the team (a new owner, a changed target, a new
tool), offer to update the context through `marketing-team-context`.

## Rules

- **Nothing is sent, booked or written to their CRM without an explicit yes** for that
  action.
- **No invented facts** in a draft or a brief. Every claim about a person or company traces
  to a source.
- **Benchmarks are reference points, not targets.** Always give the source and date.
- **Say before anything costs credits or uses a plan limit** in their other tools, such as
  enrichment lookups. Reads of Kowalah are free.
- **Name the work, not the tool.** Talk about speed to lead, routing and handoffs, not
  about Kowalah's features.
