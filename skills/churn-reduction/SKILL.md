---
name: churn-reduction
description: Which customers are at risk, and what do we do? Run, improve or set up how your team keeps and grows customers, alongside customer success. Spot the ones at risk of leaving and act in time, treat renewal as year-round work, and find who's ready to buy more. Not for a new customer's first weeks (`customer-onboarding`). Use for "who's at risk of churning", "why are customers leaving", "what do we send this at-risk customer", "set up a health score", "renewals are coming up", "build a save play", "marketing's role in retention", "what did churn cost us last quarter", "who should we upsell", "why don't customers buy more", "who owns expansion", or "plan a customer roundtable".
---

# Churn reduction, retention and expansion

For the marketing team leader who shares the number after the sale. Customer success
usually owns each account and the renewal; marketing often owns the plays that reach many
customers at once: the re-engagement campaigns, the content, the customer stories and the
signals from email and the website. The job is to spot customers at risk early, act
before the renewal conversation, learn why customers leave, and grow the ones who stay.

By the time a customer says they're leaving, it's usually too late. This process finds the
signs earlier and makes sure someone acts on each one.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they have one, with
the reference map behind it. That way it stays current. Never
write steps, KPIs or benchmarks from memory and present them as Kowalah's or as sourced.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need what the organisation sells and to whom, the team's number (and whether retention or
revenue kept is part of it), who owns renewals and accounts, the handoffs with customer
success, and the team's voice. Ask only for what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce | Renewal dates, contract value, owners |
| Customer success platform | Gainsight, ChurnZero, Vitally | Health scores, risk flags, tasks |
| Product usage | Amplitude, Mixpanel, Pendo | Logins and feature use, rising or falling |
| Support desk | Zendesk, Intercom, Freshdesk | Ticket volume, escalations, sentiment |
| Billing | Stripe, Chargebee, Xero | Failed payments, downgrades, cancellations |
| Survey | Delighted, Typeform | NPS and feedback |
| Marketing automation | HubSpot, Marketo, Customer.io | Email engagement, campaign responses |

Say which you'll use and what a missing one would add. Never require one. Never copy
customer data into Kowalah.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `churn-reduction`. When they have their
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

**If Kowalah isn't connected,** say that connecting keeps the team's process and its KPIs
in one place for marketing and customer success, and offer it (`marketing-team-context`
has the steps). Then carry on with the principles at the end.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** work the customers who look at risk now.
- **Set it up:** risk is spotted by gut feel, or only at renewal.
- **Improve what we have:** there's a health score, but customers still leave by surprise.

Three tasks also run on their own: **what do we send this at-risk customer**, **why did
this customer leave** and **spec an agent to watch for risk**.

## Help with this one

The output is an **at-risk list with plays**: who looks at risk, why, the play for each,
the owner and the draft.

1. Pull customers with renewals coming up and those showing risk signals.
2. For each, give the signals with their source, and how sure you are.
3. Pick the play and the owner. Draft marketing's touches. Never send them.
4. Show one table, most urgent first.

Offer to run it every Monday as a scheduled task, if their assistant can schedule.

## Set it up

The output is a **retention plan**: the risk signals, who acts on each, and the plays.
The frame is in `references/outputs.md`.

1. **Agree the signals** of risk from their own customers who left: usage falling, the
   champion leaving, tickets rising, a failed payment, silence before renewal. Prefer
   signals they can read from a connected tool.
2. **Agree who acts on each,** and how fast: customer success for one account, marketing
   for plays that reach many.
3. **Write the plays:** what's sent or done for each kind of risk, in the team's voice.
4. **Agree how they'll learn why customers leave:** an exit conversation, with the reason
   recorded consistently.
5. **Measure the baseline** from the connected tools.

## Improve what we have

The output is a **gap read**: where it differs from the reference (or from good practice,
labelled as such), what it costs, and two or three changes.

1. Get their version, from Kowalah or from them.
2. Compare it step by step. Look hardest at signals nobody acts on, a health score that
   didn't predict who left, and exit reasons nobody records.
3. Check the signals against reality: did the customers who left show them first?
4. Read the real numbers; say which are missing.
5. Recommend two or three changes, each with step, owner, what it should move and how
   they'll know.

## What do we send this at-risk customer

Read what's on record about the account. Say what the risk is and how sure you are. Draft
a touch that's useful to them (a result they haven't reached, a feature they haven't
used, a person to talk to), in the team's voice. Never pretend not to know they're
struggling, and never send it without a yes.

## Renewal is year-round

Treat renewal as work that runs all year, not a conversation in the last month. Know who
owns each renewal, check value delivered against what the customer bought it for well
before the date, and start the renewal conversation early enough to fix what's wrong.

## Grow the customers who stay

1. **One clear owner for upsell and cross-sell.** Agree who it is (account management,
   customer success or sales) and what marketing feeds them. Without one owner, nobody
   does it.
2. **Interview customers who did and didn't expand,** regularly. Ask what made them buy
   more, or what stopped them. Keep their words apart from the team's assumptions.
3. **Bring customers together by persona:** roundtables, small events and peer groups
   where customers learn from each other. Expansion often starts there.
4. **Marketing's plays:** content and campaigns for the next use case, aimed at customers
   whose usage or goals say they're ready. Nothing goes to a customer without the account
   owner's yes.

## Why did this customer leave

Separate what the customer said from what the team assumes, quote them accurately, and
say what would settle it.

## Spec an agent to watch for risk

The output is an **agent spec** (frame in `references/outputs.md`): the signals it reads,
from which tools, what it flags, to whom, and when a person decides. Check the shelf first
with `kowalah_find_accelerator`.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **With a published map:** admins and core team adopt it with
  `kowalah_adopt_reference_map` and the team's `org_unit_id`, then capture how each step
  is done today with `kowalah_save_process_step` (`current_disposition`). Members can ask
  through `raise-idea`.
- **Without one:** offer to save their own process with `kowalah_save_process` and
  `kowalah_save_process_step` (owners, `current_disposition`), and its KPIs through
  `kowalah_save_process` `kpis` (`baseline_value` now, `target_value` once agreed,
  `benchmark_value` only with a `benchmark_source`).
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "churn
  risk", "health score"). Agree an agent's check with the step owner and save it with
  `kowalah_save_process_step_eval`. Propose changes with `kowalah_propose_redesign` or
  `kowalah_propose_process_change`. If nothing fits, offer `raise-idea`.

## Real numbers

The CRM and billing hold renewals, cancellations, downgrades and revenue kept. Product
usage and the support desk hold the early signals. The customer success platform holds
health and risk flags. Name the source and date range for each. A reason for leaving
nobody records is a finding.

## Log what happened

Offer, in one go and only with a yes: a reading on the number the work moves with
`kowalah_record_reading` (a KPI on the process or the team's number; a target on it moves
too), and value delivered (a customer kept) through `outcomes`. Without Kowalah, add a
dated line to `marketing-team-context.md`. Offer to update the context if something
changed.

## Principles that hold whatever the version

- Risk shows up in behaviour long before the renewal conversation.
- Every signal has an owner and a time to act.
- Learn from the customers who left: did they show the signals first?
- A play is useful to the customer, not a discount by reflex.
- Record why customers leave in the same words every time.
- Marketing reaches many customers at once; customer success owns the account.
- Count revenue kept, not touches sent.

## Rules

- **Nothing is sent or written to their tools without an explicit yes.**
- **No invented facts** about a customer or why they might leave.
- **Customer quotes are accurate** and attributed only as the customer allows.
- **No steps, KPIs or benchmarks from memory** presented as Kowalah's or as sourced.
- **Name the work, not the tool.**
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
