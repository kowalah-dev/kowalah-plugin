---
name: win-loss-and-competitors
description: Why do we lose, and to whom? Set up, improve or run your team's win-loss reviews and competitive intelligence, from the closed deal to a sharper message and a battlecard sales actually uses. Use for "why did we lose this deal", "who are we losing to", "what do buyers say about us", "set up win-loss interviews", "write a battlecard for this competitor", "our positioning isn't landing", "a new competitor keeps coming up", "what did we learn from last quarter's losses", or "update our competitor list".
---

# Win-loss and competitors

For the marketing team leader who owns positioning and the story sales tells. Sales owns
the deal and usually the relationship with the buyer; product marketing, or whoever holds
positioning, owns what the team learns from it. The job is to find out honestly why deals
are won and lost, and turn that into a message, a battlecard and decisions that change the
next deal.

Most teams already have opinions about why they lose. This process replaces opinion with
what buyers actually said, and keeps the competitor picture current for everyone.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah's reference map**, so it stays current. Never
write steps, KPIs or benchmarks from memory and present them as Kowalah's or as sourced.

## Before you start

**1. Read the reference process.** Call `kowalah_get_reference_map` with
`win-loss-and-competitors`.

- **If it returns,** use it as it returns it: `why_it_matters` to open, `steps` and
  `transitions` as the process, each step's `recommended_disposition`,
  `redesign_pattern` and `escalation_trigger` for how AI takes it and when a person
  decides, and each step's `kpis` and `checks`. Say which version you're using.
- **If there's no published map,** say plainly that Kowalah has no reference process for
  this yet. Build the process with them from how they work today and good practice, and
  label it as theirs, not a Kowalah reference. Quote no benchmark you can't source.
- **If Kowalah isn't connected,** say that connecting keeps the team's process, its KPIs
  and the competitor picture in one place for everyone, and offer it
  (`marketing-team-context` has the steps). Then carry on with the principles at the end.

**2. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need what the organisation sells and to whom, its positioning, the competitors it already
names, the claims it doesn't make, the team's number and who owns positioning. The
organisation's `competitors` and `positioning` sections are what this process keeps
current: read them first and treat them as the starting picture. Ask only for what's
missing.

**3. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Closed deals, stage, value, loss reason, competitor field |
| Call recording | Gong, Chorus, Fireflies | What buyers and sellers said, competitor mentions |
| Survey | Typeform, SurveyMonkey, Qualtrics | Buyer answers after the decision |
| Review sites | G2, Capterra, Trustpilot | What customers say about you and competitors |
| Email and calendar | Gmail, Outlook | Interview scheduling, buyer threads |

Say which you'll use and what a missing one would add. Never require one: a pasted
export, a call transcript or their own notes work. Never copy CRM or call data into
Kowalah.

**4. Check for their own version.** In their team's unit
(`kowalah_get_operating_model_unit`), look for a win-loss or competitive process. If there
is one, read it with `kowalah_get_process`. Their version comes first wherever it differs.

## Pick the mode

- **Set it up:** nobody talks to buyers after the decision, or loss reasons are a dropdown.
- **Improve what we have:** reviews happen but nothing changes, or sales ignores the
  battlecards.
- **Run it this week:** work the deals that closed recently.

Three tasks also run on their own: **why did we lose this deal**, **write the battlecard**
and **update the competitor picture**.

## Set it up

The output is a **win-loss programme on a page** and an **interview guide**. Frames are in
`references/outputs.md`.

1. **Agree who owns what.** Who picks the deals, who runs interviews (someone who wasn't
   on the deal is better), who writes the readout, and who acts on it in sales and product.
2. **Pick the deals:** wins and losses, recent enough that the buyer remembers, with a
   rule for which ones (all over a size, or a sample each month).
3. **Write the interview guide** from their buying process: the trigger, the alternatives
   considered, how they decided, what nearly changed their mind.
4. **Agree the readout and its rhythm:** what goes to whom, and when.
5. **Measure the baseline** from the CRM where you can.

## Improve what we have

The output is a **gap read**: where their process differs from the reference (or from
good practice, labelled as such), what it costs, and two or three changes.

1. Get their version: from Kowalah, or have them talk it through.
2. Compare it step by step. Look hardest at loss reasons recorded only by the seller,
   readouts nobody acts on, and battlecards nobody opens.
3. Read the real numbers where you can; say which are missing.
4. Recommend two or three changes, each with the step, the owner, what it should move and
   how they'll know.

## Run it this week

The output is **this week's list**: recently closed deals worth a conversation, what the
CRM and calls already say about each, and drafts of the interview requests.

1. Pull deals closed in the period from the CRM, or ask for an export.
2. For each, gather what's on record: stage reached, loss reason, competitor named,
   mentions in calls.
3. Draft the interview request for the ones to follow up. Never send it.
4. Note any competitor that's new or showing up more often.

## Why did we lose this deal

1. Read the deal and its calls if connected.
2. Separate what the buyer said from what the seller recorded, and quote the buyer
   accurately.
3. Say what's known, what's a guess and what would settle it (usually a conversation with
   the buyer).

## Write the battlecard

1. Start from the competitor in the context and what buyers have said, with sources.
2. Draft the card (frame in `references/outputs.md`): where they win, where you win, the
   questions that expose the difference, and what not to say.
3. Make no claim on the context's "claims we don't make" list, and no claim about the
   competitor you can't source.

## Update the competitor picture

Offer to update the organisation's `competitors` and `positioning` sections with
`kowalah_update_context`, as drafts (`source: "proposed"`), with a one-line reason.
Members can't change the organisation layer: draft it and suggest who to send it to.
Without Kowalah, update `marketing-team-context.md`.

## Keep it in Kowalah

- **With a published map:** admins and core team adopt it with
  `kowalah_adopt_reference_map` and the team's `org_unit_id`, then capture how each step
  is done today with `kowalah_save_process_step` (`current_disposition`). Members can ask
  through `raise-opportunity`, naming the map.
- **Without one:** offer to save their own process with `kowalah_save_process` and
  `kowalah_save_process_step` (owners, `current_disposition`), and its KPIs through
  `kowalah_save_process` `kpis` (`baseline_value` now, `target_value` once agreed,
  `benchmark_value` only with a `benchmark_source`).
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "call
  analysis", "battlecard"). Before a step goes to an agent, agree its check with the
  owner and save it with `kowalah_save_process_step_eval`. Propose changes with
  `kowalah_propose_redesign` or `kowalah_propose_process_change`. If nothing fits, offer
  `raise-opportunity`.

## Real numbers

The CRM holds win rate by competitor, loss reasons, deal size and cycle length. Call
recording holds how often a competitor comes up. Surveys hold the buyer's own reasons.
Name the source and date range for each. A number nobody records is a finding.

## Log what happened

Offer, in one go and only with a yes: a KPI reading with `kowalah_save_process` (`kpis`,
`current_value`), progress on the team's goal with `kowalah_record_goal_reading`, and
value delivered through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`. Offer to update the context if something changed.

## Principles that hold whatever the version

- Talk to buyers, not only to sellers. The seller's loss reason is a hypothesis.
- Interview wins as well as losses.
- Someone who wasn't on the deal asks the questions.
- Ask how they decided, not only what they decided.
- A finding nobody acts on wasn't worth collecting. Every readout names an owner.
- Battlecards are short, sourced and updated when the market moves.
- Never disparage a competitor with a claim you can't source.

## Rules

- **Nothing is sent or written to their tools without an explicit yes.**
- **No invented facts** about buyers or competitors. Every claim traces to a source.
- **Quotes are accurate,** and attributed only as the buyer has allowed. Anonymise by
  default.
- **No steps, KPIs or benchmarks from memory** presented as Kowalah's or as sourced.
- **Name the work, not the tool.**
