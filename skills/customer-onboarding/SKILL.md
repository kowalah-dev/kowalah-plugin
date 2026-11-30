---
name: customer-onboarding
description: Why do new customers take so long to get value, and what do we do about it? Set up, improve or run how your team welcomes new customers and gets them to their first result, alongside customer success. Use for "new customers take too long to get going", "what should onboarding look like", "write our welcome sequence", "plan this customer's first 90 days", "who owns onboarding, marketing or CS", "customers sign and go quiet", "what's our time to value", or "which new customers are stuck".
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
benchmarks and checks) lives in Kowalah's reference map**, so it stays current. Never
write steps, KPIs or benchmarks from memory and present them as Kowalah's or as sourced.

## Before you start

**1. Read the reference process.** Call `kowalah_get_reference_map` with
`customer-onboarding`.

- **If it returns,** use it as it returns it: `why_it_matters` to open, `steps` and
  `transitions` as the process, each step's `recommended_disposition`,
  `redesign_pattern` and `escalation_trigger`, and its `kpis` and `checks`. Say which
  version you're using.
- **If there's no published map,** say plainly that Kowalah has no reference process for
  this yet. Build it with them from how they work today and good practice, labelled as
  theirs, not a Kowalah reference. Quote no benchmark you can't source.
- **If Kowalah isn't connected,** say that connecting keeps the team's process and its
  KPIs in one place for marketing and customer success, and offer it
  (`marketing-team-context` has the steps). Then carry on with the principles at the end.

**2. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need what the organisation sells and to whom, the handoffs between sales, customer success
and marketing, the team's number, who owns onboarding, and the team's voice. Ask only for
what's missing.

**3. See what's connected.**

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

**4. Check for their own version.** In their team's unit
(`kowalah_get_operating_model_unit`), look for an onboarding process; read it with
`kowalah_get_process`. Their version comes first wherever it differs.

## Pick the mode

- **Set it up:** onboarding depends on who the customer happens to get.
- **Improve what we have:** customers still take too long, or go quiet after the welcome.
- **Run it this week:** work the customers who started recently.

Two tasks also run on their own: **plan this customer's first weeks** and **write the
welcome**.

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

## Run it this week

The output is **this week's list**: customers who started recently, where each one is,
who's stuck and the next touch for each.

1. Pull customers who started in the period from the CRM or customer success platform.
2. For each, say whether they've reached the first result, and what's in the way.
3. Draft the next touch for those who need one. Never send it.
4. Flag anyone stuck past the agreed point to their owner.

## Plan this customer's first weeks

From the deal and what was promised: the first result, the people involved, the steps,
owners and dates, and the touches marketing sends. Mark anything you've assumed.

## Write the welcome

In the team's voice: why they bought, the first result to aim for, the one next step,
and where to get help. Make no claim on the context's "claims we don't make" list.

## Keep it in Kowalah

- **With a published map:** admins and core team adopt it with
  `kowalah_adopt_reference_map` and the team's `org_unit_id`, then capture how each step
  is done today with `kowalah_save_process_step` (`current_disposition`). Members can ask
  through `raise-opportunity`.
- **Without one:** offer to save their own process with `kowalah_save_process` and
  `kowalah_save_process_step` (owners, `current_disposition`), and its KPIs through
  `kowalah_save_process` `kpis` (`baseline_value` now, `target_value` once agreed,
  `benchmark_value` only with a `benchmark_source`).
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "customer
  onboarding", "lifecycle email"). Agree an agent's check with the step owner and save it
  with `kowalah_save_process_step_eval`. Propose changes with `kowalah_propose_redesign`
  or `kowalah_propose_process_change`. If nothing fits, offer `raise-opportunity`.

## Real numbers

The CRM holds start dates and promises. Product usage holds whether and when the first
result was reached. The customer success platform holds stage and health. The support desk
holds early tickets. Name the source and date range for each. A first result nobody
tracks is the first finding.

## Log what happened

Offer, in one go and only with a yes: a KPI reading with `kowalah_save_process` (`kpis`,
`current_value`), progress on the team's goal with `kowalah_record_goal_reading`, and
value delivered through `outcomes`. Without Kowalah, add a dated line to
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
