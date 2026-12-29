---
name: nurture
description: What do we do with leads who aren't ready? Run, improve or set up nurture for people who fit but aren't buying yet, from who goes in and what they receive to what brings them back to sales. Not for the first reply to a new lead (`inbound-response`) or what counts as an MQL (`lead-handoff`). Use for "what do we do with leads that aren't ready", "our nurture emails don't work", "build a nurture programme", "what should we send this lead", "how do we re-engage old leads", "when should a nurtured lead go back to sales", or "our database is full of people we never talk to".
---

# Nurture

For the marketing team leader with a database full of people who fit but weren't ready
when they first raised a hand. The job is to keep them close, usefully, and bring them
back to sales at the moment they are ready.

Most nurture fails in one of two ways: nobody goes in on purpose, or nobody ever comes
out. This skill fixes both ends as well as the middle.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks from memory and present them as Kowalah's.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`: what
they sell, the ICP tiers, the team's voice and "claims we don't make", and who owns
nurture. Ask only for what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| Marketing automation | HubSpot, Marketo, Pardot | Lists, programmes, sends, opens, clicks, unsubscribes |
| CRM | HubSpot, Salesforce | Who's in nurture and why, who came back, opportunities |
| Analytics | GA4 | Return visits to pricing and product pages |
| Intent | 6sense, Demandbase, Bombora | Nurtured accounts showing new intent |
| Content | CMS, content library | What's available to send |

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
2. **The reference map:** `kowalah_get_reference_map` with `nurture`. When they have their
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
its KPIs in one place, and offer to connect it (`marketing-team-context` has the steps).
Carry on with the principles at the end of this skill. The inbound response map sends
leads here through its nurture ways out ("fit, but no timing" and "no reply by the end of
the sequence"). If they run `inbound-response`, those exits are the main way in.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** decide what to send, and who's ready to go back to sales.

- **Set it up:** there's no nurture, or it's one newsletter to everyone.
- **Improve what we have:** it exists, but nobody comes back, or unsubscribes are high.

## Help with this one

The output is **this week's nurture list**: who's showing signs of being ready, what to
send next by track, and anything to stop.

1. Pull nurtured contacts with new activity or intent since last week.
2. For each, say whether it meets the agreed way out, and draft the note to the owner if
   it does.
3. Check next sends by track and flag anything stale or off-voice.

## Set it up

The output is a **nurture plan**: who goes in, the tracks, what each sends, and what
brings someone back. The frame is in `references/outputs.md`.

1. **Agree the ways in:** which leads go to nurture, from where, and with what consent or
   lawful basis to email them.
2. **Split into a few tracks** by what differs in what they need: segment, stage of
   thinking, or the reason they weren't ready. Fewer, better tracks beat many thin ones.
3. **Plan the content per track:** useful on its own, in the team's voice, each piece with
   one next step. Use what exists before writing anything new.
4. **Agree the ways out:** the behaviour or signal that sends someone back to sales, who
   picks it up and how fast, and when someone leaves nurture for good.
5. **Measure the baseline** before setting targets.

## Improve what we have

The output is a **nurture review**: what happens to people who go in, and the two or
three changes that matter most.

1. **Follow a cohort:** of those who went in last quarter, how many engaged, came back,
   became opportunities, or left?
2. **Read the ways out.** If nobody ever comes back to sales, the exit rule is the
   problem, not the emails.
3. **Read the content** against the team's voice and what each track needs.
4. **Recommend changes,** each with an owner, the KPI it should move and how they'll know.

## What should we send this lead

When someone asks about one person: read what's known (why they're in nurture, what
they've engaged with), suggest the next piece and why, and draft the message in the
team's voice. Never send it without a yes.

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
- **Without a map,** offer to save their process with `kowalah_save_process` and
  `kowalah_save_process_step` (owner and how each step is done today), and its KPIs with
  `kowalah_save_process` `kpis`: `baseline_value` now, `target_value` once agreed,
  `benchmark_value` only with a `benchmark_source`.
- **Weak steps:** check the shelf with `kowalah_find_accelerator` ("nurture", "content
  personalisation", "re-engagement"). Agree an agent's check with the owner and save it
  with `kowalah_save_process_step_eval`. Propose changes with `kowalah_propose_redesign`
  or `kowalah_propose_process_change`, or `raise-idea` if nothing fits.

## Real numbers

Sends, engagement and unsubscribes come from marketing automation; who came back and
became an opportunity from the CRM; return visits from analytics; new intent from the
intent tool. Name the source and date range. A number that can't be read is a finding,
not a zero.

## Log what happened

Offer to record, only with a yes: opportunities from nurture as a reading on the number
with `kowalah_record_reading`, and value delivered through `outcomes`. Without Kowalah, add
a dated line to `marketing-team-context.md`.

## Principles that hold whatever the version

- People go into nurture on purpose, with a reason recorded.
- Everyone in nurture has a lawful basis to be emailed.
- Every piece is useful on its own and has one next step.
- A few tracks done well beat many done thinly.
- A clear signal brings someone back to sales, and someone owns picking it up.
- People who never engage leave, rather than staying forever.
- Success is people coming back and buying, not opens.

## Rules

- **Nothing is sent or written to their tools without an explicit yes.**
- **No invented facts** in any message.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits** in their other tools.
- **Name the work, not the tool:** ways in, tracks, ways out.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
