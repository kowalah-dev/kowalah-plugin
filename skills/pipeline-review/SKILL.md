---
name: pipeline-review
description: Where are we against plan, and what do we do about it? Run, improve or set up the team's regular pipeline review, from the numbers against target to the decisions that close the gap. Not for building next quarter's plan (`marketing-plan`) or testing new tactics (`growth-experiments`). Use for "are we on track for the quarter", "prep my pipeline review", "where's the gap", "which channels are working", "what should we do to hit the number", "build our weekly marketing report", "why is pipeline down", "what do I tell the CMO on Monday", "prep our QBR", or "write the board update for marketing".
---

# Pipeline review

For the marketing team leader who has a pipeline number and has to say, every week or
month, where the team is against it and what happens next. The job is a review that
leads to decisions, not a dashboard read aloud.

A good review answers three questions in order: are we on track, why, and what do we
change this week.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks from memory and present them as Kowalah's.

## Before you start

**1. Read the team context and the goal.** `kowalah_get_context`, or
`marketing-team-context.md`, for the team's number and what it owns. With Kowalah, read
the goal itself with `kowalah_get_goals`: its target, date, readings and whether it's
behind schedule. If there's no goal, offer `marketing-team-context` to set one.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Pipeline created, by source, stage and date; won and lost |
| Marketing automation | HubSpot, Marketo, Pardot | Leads and conversions by campaign |
| Analytics | GA4 | Traffic and conversions by channel |
| Ads | Google Ads, LinkedIn Ads, Meta | Spend, clicks and conversions by campaign |
| Finance or BI | Spreadsheets, Looker, Power BI | Budget, actual spend, the board's version of the number |

Say which you'll use and what's missing. An export works too. Read from their tools; never
copy their data into Kowalah.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `pipeline-review`. When they have their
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

**If Kowalah isn't connected,** say that connecting keeps the team's goal, its readings
and the review in one place, and offer to connect it (`marketing-team-context` has the
steps). Carry on with the principles at the end of this skill.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** prepare this week's or this month's review.

- **Set it up:** there's no regular review, or it's a report nobody acts on.
- **Improve what we have:** it exists but doesn't lead to decisions, or nobody trusts the
  numbers.

## Help with this one

The output is **this week's pipeline review**: one page, verdict first.

1. **Read the goal** and its latest reading, and where a straight line to the target says
   it should be now.
2. **Read the drivers** from the connected tools, for this period and the last.
3. **Find the gap and its cause:** which driver moved, in which channel or segment.
4. **Propose one to three moves,** each with an owner, what it costs and what it should
   change. If the gap is too big for this quarter's moves, say so and hand over to
   `marketing-plan`.
5. **Write it up:** verdict in one line, the moves, then the figures with their sources.

## Set it up

The output is a **review design**: what's reviewed, by whom, how often, from which
sources, and what decisions it can make. The frame is in `references/outputs.md`.

1. **Agree the one number** the review is about, and where it's measured. It should match
   the goal in Kowalah and the number the CMO or board sees.
2. **Work back to the drivers:** the few numbers that, if they move, move the pipeline.
   Usually volume, conversion between stages, deal size and time.
3. **Agree the sources** for each, and who owns each number.
4. **Agree the rhythm:** how often, who attends, how long, and what each meeting must
   end with.
5. **Agree the decisions it can make:** moving budget, pausing a campaign, asking sales
   for help. A review that can't decide anything is a report.

## Improve what we have

The output is a **review of the review**: whether the numbers are trusted, whether it
leads to decisions, and the two or three changes that matter most.

1. **Check the numbers agree** with each other and with finance. Disagreement is the
   first finding.
2. **Look at the last few reviews:** what was decided, and did it happen?
3. **Cut what nobody uses.** A number that never changes a decision doesn't belong.
4. **Recommend changes,** each with an owner and how they'll know it worked.

## Prep the CMO update

When they need to brief their manager: the same review, shorter. One verdict line, the
number against target, the reason in a sentence, and the decision or help they need.

## Prep the QBR or board update

Quarterly, when the team has to account for the quarter. Build it from the quarter's
reviews and the goal's readings (`kowalah_get_goals`), not from scratch:

1. **The quarter against the number,** in one line, then the figures with their sources.
2. **What worked,** with the evidence for it.
3. **What didn't,** and why, said plainly.
4. **The plan for next quarter:** what changes and what it should do to the number. If
   the plan itself needs rebuilding, hand over to `marketing-plan`.
5. **The decisions or help asked for,** each one specific.

Verified results come first, claims after. Offer `outcomes` for what AI work delivered.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map` and the
  team's `org_unit_id`, then capture how each step is done today with
  `kowalah_save_process_step`. Members suggest it through `raise-idea`.
- **Without a map,** offer to save the review as a process with `kowalah_save_process` and
  `kowalah_save_process_step` (owner and how each step is done today), with its KPIs in
  `kowalah_save_process` `kpis`: `baseline_value` now, `target_value` once agreed,
  `benchmark_value` only with a `benchmark_source`.
- **Weak steps:** pulling numbers together by hand is the usual one. Check the shelf with
  `kowalah_find_accelerator` ("pipeline report", "weekly marketing report"). Before a step
  goes to an agent, agree its check and save it with `kowalah_save_process_step_eval`.
  Propose changes with `kowalah_propose_redesign` or `kowalah_propose_process_change`, or
  `raise-idea` if nothing fits.

## Real numbers

Pipeline, stages, won and lost come from the CRM; campaign results from marketing
automation; channel traffic from analytics; spend from ads platforms and finance. Name the
source and date range for each, and say when two sources disagree. A number that can't be
read is a finding, not a zero.

## Log what happened

Offer to record, only with a yes: the latest pipeline figure as a reading on the number
with `kowalah_record_reading` (naming the report; a target on it moves too), and value
delivered through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`. If the target changed, offer to update the context.

## Principles that hold whatever the version

- One number, measured one way, that matches what the board sees.
- Verdict first, then the moves, then the figures.
- Review the drivers, not just the total.
- Every review ends in decisions with owners.
- Check last time's decisions before making new ones.
- When sources disagree, say so before drawing conclusions.
- A gap too big for this quarter is a planning problem, not a reporting one.

## Rules

- **Nothing is sent or written to their tools without an explicit yes.**
- **No invented figures.** Every number has a source and a date range.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits** in their other tools.
- **Name the work, not the tool:** the number, the drivers, the decisions.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
