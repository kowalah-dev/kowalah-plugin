---
name: campaign-planning
description: How do we plan a campaign that actually moves pipeline? Who it's for, what it says, which channels, what it costs, who does what, and how you'll know it worked. Use for "plan a campaign", "we need a campaign for Q1", "write the campaign brief", "which channels should we use", "how much should we spend on this", "why didn't our last campaign work", "run this week's campaign tasks", or "set up how we plan campaigns".
---

# Campaign planning

For the marketing team leader who has to turn a goal ("more pipeline from mid-market
manufacturing") into a campaign the team can run and finance can follow. The job is a
campaign with one audience, one message and one measure of success, owned step by step,
and a team that plans the next one the same way.

Most campaigns fail before launch: the audience is everyone, the goal is "awareness", and
nobody agrees what happens to the leads. This skill fixes that at the plan.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah's reference map** when there is one, so it stays
current. Never present steps, KPIs or benchmarks from memory as Kowalah's or as sourced.

## Before you start

**1. Read the reference process.** Call `kowalah_get_reference_map` with
`campaign-planning`.

- **If it returns a map,** use it as it returns it: `steps` and `transitions` are the
  process, each step's `recommended_disposition` and `redesign_pattern` say how AI takes
  it, its `kpis` and `checks` say what to measure and what good looks like, and `agents`
  are the templates. Say which version you're using.
- **If there's no published map,** say plainly that Kowalah has no reference process for
  campaign planning yet. Build the process with them from how they plan today and good
  practice, and label it as theirs, not a Kowalah reference. Quote no benchmark you can't
  source.
- **If Kowalah isn't connected,** say that connecting lets the team keep its campaign
  process, KPIs and results in one place, and carry on with the principles at the end.

**2. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need what they sell, the ICP tiers, the team's number, who owns what, their channels and
tools, and the handoff to sales. Ask only for what's missing and this task needs.

**3. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce | Pipeline and won deals by campaign and source |
| Marketing automation | HubSpot, Marketo, Pardot | Emails, landing pages, forms, campaign members |
| Ads | LinkedIn, Google Ads | Spend, reach, clicks, cost per lead |
| Analytics | GA4 | Visits and conversions by source and page |
| Intent | 6sense, Demandbase, Bombora | Which accounts are in market, and on what topics |
| Project tools | Asana, Monday, Notion | Tasks, owners, dates |

Say which you'll use and what a missing one would add. Never require one. Never launch,
publish or spend from here.

**4. Check for their own version.** In their team's unit
(`kowalah_get_operating_model_unit`), look for a campaign planning process and read it
with `kowalah_get_process`. Their version comes first wherever it differs.

## Pick the mode

- **Set it up:** agree how the team plans every campaign.
- **Improve what we have:** campaigns run, but results disappoint or nobody can say why.
- **Run it this week:** plan or run the campaign in front of them.

Writing a **campaign brief** also runs on its own when someone just asks.

## Set it up

The output is a **campaign planning standard**: the steps every campaign goes through, the
owner of each, and the KPIs every campaign reports. Frame in `references/outputs.md`.

1. **Walk the process** (the map's steps, or theirs) and agree an owner and a KPI for
   each step.
2. **Agree the brief** every campaign starts from (below), and who signs it off.
3. **Agree what success means** before launch: the primary measure is pipeline or
   meetings, with leading measures that show early whether it's working.
4. **Agree the lead path:** where campaign leads go, how fast, and who owns them.
   Hand-raisers go to `inbound-response`; leads not ready go to `nurture`; the definition
   of a qualified lead is `lead-handoff`'s.
5. **Agree the review:** when each campaign is reviewed, by whom, against the brief.

## Improve what we have

The output is a **campaign review**: what the last campaigns delivered against their
briefs, where they lost people, and the two or three changes for the next one.

1. **Pick one to three recent campaigns** and get their briefs. No brief is the first
   finding.
2. **Read the numbers** end to end: reach, response, leads, meetings, pipeline, won.
   Show where the drop-off is largest.
3. **Check the plan against what happened:** audience, message, channel mix, timing,
   follow-up speed, sales involvement.
4. **Recommend two or three changes,** each with the step, the owner and the measure.

## Run it this week

The output is a **campaign plan** for one campaign: the brief, the channel plan, the
asset list, the timeline with owners, the budget and the measures.

1. Write the brief (below) with them.
2. Choose channels from where the audience is, not habit. Say why for each.
3. List every asset, its owner and its date. Flag anything with no owner.
4. Set the budget by channel, and say what it should buy.
5. Set up tracking before launch: campaign codes, sources, how leads are tagged.
6. Agree the follow-up for every response type before anything goes live.

## Write the campaign brief

When someone asks for a brief:

- **Goal:** the number it moves, from the team context or goals.
- **Audience:** one segment, from the ICP tiers. Named accounts if it's account-based
  (see `target-accounts`).
- **The problem and the message:** what the audience cares about now, and the one thing
  the campaign says. Check it against the context's positioning and "claims we don't make".
- **Offer:** what you're asking them to do, and why it's worth their time.
- **Channels and timing.**
- **Follow-up:** what happens to each response, by whom, how fast.
- **Measures:** primary and leading, with a baseline where there is one.
- **Budget and owner.**

Show it; never send or publish it without a yes.

## Keep it in Kowalah

- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map`
  (`campaign-planning`, the team's `org_unit_id`), then capture how each step is done
  today with `kowalah_save_process_step` (`current_disposition`). Members can ask through
  `raise-opportunity`, naming the map.
- **Without a map,** offer to save their process: `kowalah_save_process`, then a
  `kowalah_save_process_step` for each step with its owner and `current_disposition`.
  Add KPIs with `kowalah_save_process` (`kpis`): `baseline_value` now, `target_value` once
  agreed, and a `benchmark_value` only with its `benchmark_source`.
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "campaign
  brief", "ad copy", "campaign reporting"). Before a step goes to an agent, agree its check
  with the owner and save it with `kowalah_save_process_step_eval`. Propose changes with
  `kowalah_propose_redesign` or `kowalah_propose_process_change`. If nothing fits, offer
  `raise-opportunity`.

## Real numbers

Spend, reach and cost per response come from the ad platforms; responses and campaign
members from marketing automation; visits from analytics; meetings, pipeline and won
deals from the CRM. Name the source and date range for each. If campaign attribution
isn't set up in the CRM, say so: it's a finding, not a zero.

## Log what happened

Offer, with a yes, to record KPI readings (`kowalah_save_process`, `kpis`,
`current_value`), progress on the team's goal (`kowalah_record_goal_reading`, naming the
source) and value delivered (`outcomes`). Without Kowalah, add a dated line to
`marketing-team-context.md`. If you learned something new about the team, offer to update
the context.

## Principles that hold whatever the version

- One audience, one message, one primary measure per campaign.
- Success is agreed before launch, never after.
- The follow-up is planned before anything goes live.
- Channels follow the audience, not last quarter's plan.
- Every asset and every step has one named owner.
- Tracking is set up before launch, or the campaign can't be judged.
- Pipeline and meetings count; activity doesn't.
- Every campaign is reviewed against its brief, and the lessons change the next one.

## Rules

- **Nothing is launched, published, sent or spent without an explicit yes** for that
  action.
- **No invented facts** in briefs or copy.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits or ad spend.**
- **Name the work, not the tool.**
