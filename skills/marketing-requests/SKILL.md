---
name: marketing-requests
description: Everyone wants something from marketing. How do we say yes or no? Run, improve or set up how requests from sales, product and leadership reach the team, get triaged against the number, and get a clear answer. Not for running a campaign (`campaign-planning`) or the content workflow (`content-production`). Use for "sales keeps asking for one-pagers", "we can't say no to anything", "set up a marketing request form", "how do we prioritise requests", "too many ad hoc asks", "triage this week's requests", "help me turn this request down", or "my team is drowning in favours".
---

# Marketing requests

For the marketing team leader whose week gets eaten by requests: a deck for a deal, a
one-pager for product, a webinar the CEO promised. The job is one way in, a fair way to
decide, a clear answer for every request, and a team that spends its time on the number.

Most request problems aren't about volume. They're about requests arriving everywhere,
nobody deciding, and "yes" being the default because "no" has no reason attached.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks from memory and present them as Kowalah's.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. Triage
depends on it: the team's number, what the team owns, who owns what, and the `handoffs`
section. Ask only for what's missing. If the number isn't set, triage has nothing to weigh
against: offer `marketing-team-context` first.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| Project or work tracker | Asana, Jira, Monday, Linear | Open requests, owners, due dates, how long they wait |
| Chat | Slack, Teams | Where requests actually arrive |
| Email | Gmail, Outlook | Requests sent to the team or to the leader directly |
| CRM | HubSpot, Salesforce | Which deals a sales request is for, and what they're worth |
| Forms | HubSpot, Google Forms, Typeform | The intake form, if there is one |

Say which you'll use and what's missing. A pasted list of this week's asks works too.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `marketing-requests`. When they have their
   own process, use the map only to compare: where theirs differs, benchmarks their KPIs
   don't have, and anything the map has added since they set theirs up. Theirs wins
   wherever the two differ: offer changes, never make them. When they have no process of
   their own, the map is the starting point. Use it as it returns it (`why_it_matters`,
   `steps` and `transitions`, and each step's `recommended_disposition`,
   `redesign_pattern`, `escalation_trigger`, `kpis` and `checks`), say which version, and
   apply it to the work now. Offer to set it up as their own only after a win.
3. **Neither:** say plainly that Kowalah has no reference process for this yet, and build
   the process with them from how they work today and good practice. Label it as theirs,
   not a Kowalah reference, and quote no benchmark you can't source. Offer to keep it in
   Kowalah as the team's own.

Say which one you're running from. In the rest of this skill, "the process" means that one.

**If Kowalah isn't connected,** say that connecting keeps the team's rules and owners in
one place for everyone who triages, and offer to connect it (`marketing-team-context` has
the steps). Carry on with the principles at the end of this skill.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** triage what's open now.

- **Set it up:** requests arrive anywhere and nobody decides.
- **Improve what we have:** there's a form or a queue, but it's ignored or bypassed.

## Help with this one

The output is **this week's triage**: every open request with a decision, an owner and a
reply ready to send.

1. Pull open requests from wherever they arrive, or ask for a paste.
2. Check each one has what the agreement asks for. If not, draft the question back.
3. Weigh each against the number and capacity, and propose a decision with a one-line
   reason.
4. Draft the replies. Never send them without a yes.
5. Show one table, deadlines first.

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

## Say no well

When they need to turn a request down, or push it back: draft a short reply that thanks
them, says what the team is working on instead and why it matters to the number, offers
what it can (later, smaller, a template, someone else who owns it), and leaves the door
open. Firm, specific and friendly. Never send it without a yes.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map` and the
  team's `org_unit_id`, then capture how each step is done today with
  `kowalah_save_process_step` (`current_disposition`). Members suggest it to their admin
  through `raise-idea`.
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
  `kowalah_propose_process_change`. If nothing fits, offer `raise-idea`.

## Real numbers

The tracker holds requests, owners, dates and how long each waited. Chat and email show
the requests that never reached the tracker. The CRM shows what a sales request was for.
Name the source and date range for each. A number that can't be read is a finding, not a
zero.

## Log what happened

Offer to record what changed, only with a yes: a reading on the number the work moves with
`kowalah_record_reading` (a KPI on the process or the team's number; a target on it moves
too), and time won back through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`. If they told you something new about the team, offer to update
the context.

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
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
