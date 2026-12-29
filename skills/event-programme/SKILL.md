---
name: event-programme
description: We're running an event. What do we do before, on the day and after, so it turns into pipeline? Plan, run and follow up events, webinars, roundtables and trade shows. Not for a campaign with no event (`campaign-planning`) or replying to one lead (`inbound-response`). Use for "we've got a stand at a trade show", "plan our webinar", "who should we invite", "how do we follow up these attendees", "our events don't produce pipeline", "write the event run sheet", or "is this event worth it".
---

# Event programme

For the marketing team leader who has an event coming: a webinar, a roundtable, a
conference stand or their own customer day. The job is an event that the right people
attend, that sales uses, and whose follow-up turns conversations into meetings within
days, not weeks.

Most event value is lost after the day: badge scans sit in a spreadsheet, the follow-up
is a generic "thanks for coming", and nobody can say what the event produced. This skill
plans the follow-up before the invite goes out.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never present steps, KPIs or benchmarks from memory as Kowalah's or as sourced.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`: what
they sell, the ICP tiers, the team's number, who owns events, their tools, and the
handoff to sales. Ask only for what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce | Invitees by account, open deals, meetings and pipeline after |
| Marketing automation | HubSpot, Marketo | Invites, registrations, reminders, follow-up emails |
| Event and webinar platforms | Zoom, Hopin, Cvent, Eventbrite | Registrations, attendance, questions, polls |
| Intent and enrichment | 6sense, Clay | Which accounts to invite, and who's there |
| Email and calendar | Gmail, Outlook | Meetings booked on and after the day |

Say which you'll use and what a missing one would add. Never require one.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `event-programme`. When they have their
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

**If Kowalah isn't connected,** say that connecting lets the team keep its event process,
KPIs and results in one place, and carry on with the principles at the end.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** plan, run or follow up the event in front of them.
- **Set it up:** agree how the team runs every event.
- **Improve what we have:** events happen but nobody can say what they produce.

**Follow up these attendees** also runs on its own when someone just asks.

## Help with this one

The output is a **run sheet**: the timeline before, on the day and after, with owners.

1. **Before:** target list (from the ICP and `target-accounts`), invites, reminders,
   sales briefed on who's coming and what to ask.
2. **On the day:** who captures what, how conversations are logged, how meetings are
   booked on the spot.
3. **After:** the follow-up by segment, ready to go the next working day.

## Set it up

The output is an **event playbook**: the steps before, on the day and after, the owner of
each, and what every event reports. Frame in `references/outputs.md`.

1. **Walk the process** (theirs, or the reference map's) with an owner and a KPI for each.
2. **Agree how events are chosen:** which audience, which accounts, and what it must
   produce to be worth repeating.
3. **Agree sales' part:** who attends, which accounts they target, and that they log
   conversations the same day.
4. **Agree the follow-up before the invite:** segments (attended and asked a question,
   attended, registered but missed, met at the stand), the message for each, the owner and
   the speed.
5. **Agree the review:** within weeks, against what the event was for.

## Improve what we have

The output is an **event review**: what recent events produced, where it leaked, and the
two or three changes.

1. Pick one to three recent events. Get what each was for. No stated goal is the first
   finding.
2. Read the numbers: invited, registered, attended, followed up, meetings, pipeline. Show
   the biggest drop.
3. Check how long follow-up took, and whether it was specific.
4. Recommend two or three changes, each with step, owner and measure.

## Follow up these attendees

When someone has a list of attendees, scans or registrants:

1. **Segment the list:** asked a question or booked a meeting, attended, registered but
   missed, met at the stand. Check the CRM: existing customers and open deals go to their
   account owner.
2. **For each segment, use `inbound-response`'s follow-up-a-signal task:** worth a touch
   or not, lawful basis for anyone you didn't already have permission to contact, and a
   draft that names what happened at the event.
3. **The ones who asked for something** are hand-raisers: they go through
   `inbound-response` at its speed.
4. Show the drafts. Nothing is sent without a yes.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map`
  (`event-programme`, the team's `org_unit_id`), then capture how each step is done today
  with `kowalah_save_process_step` (`current_disposition`). Members can ask through
  `raise-idea`.
- **Without a map,** offer to save their process with `kowalah_save_process` and a
  `kowalah_save_process_step` for each step (owner, `current_disposition`), and KPIs with
  `kowalah_save_process` (`kpis`): `baseline_value` now, `target_value` once agreed, a
  `benchmark_value` only with its `benchmark_source`.
- **Weak steps:** `kowalah_find_accelerator` (for example "event follow-up", "attendee
  research"). Agree any agent's check with the owner and save it with
  `kowalah_save_process_step_eval`. Propose changes with `kowalah_propose_redesign` or
  `kowalah_propose_process_change`. If nothing fits, offer `raise-idea`.

## Real numbers

Registrations and attendance come from the event platform; invites and follow-up emails
from marketing automation; meetings, pipeline and won deals from the CRM. Name the source
and date range. If attendees were never tagged to the event in the CRM, say so: that's
why the event can't be judged.

## Log what happened

Offer, with a yes, to record a reading on the number the work moves
(`kowalah_record_reading`, naming the source; a target on it moves too) and value delivered
(`outcomes`). Without Kowalah, add a dated line to `marketing-team-context.md`. Offer to
update the context with anything new.

## Principles that hold whatever the version

- Every event has a stated goal before anyone is invited.
- Invite the accounts you want, not whoever will come.
- Plan the follow-up before the invite goes out.
- Follow up while they still remember you, and say what happened at the event.
- Sales knows who's coming and logs conversations the same day.
- Existing customers and open deals go to their owner, not into a sequence.
- Judge an event by meetings and pipeline, not attendance.

## Rules

- **Nothing is sent, booked, published or written to their tools without an explicit
  yes.**
- **No invented facts** about attendees or what they said.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits or spend.**
- **Name the work, not the tool.**
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
