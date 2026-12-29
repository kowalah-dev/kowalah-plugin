---
name: growth-experiments
description: What should we test next to grow pipeline? Run, improve or set up a small growth team that turns ideas into tested experiments, scores them, runs the best, rolls out the winners and stops the losers. Not for planning a full campaign (`campaign-planning`) or next quarter's plan (`marketing-plan`). Use for "what should we try next", "we keep doing the same things", "set up a growth team", "how do we test ideas properly", "score these ideas", "which experiments are working", "review this month's tests", or "we've got a list of ideas and no time".
---

# Growth experiments

For the marketing team leader whose pipeline has stalled on the usual channels and who has
more ideas than time. The job is a small, steady habit: a few people meet regularly, turn
ideas into hypotheses, score them, test the best, roll out what works and stop what
doesn't, and keep a log so nothing is tested twice.

Most teams don't lack ideas. They lack a way to choose between them, a test that would
show whether one worked, and anyone who writes down what happened.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they have one, with
the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks
from memory and present them as Kowalah's.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need the team's number and how far off it they are, who's in the team, the channels and
tools they use, and what's been tried. Ask only for what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Pipeline and meetings by source, to judge a test |
| Marketing automation | HubSpot, Marketo, Pardot | Leads and conversions by campaign or variant |
| Analytics | GA4 | Visits, sign-ups and conversions by page and variant |
| Ads | LinkedIn Ads, Google Ads | Spend, reach and leads per test |
| Project tools | Asana, Monday, Linear | Where the experiment board lives, if it isn't in Kowalah |

Say which you'll use and what's missing. Read from their tools; never copy their CRM data
into Kowalah.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `growth-experiments`. When they
   have their own process, use the map only to compare: where theirs differs, benchmarks
   their KPIs don't have, and anything the map has added since they set theirs up. Theirs
   wins wherever the two differ: offer changes, never make them. When they have no process
   of their own, the map is the starting point. Use it as it returns it
   (`why_it_matters`, `steps` and `transitions`, and each step's
   `recommended_disposition`, `redesign_pattern`, `escalation_trigger`, `kpis` and
   `checks`), say which version, and
   apply it to the work now. Offer to set it up as their own only after a win.
3. **Neither:** say plainly that Kowalah has no reference process for this yet, and build
   the process with them from how they work today and good practice. Label it as theirs,
   not a Kowalah reference, and quote no benchmark you can't source. Offer to keep it in
   Kowalah as the team's own.

Say which one you're running from. In the rest of this skill, "the process" means that one.

**If Kowalah isn't connected,** say that connecting keeps the ideas, their scores and the
results in one place the whole team can see, and offer to connect it
(`marketing-team-context` has the steps). Keep the log in a file meanwhile, and carry on
with the principles at the end of this skill.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** score the new ideas, check the live tests, decide what stops.

- **Set it up:** ideas come and go with no way of choosing or testing them.
- **Improve what we have:** there's a list or a team, but tests drag on, nothing gets
  decided, or results aren't written down.

## Help with this one

The output is **this week's growth sheet**: new ideas scored, live tests and their status,
and the decisions to make.

1. **Score the new ideas** with the team's ICE scale and a reason for each score.
2. **Check live tests** against their measure and end date. Read the numbers from the
   connected tools.
3. **Propose decisions:** roll out, stop, or extend with a reason. The team decides.
4. **Write up finished tests** in the log: hypothesis, result, decision, what was learned.

## Set it up

The output is a **growth team charter**: who's in it, how ideas are scored and tested, and
when it meets. The frame is in `references/outputs.md`.

1. **Pick the team.** A few people from marketing, sales and customer success, with one
   owner. Agree how long members serve before others rotate in, so fresh eyes keep coming.
2. **Agree the scoring:** ICE (impact, confidence, ease), each scored the same way every
   time, with a reason for each score.
3. **Agree what a test needs before it starts:** a hypothesis ("if we do X for Y, Z will
   move"), the measure, how long it runs, the smallest version that would show an effect,
   and what result means roll out or stop.
4. **Agree the meeting:** how often, how long, and the agenda (new ideas, live tests,
   decisions).
5. **Agree the log:** every test, its result and the decision, kept where the whole team
   can read it.

## Improve what we have

The output is a **growth review**: what's been tested, what was decided, and where the
habit breaks down.

1. **Read the log**, or build one from what they remember. Tests with no recorded result
   are the first finding.
2. **Check each live test** against its hypothesis and end date. Tests that run on with no
   decision are the most common failure.
3. **Check the scoring:** are high-scored ideas the ones that get run? If not, the scoring
   isn't doing its job.
4. **Recommend two or three changes** to how the team works, each with an owner and how
   they'll know it's better.

## Turn an idea into a test

When someone brings one idea: write the hypothesis, the measure, the smallest version that
would show an effect, how long it runs, what it costs and what would make it a win. Score
it with ICE, with a reason for each score. If it needs ad spend or paid tool credits, say
so and get a yes before anything is spent.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **The ideas:** each experiment idea can go on the organisation's backlog with
  `kowalah_create_idea`, with its ICE scores and reasons, through
  `raise-idea`. `kowalah_list_ideas` shows what's already there, so ideas
  aren't raised twice.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map` and the
  team's `org_unit_id`. Members suggest it through `raise-idea`.
- **Without a map,** offer to save their process with `kowalah_save_process` and
  `kowalah_save_process_step`: each step with its owner and how it's done today. Add KPIs
  with `kowalah_save_process` `kpis`: `baseline_value` now, `target_value` once agreed, and
  `benchmark_value` only with a `benchmark_source`.
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "experiment
  log", "test analysis"). Before a step goes to an agent, agree its check with the owner
  and save it with `kowalah_save_process_step_eval`.

## Real numbers

A test is judged on the measure set before it started, read from the tool that holds it:
pipeline and meetings from the CRM, conversions from analytics or marketing automation,
spend from the ad platform. Name the source and date range. A test with no measure read is
unfinished, not a win.

## Log what happened

Offer to record what changed, only with a yes: a winning test's result through `outcomes`
(on the process step or the idea it came from, linked to the team's goal), and a reading on
the number it moved with `kowalah_record_reading`. Without Kowalah, add a dated line to
`marketing-team-context.md`.

## Principles that hold whatever the version

- Every test starts with a written hypothesis and a measure.
- The result that means "roll out" or "stop" is agreed before the test starts.
- Test the smallest version that would show an effect.
- Every test ends with a decision, written down.
- A stopped test that taught something is a good result.
- The same scale scores every idea.
- Fresh people join the team regularly.

## Rules

- **Nothing is spent, sent or published without an explicit yes:** ad spend, tool
  credits, emails, page changes.
- **No invented results.** A test that wasn't measured didn't win.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Name the work, not the tool:** hypotheses, tests, decisions.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
