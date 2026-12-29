---
name: marketing-plan
description: How do we build next quarter's plan so finance will back it? Run, improve or set up the team's marketing plan, from the number you're asked to deliver to the channels, budget and people that get you there, and the assumptions finance will test. Not for the regular read of where you are against the plan (`pipeline-review`). Use for "build our Q1 plan", "how much pipeline can we deliver with this budget", "finance wants a plan by Friday", "where should we spend next quarter", "we've been given a bigger number", "work back from the target", "defend our budget", "where are we on budget", "what's unspent", or "re-plan because we're behind".
---

# Marketing plan

For the marketing team leader who has a number to deliver next quarter or next year and
has to show how, in a way finance and the CEO will back. The job is a plan that works
back from the number, shows its assumptions, and can be checked every month.

A plan finance backs isn't the most ambitious one. It's the one whose assumptions are
visible, grounded in the team's own past results, and honest about risk.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks from memory and present them as Kowalah's.

## Before you start

**1. Read the team context and goals.** `kowalah_get_context`, or
`marketing-team-context.md`: what they sell, ICP tiers, the team's number and who owns
what. With Kowalah, read `kowalah_get_goals` for the targets and their readings so far.
Ask only for what's missing: usually the number they've been given, the budget, and the
deadline for the plan.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Past pipeline by source, conversion between stages, deal size, time to close |
| Marketing automation | HubSpot, Marketo, Pardot | Past campaign results |
| Ads | Google Ads, LinkedIn Ads, Meta | Past spend and cost per result by channel |
| Analytics | GA4 | Traffic and conversion by channel |
| Finance or BI | Spreadsheets, Looker, Power BI | Budget, actual spend, the company plan |

Say which you'll use and what's missing. Read from their tools; never copy their data into
Kowalah.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `marketing-plan`. When they have their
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

**If Kowalah isn't connected,** say that connecting keeps the plan's goals, readings and
results in one place for the team, and offer to connect it (`marketing-team-context` has
the steps). Carry on with the principles at the end of this skill.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** check the plan against actuals and decide what to change.

- **Set it up:** build the plan for next quarter or next year.
- **Improve what we have:** a plan exists, but finance doesn't trust it or it's off
  track.

## Help with this one

The output is a **plan check**: on track or not, against each assumption, and any move to
make now. If it turns into a full review of pipeline, hand over to `pipeline-review`.

## Set it up

The output is **the plan**: the number, how it's reached, what it costs, who does it and
what could go wrong. The frame is in `references/outputs.md`.

1. **Start from the number** and where it's measured. Agree it matches what finance and
   the CEO expect.
2. **Work back through the funnel** using the team's own past conversion rates, deal size
   and time to close, read from the CRM. Show each rate and where it came from. Where
   there's no history, say the rate is an assumption and mark it.
3. **Split by channel and programme:** what each must deliver, at what cost, using past
   cost per result where there is one.
4. **Check capacity:** people, budget and time. A plan the team can't run isn't a plan.
5. **Name the risks and the bets:** which assumptions matter most, and what happens if
   each is wrong. Keep some budget for what's working.
6. **Set the monthly check:** which numbers show early whether the plan is on track.
   `pipeline-review` runs that check.

## Improve what we have

The output is a **plan review**: which assumptions held, which didn't, and what to change.

1. **Compare each assumption with actuals** so far: volume, conversion, cost, timing.
2. **Find the one or two that matter most** to the gap.
3. **Re-plan the rest of the period** from what's now known, and say what it means for
   the number.
4. **Write the note to finance:** what changed, why, and what you're asking for.

## Track spend against plan

Monthly, or when they ask "where are we on budget": compare spend with the plan, line by
line. Read actuals from their finance or BI tool if it's connected, or from an export, and
add what's committed but not yet invoiced (signed contracts, booked events, agency
retainers). Then reforecast the rest of the period: what will land where, what's at risk of
going unspent, and what's over. Finish with what to move, and what each move does to the
number. Name the source and date for every figure, and never change anything in their
finance tools.

## Defend the budget

When finance pushes back: lay out what each part of the budget delivers, using the team's
own past results, what happens to the number if it's cut, and where the evidence is weak.
Honest about weak evidence wins more trust than confident guesses.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **Goals:** offer to set the plan's targets as goals with `kowalah_save_goal` (a key
  result with baseline, target, date and `measured_by`). They save as drafts; publish
  only when they say so. Link them from the team context.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map` and the
  team's `org_unit_id`, then capture each step with `kowalah_save_process_step`. Members
  suggest it through `raise-idea`.
- **Without a map,** offer to save their planning process with `kowalah_save_process` and
  `kowalah_save_process_step`, and its KPIs with `kowalah_save_process` `kpis`:
  `baseline_value` now, `target_value` once agreed, `benchmark_value` only with a
  `benchmark_source`.
- **Weak steps:** pulling past results together is the usual one. Check the shelf with
  `kowalah_find_accelerator` ("marketing plan", "funnel model", "budget"). Agree an
  agent's check and save it with `kowalah_save_process_step_eval`, or use
  `raise-idea` if nothing fits.

## Real numbers

Past pipeline, conversion, deal size and time to close come from the CRM; campaign and
channel results from marketing automation, ads and analytics; budget and spend from
finance. Name the source and date range for each. A rate with no history is an assumption,
and the plan says so.

## Log what happened

Offer to record, only with a yes: the number the plan moves with `kowalah_save_number` and
the plan's targets as goals on it, readings with `kowalah_record_reading` as the period
runs, and value delivered through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`. Offer to update the team's number in the context when the plan
is agreed.

## Principles that hold whatever the version

- Work back from the number, not forward from last year's budget.
- Use the team's own past rates before anyone else's.
- Every assumption is visible, sourced or marked as a guess.
- Capacity is part of the plan, not an afterthought.
- Name the riskiest assumptions and what you'll do if they fail.
- Agree the early signs to check monthly.
- Re-plan from actuals; don't defend a plan the numbers have overtaken.

## Rules

- **Nothing is sent or written to their tools without an explicit yes.**
- **No invented figures.** Every rate has a source or is marked as an assumption.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits** in their other tools.
- **Name the work, not the tool:** the number, the funnel, the assumptions.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
