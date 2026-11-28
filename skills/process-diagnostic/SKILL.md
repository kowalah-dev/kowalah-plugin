---
name: process-diagnostic
description: Read one business process honestly — where its cycle time actually goes, how many handoffs it has, where work branches, loops or drops out, and what has never been measured. Use for "walk me through this process", "why does this take so long", "where are the bottlenecks in X", or before proposing any change to a process.
---

# Process diagnostic

For the person who owns a process and has to decide what to do about it. This is the read
that comes before any redesign. Run it first — `process-redesign` assumes it.

## Read the model before you ask

The operating model already holds the owners, the steps, the timings, the constraints, the
quality bars and the work in flight. **Ask the user only for what it doesn't have.**
Questioning someone about a process the model already describes wastes their time and
tells them you didn't look.

Where the model is missing something, that absence is usually the finding — say what isn't
recorded rather than quietly filling the gap from conversation.

## Sequence

1. **`kowalah_get_process`** with the process UUID. If you do not have the UUID, get it
   from `kowalah_get_operating_model_unit` (the unit's process list) or
   `kowalah_get_update`.
2. **Read the `diagnosis` block first** — before the steps, before the roll-up. It is the
   derived read of how well the process is actually captured, and it decides whether the
   rest of the data can be trusted.
3. **Check `access`** before offering to change anything.
4. Narrate the chain: steps in order, current→target dispositions, gap and constraint
   markers, the DEFINE contract on each step, and the ranked `backlog`.
5. Read how work moves: `transitions`, `path` and `flow` (below). Once the steps are
   captured, ask about branches, loops and ways out if the model doesn't already say.

## The counting rule that governs everything

**A null is "can't say". It is never "none".**

This is the single most important thing to get right, and the easiest to get wrong, because
a null renders as an absence and an absence reads as a clean bill of health.

- `handoff_count` is null whenever *any* step lacks an owner. A partial count would
  understate the handoffs — and the handoffs are where the waiting is. When it is null,
  say so and ask for the missing owners. Do not describe the process as though it flowed
  straight through.
- `cycle.ratio` is null unless *every* step is both timed and costed. A ratio built from
  three of twelve steps makes a process look tighter than it is.
- `touch_minutes_total` is a **floor**, not a total. Read it alongside
  `steps_missing_touch`. "At least 40 minutes, across the eight steps anyone has timed" is
  honest; "40 minutes" is not.

## Work is measured in minutes. Processes are measured in days.

`cycle.ratio` is touch time over elapsed time across the whole chain. **When it is there,
lead with it.**

A process that is 0.4% work and 99.6% waiting cannot be fixed by making the work faster.
That is usually the entire finding, and it reframes the conversation from "can AI do this
step quicker" to "why does this sit for six days between steps". Automating a step inside a
process that is 99% waiting moves nothing.

**When `cycle.ratio` is null, the missing timings are the finding.** Do not skip past it to
the parts you can measure. `cycle.steps_untimed` gives you the sentence: *"nine of twelve
steps have never been timed end to end — we cannot say where this process spends its
time, and that is the first thing to fix."* That is a more useful output than a confident
read of the three steps that happen to have data.

## The rest of the diagnosis block

- `constraint_steps` — steps marked as constraining the whole chain. These rank highest in
  the redesign backlog and are where effort actually pays.
- `steps_missing_output` and `steps_missing_acceptance_criteria` — the DEFINE contract
  gaps. A step with no defined output artifact or no acceptance criteria cannot be handed
  to AI, because there is no bar to hold it to. Route these to `quality-bar`.
- `steps_with_exception_notes` — where the documented process and the real one diverge.
  Worth reading aloud; exception notes are usually where the actual work happens.
- `chased_steps` — steps that need chasing. Chasing is coordination burden, and it is
  invisible in touch time.

## How work moves: branches, loops and ways out

Most processes are not a straight line. Some items are disqualified early, some go round
again for rework, some skip a step. `kowalah_get_process` returns three things that say
how work actually moves:

- `transitions` — the stored arrows. Empty means the process is linear: every item goes
  through every step once, in order. That is a valid answer, not a gap.
- `path` — each step with its ways in and out.
- `flow` — per step, `flow` (the share of items that reach it) and `visits` (flow times
  loop iterations, which is what drives effort and elapsed time), plus the `exitMix` by
  outcome, `touchMinutesPerItem` and `elapsedHoursPerItem`. `missingShares` and
  `loopsMissingIterations` name the arrows nobody has put a figure on. `flow.invalid` is
  set when the stored arrows can't be walked.

### Use the flow when you diagnose

When there are arrows, read `flow` alongside `diagnosis`:

- **Where the volume drops.** A step that half the items never reach should not be
  costed as though every item passes through it. Say where the drop happens and why
  ("about 40% leave as disqualified after the first call").
- **Where loops add elapsed time.** A step with `visits` above 1 is done more than once
  per item. Rework loops are often where the waiting is, and they multiply both touch
  time and elapsed time.
- **The exit mix.** What share leaves as success, and what share is lost, parked or
  disqualified, and how late in the chain that happens. An item disqualified at step 6
  has paid for five steps.

**The same counting rule applies: a null is unknown, never 100% and never zero.** When
`missingShares` or `loopsMissingIterations` is not empty, name those arrows and say the
figures that depend on them can't be given yet. Don't fill them in from a guess.

### Capture the arrows

When the process has steps but no arrows, or the arrows look wrong, ask. Keep it light:
four questions, and only the ones the model doesn't already answer.

1. **Ways in.** Does work arrive in more than one way? Roughly what share comes in each
   way?
2. **Splits.** Is there a point where it splits? Where, and roughly what share goes each
   way? Some of these are exits (disqualified, routed elsewhere) rather than onward paths.
3. **Loops.** Does anything go round again? Back to which step, how many times for a
   typical item, and how many for a large or difficult one?
4. **Ways out, and parallel work.** What are the ways out, and which count as success?
   Does anything run alongside the main path rather than instead of it?

If the answer is "it's a straight line", stop: a linear process needs no arrows.

If the person doesn't know a share or a number of times round, leave it null and say it
is unknown. Never put in 100, and never round a guess into a figure. An unknown share is
reported as unknown downstream, which is the honest answer.

How the answers become arrows:

- `entry` — a way in (`from_step_id` null), with `share_pct` when there is more than one.
- `next` — the usual onward path. `parallel: true` marks a track every item also takes,
  alongside the others; it carries no share.
- `branch` — one of several onward paths, each with `share_pct`: the share of the items
  leaving that step that take it. The arrows leaving one step should add up to 100.
- `loop` — back to the same or an earlier step, with `iterations_typical` (counting the
  first pass, so 2 means done once and redone once) and `iterations_large`. Only loops may
  point backwards.
- `exit` — a way out (`to_step_id` null), with `exit_outcome`: `success`,
  `disqualified`, `nurture`, `routed`, `lost`, `parked` or `other`.

Put where a figure came from in the arrow's `notes` ("from the team lead, last quarter's
pipeline report").

### Save the whole set, after a yes

`kowalah_save_process_transitions` **replaces every arrow on the process**. Start from the
stored `transitions` (they carry the step ids), change what the person told you, and send
the complete list, including the arrows you are not changing. Sending only the new arrows
deletes the rest.

1. Show the person the full set in plain words before saving, one line per arrow: "In
   from the web form (about 70%) and from referrals (about 30%). After the first call,
   about 40% exit as disqualified, the rest go on to the proposal. The proposal goes back
   for rework about twice, four times on a large deal. Exits: signed (success), lost."
   Mark each unknown as unknown.
2. Check it with `dry_run: true` if you want the warnings before asking.
3. Save only after a clear yes, with a `reason` saying where the flow came from.
4. **Relay every warning.** Shares that don't add up to 100, a step with no way out, a
   step nothing reaches: these don't block the save, but they usually mean a missing
   arrow. Tell the person and ask whether to fix it.

Saving arrows needs the same rights as editing the steps. When `access.can_edit` is false,
file what you learned with `kowalah_propose_process_change` instead.

## Measures that belong to one step

`kpis` comes back as `{ process, steps }`: the process's own KPIs, then each step's. When a
measure belongs to one step (time to first response belongs to the first-response step),
attach it there: `kowalah_save_process` with `kpis`, setting `process_step_id`. A step KPI
is context for that step and is never summed into the process's figures.

Record a benchmark only with its source. `benchmark_value` needs `benchmark_source`,
specific enough for someone to check it (the report, survey or named peer), and
`benchmark_checked_at` when you know it. A benchmark with no source is refused, and you
shouldn't want one anyway: a number nobody can trace is an opinion. When you quote a
benchmark, quote its source with it.

## Use it to challenge, not just to report

The diagnosis is a set of questions to put to the owner, not a summary to read back. Good
challenges:

- "Four different people own steps in this chain. What happens between step 3 and step 4?"
- "Six of these steps have no acceptance criteria. How does anyone know when they're done
  right?"
- "The constraint is step 7, but the two initiatives aimed at this process both target
  step 2."
- "This is 12 minutes of work spread across 9 days. What are we actually trying to fix?"
- "Four in ten items are disqualified at step 5, after four steps of work. Could that
  check happen first?"
- "The review goes round about three times on a typical item. That loop is most of the
  elapsed time."

## Before offering to change anything

`access` reports what this user may do to this process: `relationship`
(`at_own` / `below` / `at_peer` / `above` / `lateral`), `can_edit`, `can_create`,
`can_propose`.

**When `can_edit` is false, the route is `kowalah_propose_process_change`, not an edit that
will be refused.** Say which route you are taking and why — "this process is owned by
Operations, so I'll file this as a proposal for its owner rather than editing it" is a
useful sentence, not an apology.

`initiatives` lists the opportunities, deliverables and projects already aimed at this
process, pinned to a step where relevant. It is filtered to what this user may personally
see, so it can legitimately differ between colleagues — do not present it as the complete
list of work on this process.

## When an agent or tool runs a step

A step whose `platform_detail` names an agent or tool ("Brian drafts the reply", "the
Koko skill triages enquiries") but whose `implementations` are empty has the tool only in
free text. Offer to record it properly: `kowalah_get_ai_estate` to find the asset (or
`kowalah_record_ai_assets` to add it, if the user confirms it exists), with
`serves_step_ids` pointing at the step. Then the estate can say which steps depend on it,
and the step can say what runs it.

## What the process has delivered

`outcomes` lists the value recorded on the process and its steps, with `totals` per unit.
Claimed and verified are kept apart, and so are one-off and recurring. Read it alongside
the timings: a step that has had AI on it for months with no outcome recorded isn't a step
where nothing improved. Nobody has said what improved. Ask, and if the user knows, record
it (`outcomes` skill).

## Where to go next

- The process needs restructuring, not just better paint → `process-redesign`
- Steps lack acceptance criteria or quality checks → `quality-bar`
- Something needs to go to the Kowalah team → `raise-opportunity`
- Someone reports a saving or a win on this process → `outcomes`
