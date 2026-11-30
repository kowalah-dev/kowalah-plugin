---
name: marketing-requests
description: Everyone wants something from marketing. How do we say yes or no? Set up, improve or run how requests from sales, product and leadership reach the team, get triaged against the number, and get a clear answer. Use for "sales keeps asking for one-pagers", "we can't say no to anything", "set up a marketing request form", "how do we prioritise requests", "too many ad hoc asks", "triage this week's requests", "help me turn this request down", or "my team is drowning in favours".
---

# Marketing requests

For the marketing team leader whose week gets eaten by requests: a deck for a deal, a
one-pager for product, a webinar the CEO promised. The job is one way in, a fair way to
decide, a clear answer for every request, and a team that spends its time on the number.

Most request problems aren't about volume. They're about requests arriving everywhere,
nobody deciding, and "yes" being the default because "no" has no reason attached.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah's reference map** when there is one, so it stays
current. Never write steps, KPIs or benchmarks from memory and present them as Kowalah's.

## Before you start

**1. Read the reference process.** Call `kowalah_get_reference_map` with
`marketing-requests`.

- **If it returns,** use it as it returns it: `why_it_matters`, `steps` and
  `transitions`, each step's `recommended_disposition`, `redesign_pattern`,
  `escalation_trigger`, `kpis` and `checks`. Say which version you're using.
- **If there's no published map,** say plainly that Kowalah has no reference process for
  this yet. Build the process with them, from how requests arrive today and good practice,
  and label it as theirs, not a Kowalah reference. Quote no benchmark you can't source.
- **If Kowalah isn't connected,** say that connecting keeps the team's rules and owners in
  one place for everyone who triages, and offer to connect it (`marketing-team-context`
  has the steps). Carry on with the principles at the end of this skill.

**2. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. Triage
depends on it: the team's number, what the team owns, who owns what, and the `handoffs`
section. Ask only for what's missing. If the number isn't set, triage has nothing to weigh
against: offer `marketing-team-context` first.

**3. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| Project or work tracker | Asana, Jira, Monday, Linear | Open requests, owners, due dates, how long they wait |
| Chat | Slack, Teams | Where requests actually arrive |
| Email | Gmail, Outlook | Requests sent to the team or to the leader directly |
| CRM | HubSpot, Salesforce | Which deals a sales request is for, and what they're worth |
| Forms | HubSpot, Google Forms, Typeform | The intake form, if there is one |

Say which you'll use and what's missing. A pasted list of this week's asks works too.

**4. Check for their own version.** Look in the team's unit
(`kowalah_get_operating_model_unit`) for an intake or request process, and read it with
`kowalah_get_process`. Where theirs and the reference differ, theirs comes first.

## Pick the mode

- **Set it up:** requests arrive anywhere and nobody decides.
- **Improve what we have:** there's a form or a queue, but it's ignored or bypassed.
- **Run it this week:** triage what's open now.

## Set it up

The output is a **request intake and triage agreement**: one page the team and the teams
that ask can live with. The frame is in `references/outputs.md`.

1. **One way in.** Agree where requests go and what a request must say: who it's for, what
   it should achieve, the deadline and why, and what happens if it isn't done.
2. **Agree how to decide.** Weigh each request against the team's number and what the team
   owns, from the context. Agree a short set of outcomes: yes, yes later, yes if something
   else stops, not marketing's job (with who it belongs to), or no.
3. **Agree who decides,** by type, from who owns what. The leader decides the hard ones,
   not every one.
4. **Agree response times:** how fast a requester hears the decision, not how fast the work
   is done.
5. **Set aside capacity** for requests, so the planned work isn't the thing that slips.
6. **Agree the review:** what was asked, what was done, and what it did for the number.

## Improve what we have

The output is a **request review**: where requests come from, what they cost, and the two
or three changes that matter most.

1. **List last month's requests,** from the tracker, chat and email: who asked, what for,
   how long they waited, how long they took.
2. **Find the bypasses.** Requests that skipped the queue, and who sent them.
3. **Weigh the work against the number.** How much of the team's time went on requests
   that moved it?
4. **Find the repeats.** A request that comes every week is a template, a self-serve asset
   or an agent, not a request.
5. **Recommend changes,** each with the owner, the KPI it should move and how they'll know.

## Run it this week

The output is **this week's triage**: every open request with a decision, an owner and a
reply ready to send.

1. Pull open requests from wherever they arrive, or ask for a paste.
2. Check each one has what the agreement asks for. If not, draft the question back.
3. Weigh each against the number and capacity, and propose a decision with a one-line
   reason.
4. Draft the replies. Never send them without a yes.
5. Show one table, deadlines first.

## Say no well

When they need to turn a request down, or push it back: draft a short reply that thanks
them, says what the team is working on instead and why it matters to the number, offers
what it can (later, smaller, a template, someone else who owns it), and leaves the door
open. Firm, specific and friendly. Never send it without a yes.

## Keep it in Kowalah

- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map` and the
  team's `org_unit_id`, then capture how each step is done today with
  `kowalah_save_process_step` (`current_disposition`). Members suggest it to their admin
  through `raise-opportunity`.
- **Without a map,** offer to save their process with `kowalah_save_process` and
  `kowalah_save_process_step`: each step with its owner and how it's done today. Add KPIs
  with `kowalah_save_process` `kpis`: `baseline_value` now, `target_value` once agreed, and
  `benchmark_value` only with a `benchmark_source`.
- **The rules everyone triages by** belong in the team context. Offer to save the agreed
  outcomes and owners to the team layer through `marketing-team-context`.
- **Repeat requests and weak steps:** check the shelf with `kowalah_find_accelerator` (for
  example "request intake", "sales one-pager"). Before a step goes to an agent, agree its
  check with the owner and save it with `kowalah_save_process_step_eval`. Propose changes to
  an existing process with `kowalah_propose_redesign` or
  `kowalah_propose_process_change`. If nothing fits, offer `raise-opportunity`.

## Real numbers

The tracker holds requests, owners, dates and how long each waited. Chat and email show
the requests that never reached the tracker. The CRM shows what a sales request was for.
Name the source and date range for each. A number that can't be read is a finding, not a
zero.

## Log what happened

Offer to record what changed, only with a yes: a KPI reading with `kowalah_save_process`
`kpis` (`current_value`), progress on the team's goal with `kowalah_record_goal_reading`,
and time won back through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`. If they told you something new about the team, offer to
update the context.

## Principles that hold whatever the version

- One way in. A request that arrives anywhere else gets pointed there, kindly.
- Every request is weighed against the number, not against who asked.
- Every requester gets a decision quickly, even when the work comes later.
- A no carries a reason and, where possible, an alternative.
- Capacity for requests is set aside on purpose, not taken from planned work.
- A request that repeats becomes a template, an asset or an agent.
- The leader decides the hard calls, not every call.

## Rules

- **Nothing is sent, and nothing is changed in their tracker, without an explicit yes**
  for that action.
- **No invented facts** about requests, deals or people.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits** in their other tools.
- **Name the work, not the tool:** intake, triage, decisions, capacity.
- **Stay fair to the requester.** The aim is a good decision, not a reason to refuse.
