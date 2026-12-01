---
name: buyer-enablement-tools
description: What can we give buyers so they can make the case internally? Run, improve or set up how your team builds diagnostics, calculators and business-case tools that help a buyer work out their problem and sell it to their colleagues, with customer success, sales and product. Not for plays and assets for sellers (`sales-plays`) or case studies (`customer-advocacy`). Use for "buyers can't get budget signed off", "build an ROI calculator", "we need a diagnostic or assessment", "help our champion make the business case", "what should our calculator measure", "nobody uses our ROI tool", or "is our business case tool working".
---

# Buyer enablement tools

For the marketing team leader whose deals stall because the champion can't make the case
to their colleagues. The job is a small set of tools (a diagnostic, a calculator, a
business-case builder) that help a buyer work out the size of their problem and explain
it inside their own company, without needing a salesperson in the room.

Marketing usually owns the tools. Customer success supplies the real results, sales knows
where buyers get stuck, and product checks the claims. This skill helps the leader run
that as a process, not a one-off project.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never write steps, KPIs
or benchmarks from memory and present them as Kowalah's.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need what they sell and to whom, the ICP and personas (who the tool is for, and who they
have to convince), the positioning, and the claims they don't make. Ask only for what's
missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Where deals stall, deals that used a tool, won and lost |
| Call recording | Gong, Chorus | How buyers describe the problem and the objections they meet internally |
| Customer success platform | Gainsight, Vitally | Real before and after results from customers |
| Analytics | GA4 | Visits to the tool, completions, what people do next |
| Spreadsheets and documents | Google Drive, SharePoint | Existing calculators, business cases and customer results |

Say which you'll use and what's missing. Pasted results and an existing spreadsheet work
too. Read from their tools; never copy customer data into Kowalah.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `buyer-enablement-tools`. When
   they have their own process, use the map only to compare: where theirs differs,
   benchmarks their KPIs don't have, and anything the map has added since they set theirs
   up. Theirs wins wherever the two differ: offer changes, never make them. When they have
   no process of their own, the map is the starting point. Use it as it returns it
   (`why_it_matters`, `steps` and `transitions`, and each step's
   `recommended_disposition`, `redesign_pattern`, `escalation_trigger`, `kpis` and
   `checks`), say which version, and offer to adopt it.
3. **Neither:** say plainly that Kowalah has no reference process for this yet, and build
   the process with them from how they work today and good practice. Label it as theirs,
   not a Kowalah reference, and quote no benchmark you can't source. Offer to keep it in
   Kowalah as the team's own.

Say which one you're running from. In the rest of this skill, "the process" means that one.

**If Kowalah isn't connected,** say that connecting lets the team keep the process and the
tools' KPIs in one place, and offer to connect it (`marketing-team-context` has the steps).
Carry on with the principles at the end of this skill.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first.

- **Help with this one:** build or update one tool, step by step.

- **Set it up:** there are no tools, or there's a calculator nobody trusts.
- **Improve what we have:** tools exist, but buyers don't use them or deals still stall.

## Help with this one

The output is **one step of one tool done**: a draft spec, a mocked-up spreadsheet, a
seller review, or a launch plan. Pick the step the process says is next, do it with them,
and say what's needed for the step after.

## Set it up

The output is a **tool spec** for the first tool, and the process for the ones after it.
The frame is in `references/outputs.md`.

1. **Start from where deals stall.** Read lost and stalled deals and call notes: what
   question couldn't the champion answer for their boss or finance?
2. **Pick a few hard-value metrics** the buyer's colleagues care about: time, cost, risk,
   revenue. Fewer is better; each needs a believable way to measure it.
3. **Gather the inputs from real results,** from onboarding and customer success: what
   customers measured before and after. Never invent a result.
4. **Mock it up in a spreadsheet** with as few inputs as possible. A buyer should finish
   it in minutes.
5. **Sense-check it with sellers and a few customers.** Do the answers look believable to
   someone who'd have to defend them?
6. **Build it ungated, with the assumptions shown.** A buyer who can see and change the
   assumptions can defend the result; a hidden formula looks like a sales trick.
7. **Test it with early users,** then promote it, and agree who keeps it current.

## Improve what we have

The output is a **tool review**: who uses it, whether it helps deals move, and the two or
three changes that matter most.

1. **Check use:** visits, completions, and whether buyers share the result.
2. **Check effect:** do deals that used the tool move faster or close more often?
   Correlation isn't proof; say so.
3. **Check the assumptions** against the latest customer results. Stale numbers are a
   risk to the champion who uses them.
4. **Ask sellers** where it helps and where it embarrasses them.
5. **Recommend changes,** each with the owner, the KPI it should move and how they'll
   know.

## Build a business case for one deal

When someone brings one deal: read the deal and the buyer's own words, use the team's tool
or its metrics, fill in what the buyer has said, mark every assumption, and draft a short
business case the champion can take to their colleagues. Every figure is the buyer's own
or a sourced customer result; nothing is invented.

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
  through `raise-opportunity`.
- **Without a map,** offer to save their process with `kowalah_save_process` and
  `kowalah_save_process_step`: each step with its owner and how it's done today. Add KPIs
  with `kowalah_save_process` `kpis`: `baseline_value` now, `target_value` once agreed, and
  `benchmark_value` only with a `benchmark_source`.
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "ROI
  calculator", "business case"). Before a step goes to an agent, agree its check with the
  owner and save it with `kowalah_save_process_step_eval`. Propose changes to an existing
  process with `kowalah_propose_redesign` or `kowalah_propose_process_change`. If nothing
  fits, offer `raise-opportunity`.

## Real numbers

Use of each tool comes from analytics. Its effect on deals comes from the CRM: deals that
used it against those that didn't, by stage and outcome. The results behind the
assumptions come from customer success. Name the source and date range for each. A tool
with no tracking is a finding, not a zero.

## Log what happened

Offer to record what changed, only with a yes: a KPI reading with `kowalah_save_process`
`kpis` (`current_value`), progress on the team's goal with `kowalah_record_goal_reading`,
and any value delivered through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`.

## Principles that hold whatever the version

- Start from where deals stall, not from what's easy to calculate.
- Measure what the buyer's colleagues care about, not your features.
- Every input comes from a real customer result.
- Few inputs; a buyer finishes it in minutes.
- Show the assumptions and let the buyer change them.
- Ungated: the champion shares it without asking permission.
- Someone owns keeping it current.

## Rules

- **No invented results.** Every figure in a tool or business case is the buyer's own or
  a sourced customer result, and assumptions are marked.
- **Customer results are used only as the customer has agreed.**
- **Nothing is published or sent to a buyer without an explicit yes.**
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Name the work, not the tool:** helping the buyer make the case.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
