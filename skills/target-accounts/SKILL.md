---
name: target-accounts
description: How do we run a programme for our top accounts? Which accounts, who in each, what we say, and how marketing and sales work them together. Not for following up a single signal or hand-raiser (`inbound-response`) or a campaign to a wider audience (`campaign-planning`). Use for "pick our target accounts", "set up ABM", "which accounts should we focus on", "build the account list", "plan plays for our top accounts", "which target accounts are showing intent", "what's happening in our target accounts this week", or "our account-based programme isn't working".
---

# Target accounts

For the marketing team leader who has been asked to focus on a short list of accounts
with sales, rather than chase every lead. The job is a list everyone agrees on, the people
who matter in each account, a reason to talk to each one, and a weekly rhythm where
marketing and sales work the same accounts together.

Account programmes fail when the list is too long to work, sales and marketing keep
different lists, or the programme is ads with a new name. This skill starts with the list
and the agreement with sales.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never present steps, KPIs or benchmarks from memory as Kowalah's or as sourced.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`: what
they sell, the ICP tiers, competitors, the team's number, who owns what, their tools and
the handoff to sales. Ask only for what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce | Accounts, owners, contacts, open deals, history |
| Intent and signals | 6sense, Demandbase, Bombora, G2 | Which accounts are in market, and on what |
| Enrichment | Clay, Apollo, ZoomInfo | Firmographics, buying group contacts, job changes |
| Ads | LinkedIn | Reach and engagement by account |
| Analytics | GA4 | Visits from target accounts, where identifiable |
| Marketing automation | HubSpot, Marketo | Account-level engagement with emails and content |

Say which you'll use and what a missing one would add. Never require one. Say before any
enrichment lookup that uses credits.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `target-accounts`. When they have their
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

**If Kowalah isn't connected,** say that connecting lets the team keep its account
process, KPIs and results in one place, and carry on with the principles at the end.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** what's moving in the target accounts, and what to do about it.
- **Set it up:** choose the accounts and agree how marketing and sales work them.
- **Improve what we have:** there's a list, but nothing much happens to it.

**Build the account plan** for one account also runs on its own.

## Help with this one

The output is **this week's account sheet**: what moved in each target account and the
next action, owner and draft for each.

1. Pull signals for the target accounts: intent, visits, engagement, job changes, news.
2. Check each against the CRM: open deals go to their owner.
3. For each account worth a touch, use `inbound-response`'s follow-up-a-signal task for
   the outreach, including its lawful basis check.
4. Show one table, most active first, ready for the weekly review with sales.

## Set it up

The output is an **account programme**: the list, the tiers, the buying group per
account, the plays, the owners and the measures. Frame in `references/outputs.md`.

1. **Choose the accounts** with sales, from the ICP tiers, fit, intent and relationship.
   Keep the list short enough to work properly; say why each account is on it.
2. **Tier them:** which get one-to-one attention, which one-to-few, which one-to-many.
3. **Map the buying group** for the top tier: roles that matter, who you know, who's
   missing. From the CRM and enrichment, with sources.
4. **Agree the plays** for each tier: what marketing does, what sales does, in what order.
5. **Agree the rhythm:** a weekly account review with sales, and who acts on what.
6. **Agree the measures:** engagement with the right people, meetings, pipeline and
   deals in target accounts, against a baseline.

## Improve what we have

The output is an **account programme review**: which accounts moved, which didn't, why,
and the two or three changes.

1. Get the list and when it was set. A list nobody can find is the first finding.
2. Read what happened in each account: engagement, meetings, pipeline, deals.
3. Check the joint work: do marketing and sales keep the same list, and meet on it?
4. Recommend two or three changes, each with step, owner and measure.

## Build the account plan

For one account: who they are, what they're trying to do, the buying group, your history
with them, the reason to talk now, the plays and the owners. Every claim has a source.
Mark what's unknown.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map`
  (`target-accounts`, the team's `org_unit_id`), then capture how each step is done today
  with `kowalah_save_process_step` (`current_disposition`). Members can ask through
  `raise-idea`.
- **Without a map,** offer to save their process with `kowalah_save_process` and a
  `kowalah_save_process_step` for each step (owner, `current_disposition`), and KPIs with
  `kowalah_save_process` (`kpis`): `baseline_value` now, `target_value` once agreed, a
  `benchmark_value` only with its `benchmark_source`.
- **The account list stays in their CRM.** Never copy accounts or contacts into Kowalah.
- **Weak steps:** `kowalah_find_accelerator` (for example "account research", "buying
  group", "intent digest"). Agree any agent's check with the owner and save it with
  `kowalah_save_process_step_eval`. Propose changes with `kowalah_propose_redesign` or
  `kowalah_propose_process_change`. If nothing fits, offer `raise-idea`.

## Real numbers

Account engagement comes from intent, ads and marketing automation; contacts and history
from the CRM and enrichment; meetings, pipeline and deals in target accounts from the CRM.
Name the source and date range. If target accounts aren't flagged in the CRM, say so: the
programme can't be measured until they are.

## Log what happened

Offer, with a yes, to record a reading on the number the work moves
(`kowalah_record_reading`, naming the source; a target on it moves too) and value delivered
(`outcomes`). Without Kowalah, add a dated line to `marketing-team-context.md`. Offer to
update the context, for example the ICP focus.

## Principles that hold whatever the version

- One list, agreed with sales and kept in the CRM.
- Short enough to work properly; every account is there for a reason.
- Reach the buying group, not one contact.
- Every touch has a reason to talk now.
- Open deals belong to their owner.
- Marketing and sales review the same accounts, on the same day, every week.
- Measure meetings, pipeline and deals in the accounts, not impressions.

## Rules

- **Nothing is sent, published or written to their tools without an explicit yes.**
- **No invented facts** about accounts or people. Every claim has a source.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits or ad spend.**
- **Name the work, not the tool.**
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
