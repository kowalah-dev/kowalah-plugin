---
name: customer-onboarding
description: Why do new customers take so long to get value, and what do we do about it? Run, improve or set up how your team welcomes new customers and gets them to their first result, alongside customer success. Not for customers at risk, renewals or expansion (`churn-reduction`). Use for "new customers take too long to get going", "what should onboarding look like", "write our welcome sequence", "plan this customer's first 90 days", "who owns onboarding, marketing or CS", "customers sign and go quiet", "what's our time to value", or "which new customers are stuck".
---

# Customer onboarding

For the marketing team leader whose job doesn't stop at the signature. Customer success
usually owns the plan for each account; marketing often owns the welcome, the lifecycle
emails, the guides and the community. The job is to get every new customer to their first
real result quickly, so they stay, expand and talk about it.

A slow start is where churn begins. This process makes the first weeks deliberate, with
one owner for each part and a clear sign of when a customer has got value.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they have one, with
the reference map behind it. That way it stays current. Never
write steps, KPIs or benchmarks from memory and present them as Kowalah's or as sourced.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need what the organisation sells and to whom, the handoffs between sales, customer success
and marketing, the team's number, who owns onboarding, and the team's voice. Ask only for
what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce | Closed deals, start dates, owners, what was promised |
| Customer success platform | Gainsight, ChurnZero, Vitally | Onboarding stage, health, tasks |
| Product usage | Amplitude, Mixpanel, Pendo | Logins, features used, first result reached |
| Support desk | Zendesk, Intercom, Freshdesk | Tickets in the first weeks, and why |
| Marketing automation | HubSpot, Marketo, Customer.io | Welcome and lifecycle emails, opens and clicks |
| Survey | Typeform, Delighted | Early feedback |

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
2. **The reference map:** `kowalah_get_reference_map` with `customer-onboarding`. When they have their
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

- **Help with this one:** work the customers who started recently.
- **Set it up:** onboarding depends on who the customer happens to get.
- **Improve what we have:** customers still take too long, or go quiet after the welcome.

Two tasks also run on their own: **plan this customer's first weeks** and **write the
welcome**.

## Help with this one

The output is **this week's list**: customers who started recently, where each one is,
who's stuck and the next touch for each.

1. Pull customers who started in the period from the CRM or customer success platform.
2. For each, say whether they've reached the first result, and what's in the way.
3. Draft the next touch for those who need one. Never send it.
4. Flag anyone stuck past the agreed point to their owner.

## Set it up

The output is an **onboarding plan** that sales, customer success and marketing agree to.
The frame is in `references/outputs.md`.

1. **Define the first result** for each kind of customer: the moment they'd say "this is
   working". Without it, nobody can measure time to value.
2. **Agree the handoff from sales:** what was promised, who the customer's people are,
   and why they bought.
3. **Walk the steps** from signature to first result, and agree for each who owns it
   (customer success, marketing, product, the customer), how it's done and its KPI.
4. **Write marketing's part:** the welcome, the lifecycle emails tied to what the customer
   has or hasn't done, the guides and where to get help.
5. **Agree what counts as stuck,** and who acts when a customer is.
6. **Measure the baseline** from the connected tools.

## Improve what we have

The output is a **gap read**: where it differs from the reference (or from good practice,
labelled as such), what it costs, and two or three changes.

1. Get their version, from Kowalah or from them.
2. Compare it step by step. Look hardest at the sales handoff, emails sent on a timer
   rather than on what the customer did, and no agreed first result.
3. Read the real numbers; say which are missing.
4. Recommend two or three changes, each with step, owner, what it should move and how
   they'll know.

## Plan this customer's first weeks

From the deal and what was promised: the first result, the people involved, the steps,
owners and dates, and the touches marketing sends. Mark anything you've assumed.

## Write the welcome

In the team's voice: why they bought, the first result to aim for, the one next step,
and where to get help. Make no claim on the context's "claims we don't make" list.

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
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "customer
  onboarding", "lifecycle email"). Agree an agent's check with the step owner and save it
  with `kowalah_save_process_step_eval`. Propose changes with `kowalah_propose_redesign`
  or `kowalah_propose_process_change`. If nothing fits, offer `raise-idea`.

## Real numbers

The CRM holds start dates and promises. Product usage holds whether and when the first
result was reached. The customer success platform holds stage and health. The support desk
holds early tickets. Name the source and date range for each. A first result nobody
tracks is the first finding.

## Log what happened

Offer, in one go and only with a yes: a reading on the number the work moves with
`kowalah_record_reading` (a KPI on the process or the team's number; a target on it moves
too), and value delivered through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`. Offer to update the context if something changed.

## Principles that hold whatever the version

- Define the first result before measuring anything.
- What sales promised travels with the customer.
- One named owner for each customer, and for each part of the process.
- Send messages on what the customer did, not on a timer.
- One next step at a time.
- Stuck customers are spotted early and someone acts.
- Measure time to the first result, not time to the welcome email.

## Rules

- **Nothing is sent or written to their tools without an explicit yes.**
- **No invented facts** about a customer or what they were promised.
- **Customer quotes are accurate** and attributed only as the customer allows.
- **No steps, KPIs or benchmarks from memory** presented as Kowalah's or as sourced.
- **Name the work, not the tool.**
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
