---
name: product-launch
description: We're launching something next month. What needs to happen, who does it, and how do we make sure sales and customers actually use it? Plan and run a product or feature launch from positioning to the first results. Not for the sales assets on their own (`sales-plays`) or a campaign with nothing launching (`campaign-planning`). Use for "we're launching next month", "write the launch brief", "plan the launch", "how big should this launch be", "sales don't know about the new feature", "write the launch announcement", or "our last launch fell flat".
---

# Product launch

For the marketing team leader who has a launch on the way: a new product, a major
feature, a new market or a pricing change. The job is a launch sized to what's actually
shipping, with a clear message, sales ready on day one, and a way to tell whether it
worked.

Launches fail in two ways: everything is treated as a big launch, so nothing stands out,
or the date arrives and sales, support and customers still don't know what changed. This
skill sizes the launch first, then works back from the date.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never present steps, KPIs or benchmarks from memory as Kowalah's or as sourced.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`:
what they sell and to whom, positioning, voice, claims they don't make, competitors, the
team's number, who owns what. Ask only for what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce | Customers to tell first, pipeline that mentions the launch |
| Marketing automation | HubSpot, Marketo | Announcement emails, landing pages, sign-ups |
| Analytics | GA4 | Visits to the launch pages, by source |
| Product analytics | Amplitude, Mixpanel | Who uses the new thing, if they track it |
| Project tools | Asana, Jira, Notion | Release dates, tasks and owners |

Say which you'll use and what a missing one would add. Never require one.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `product-launch`. When they have their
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

**If Kowalah isn't connected,** say that connecting lets the team keep its launch process,
KPIs and results in one place, and carry on with the principles at the end.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** plan or run the launch in front of them.
- **Set it up:** agree how the team runs every launch, and how launches are sized.
- **Improve what we have:** launches happen, but they land quietly.

**Write the launch brief** and **write the announcement** also run on their own.

## Help with this one

The output is a **launch plan**: the brief, the timeline back from the date with owners,
and the readiness checklist.

1. Write or confirm the brief (below).
2. Size it, and say why.
3. Work back from the date: what must be ready by when, and who owns it.
4. Readiness: sales knows what it is, who it's for and how to talk about it; support
   knows what changes; customers who are affected hear first.
5. Agree what you'll look at a week and a month after launch.

## Set it up

The output is a **launch playbook**: launch sizes, what each size includes, the steps and
owners, and what every launch reports. Frame in `references/outputs.md`.

1. **Agree launch sizes** (for example, big, medium, small), with what earns each: how
   many customers it affects, whether it opens a new market, whether it changes what you
   can claim.
2. **For each size, agree what's included:** sales enablement, customer comms, press,
   paid, events, content.
3. **Walk the process** (theirs, or the reference map's) with an owner and a KPI for each,
   including product, sales and support's parts.
4. **Agree the measures** before launch: adoption, pipeline, and what sales and customers
   say.

## Improve what we have

The output is a **launch review**: what recent launches achieved, what was missed, and
the two or three changes.

1. Pick one to three recent launches. Get their brief, if there was one.
2. Read what happened: reach, sign-ups or use, pipeline mentioning it, sales feedback.
3. Check readiness: did sales and support know before customers did?
4. Recommend two or three changes, each with step, owner and measure.

## Write the launch brief

- **What's launching,** in one sentence a customer would understand.
- **Who it's for,** from the ICP, and the problem it solves for them.
- **Why now, and what's different,** checked against positioning, competitors and
  "claims we don't make".
- **Proof:** what you can show or say that's true today.
- **Size and channels.**
- **What sales and support need.**
- **Measures and owner.**

Product facts come from the product team, not from you. Mark anything unconfirmed.

## Write the announcement

Draft the announcement (email, blog post, in-app message or sales note) from the brief, in
the context's voice, with only claims the brief supports. Show it; nothing is published or
sent without a yes.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map`
  (`product-launch`, the team's `org_unit_id`), then capture how each step is done today
  with `kowalah_save_process_step` (`current_disposition`). Members can ask through
  `raise-idea`.
- **Without a map,** offer to save their process with `kowalah_save_process` and a
  `kowalah_save_process_step` for each step (owner, `current_disposition`), and KPIs with
  `kowalah_save_process` (`kpis`): `baseline_value` now, `target_value` once agreed, a
  `benchmark_value` only with its `benchmark_source`.
- **Weak steps:** `kowalah_find_accelerator` (for example "launch brief", "sales
  enablement", "release notes"). Agree any agent's check with the owner and save it with
  `kowalah_save_process_step_eval`. Propose changes with `kowalah_propose_redesign` or
  `kowalah_propose_process_change`. If nothing fits, offer `raise-idea`.

## Real numbers

Visits and sign-ups come from analytics and marketing automation; use of the new thing
from product analytics, if it's tracked; pipeline and deals that mention the launch from
the CRM. Name the source and date range. If nothing tracks use of what launched, say so:
the launch can't be judged on adoption.

## Log what happened

Offer, with a yes, to record a reading on the number the work moves
(`kowalah_record_reading`, naming the source; a target on it moves too) and value delivered
(`outcomes`). Without Kowalah, add a dated line to `marketing-team-context.md`. Offer to
update the context, especially positioning, if the launch changed it.

## Principles that hold whatever the version

- Size the launch to what's shipping. Not everything is a big launch.
- One sentence a customer understands, before anything else is written.
- Sales and support know before customers do.
- Affected customers hear first, from you.
- Claim only what's true today, with proof.
- Agree the measures before the date.
- Review every launch, and change the playbook from what you learn.

## Rules

- **Nothing is published, sent or written to their tools without an explicit yes.**
- **No invented facts** about the product, customers or results.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits or spend.**
- **Name the work, not the tool.**
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
