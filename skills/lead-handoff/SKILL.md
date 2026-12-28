---
name: lead-handoff
description: Sales says our leads are rubbish. What do we do? Run, improve or set up the handoff between marketing and sales, from how leads are scored and what counts as an MQL or SQL to the agreement both teams sign up to and the feedback that comes back. Not for replying to a single lead (`inbound-response`) or leads who aren't ready yet (`nurture`). Use for "sales won't follow up our leads", "what should count as an MQL", "fix our lead scoring", "we need an SLA with sales", "why are so many leads rejected", "what happens to leads sales doesn't want", or "prep me for the marketing and sales alignment meeting".
---

# Lead handoff

For the marketing team leader whose leads land with sales and then go quiet, or get sent
back as "rubbish". The job is an agreed definition of a good lead, a scoring model that
finds them, a handoff both teams keep, and feedback that makes the next batch better.

Most handoff arguments aren't about lead quality. They're about definitions nobody wrote
down, scoring nobody trusts, and rejections nobody explains.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks from memory and present them as Kowalah's.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need what they sell and the ICP tiers, the team's number, who owns scoring and the
handoff, the sales team it hands to, and the `handoffs` section if there is one. Ask only
for what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Lead and contact stages, owners, rejection reasons, opportunities, won deals |
| Marketing automation | HubSpot, Marketo, Pardot | Scores, score history, lifecycle changes, sources |
| Enrichment | Clay, Apollo, ZoomInfo | Firmographics to test fit |
| Intent | 6sense, Demandbase, Bombora | Buying signals that should feed the score |
| Email and calendar | Gmail, Outlook | Meetings booked and held, follow-up activity |

Say which you'll use and what's missing. A CSV of last quarter's leads and outcomes works
too. Read from their tools; never copy CRM data into Kowalah.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `lead-handoff`. When they have their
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

**If Kowalah isn't connected,** say that connecting lets the team keep this process and
its KPIs in one place and picks up the reference process when it's published, and offer to
connect it (`marketing-team-context` has the steps). Carry on with the principles at the
end of this skill.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** work this week's handoffs and rejections.

- **Set it up:** there's no written definition or agreement with sales.
- **Improve what we have:** there is one, but sales rejects or ignores the leads.

## Help with this one

The output is **this week's handoff list**: leads handed over and not yet worked, leads
rejected and why, and anything to raise with sales.

1. Pull leads handed over in the last seven days with no sales activity, and those
   rejected.
2. For each rejection, check the reason against the agreement. Unclear reasons go back to
   the seller.
3. Draft the note to the sales leader: what's waiting, what's late, and the pattern in the
   rejections. Never send it without a yes.

## Set it up

The output is a **marketing and sales handoff agreement**: one page both leaders sign. The
frame is in `references/outputs.md`.

1. **Define the stages in the team's words,** with sales in the room or on the draft:
   what makes a lead marketing qualified, what makes sales accept it, and what makes it an
   opportunity. Each needs a test anyone could apply.
2. **Design the score from evidence, not opinion.** Look at won and lost deals: which fit
   and behaviour signals showed up before the good ones? Fit (who they are) and intent
   (what they've done) are scored separately, so a perfect-fit account with no intent
   doesn't look like a hot lead.
3. **Agree the handoff:** who receives what, how fast sales picks it up, what the handover
   brief contains, and what happens out of hours.
4. **Agree the way back:** sales accepts or rejects every lead with a reason from a short
   fixed list, and rejected leads go to nurture or are closed, not lost.
5. **Agree the review:** who looks at acceptance and rejection reasons, and how often.
6. **Measure the baseline** from the CRM before setting targets.

## Improve what we have

The output is a **handoff review**: where leads are lost, why, and the two or three changes
that matter most.

1. **Trace last quarter's leads** from creation to outcome, by source and score band.
   Where do they stop?
2. **Read the rejection reasons.** If there aren't any, that's the first finding.
3. **Test the score:** do high scores convert better than low ones? If not, the score is
   noise and should be rebuilt from the won deals.
4. **Check speed:** how long between handover and first sales activity? A handoff sales
   ignores reads as a quality problem but is often a capacity or routing one.
5. **Recommend changes,** each with the step, the owner on each side, the KPI it should
   move and how they'll know.

## Prep the alignment meeting

When they ask to prepare a marketing and sales meeting: read the agreement, pull the
numbers since the last one, and write a one-page brief. Lead with one verdict line, then
acceptance by source, rejection reasons, speed of follow-up, and one or two decisions to
ask for.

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
  through `raise-idea`.
- **Without a map,** offer to save their process with `kowalah_save_process` and
  `kowalah_save_process_step`: each step with its owner and how it's done today. Add KPIs
  with `kowalah_save_process` `kpis`: `baseline_value` now, `target_value` once agreed, and
  `benchmark_value` only with a `benchmark_source`.
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "lead
  scoring", "rejection reasons"). Before a step goes to an agent, agree its check with the
  owner and save it with `kowalah_save_process_step_eval`. Propose changes to an existing
  process with `kowalah_propose_redesign` or `kowalah_propose_process_change`. If nothing
  fits, offer `raise-idea`.

## Real numbers

Most come from the CRM: leads by stage and source, time from handover to first activity,
acceptance and rejection with reasons, conversion to opportunity and to won. Score history
comes from marketing automation. Name the source and date range for each. A number that
can't be read is a finding, not a zero.

## Log what happened

Offer to record what changed, only with a yes: a reading on the number the work moves with
`kowalah_record_reading` (a KPI on the process or the team's number; a target on it moves
too), and any value delivered through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`. If the agreement changed the handoff, offer to update the
team's `handoffs` context.

## Principles that hold whatever the version

- Definitions are written down, with a test anyone could apply, and both teams sign them.
- Fit and intent are scored separately.
- The score is tested against won deals, not set by opinion.
- Every rejection carries a reason from a short list.
- A rejected lead goes somewhere: nurture or closed, never nowhere.
- Speed of pickup is part of the agreement, on both sides.
- Success is pipeline and revenue, not the number of leads passed.

## Rules

- **Nothing is sent or written to their CRM without an explicit yes** for that action.
- **No invented facts** about leads, deals or people.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits** in their other tools.
- **Name the work, not the tool:** definitions, scoring, handoff, feedback.
- **Stay neutral between the teams.** The aim is an agreement, not a verdict on sales.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
