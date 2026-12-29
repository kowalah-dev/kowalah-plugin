---
name: inbound-response
description: How fast should we follow up leads, and who does it? Run, improve or set up your team's inbound response and signal follow-up, from the demo request or pricing-page visit to a meeting handed to sales. Not for lead scoring or the agreement with sales (`lead-handoff`), or leads who aren't ready yet (`nurture`). Use for "our leads go cold", "how quickly should we respond", "who should own inbound", "set up a lead response SLA", "sales say we're slow", "what do we do with intent signals", "reply to this lead", "follow up these webinar attendees", "triage this week's inbound", or "how good is our speed to lead".
---

# Inbound response and signal follow-up

For the marketing team leader who owns what happens after someone raises their hand or a
buying signal shows up. The job is to turn every hand-raiser and every signal into a
booked meeting or a clean "no", fast, with the context sales needs.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they have one, with
the reference map behind it. That way it stays current. Never
write steps, KPIs or benchmarks from memory when Kowalah is there.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need, at least: what they sell and the ICP tiers (to qualify), the team's number, who owns
inbound and signals, their tools, and the handoff to sales. Ask only for what's missing and
this task needs. If there's no context, offer `marketing-team-context` first, or ask the
few questions this task needs and offer to save the answers at the end.

**2. See what's connected.** Look at the tools this assistant has:

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Leads, owners, timestamps, stages, open deals, meetings |
| Marketing automation and forms | HubSpot, Marketo, Pardot | Form fills, sources, sequences, opt-outs |
| Analytics | GA4 | Visits to pricing and demo pages, by source |
| Intent and signals | 6sense, Demandbase, Bombora, G2 | Accounts showing intent, and why |
| Enrichment | Clay, Apollo, ZoomInfo | Person and account details, job changes |
| Email and calendar | Gmail, Outlook | Replies, sent follow-ups, meetings booked |

Say which you'll use, which are missing and what a missing one would add, in a line or
two. Never require one: a pasted lead or a CSV export works. Read from their tools; never
copy their CRM data into Kowalah.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `inbound-response`. When they have their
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

**If Kowalah isn't connected,** don't reconstruct the process from memory. Say that the
team's process, its KPIs and sourced benchmarks come from Kowalah, and offer to connect it
(`marketing-team-context` has the steps). Until then, you can still help with the tasks
below using the principles at the end of this skill, and say that's what you're doing.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** work the actual leads and signals in front of them.
- **Set it up:** there's no agreed process, or it lives in one person's head.
- **Improve what we have:** it exists, but leads go cold, sales complain or the numbers
  are off.

Two tasks also run on their own when someone just asks: **respond to a lead** and
**follow up a signal**.

## Help with this one

The output is **this week's list**: every open lead and signal, what to do with each, and
drafts ready to approve.

1. **Pull what's open:** leads from the last seven days with no reply or next step, and
   accounts showing signals. Or ask for a paste or export.
2. **Take each through the process's steps** to one of its ways out: routed, disqualified,
   nurture, follow up now or book.
3. **Draft the first touches** for those to follow up now.
4. **Flag what's late** against their agreed response times, and any sequence still
   running after a reply.
5. **Show one table,** most urgent first.

Offer to run it every Monday as a scheduled task, if their assistant can schedule.

## Set it up

The output is an **inbound response agreement**: one page the team and sales sign up to.
The frame is in `references/outputs.md`; its rows come from the process's steps.

1. **Walk the process with them,** a step at a time. For each step, agree who owns it (by
   name, from the context), how it's done (say what the reference map recommends and why, then let
   them choose), and its KPI. Targets wait for a baseline.
2. **Fix the definitions** that cause most arguments: what's qualified, what goes to
   nurture, what's disqualified, and who works an account with an open deal. The
   process's ways out are the starting list.
3. **Set response times** by lead type, in working hours, using the speed-to-lead KPI and
   what the reference map says about the evidence.
4. **Agree the handoff:** what the brief to sales holds, and that sales accepts or rejects
   each meeting with a reason.
5. **For signals,** agree which sources count, who sweeps them and when, and apply the
   lawful basis check (the team's, or the reference map's) before anyone is contacted. Say it's not legal advice.
6. **Measure the baseline** from their tools (see "Real numbers"). A target without a
   baseline is a guess.

**With an organisation in Kowalah,** offer to keep the process for the whole team. Admins
and core team adopt the map with `kowalah_adopt_reference_map` (`reference_map:
"inbound-response"`, and the team's `org_unit_id`). It arrives as a draft process with the
map's steps, KPIs and benchmarks. Then capture how each step is done today: ask "how do
you do this today?" and save its `current_disposition` with `kowalah_save_process_step`.
Until a step is captured, its gap is unknown, not zero. Members can't adopt; offer
`raise-idea` to ask their admin, naming the map.

## Improve what we have

The output is a **gap read**: where their process differs from the reference, what it
costs, and the two or three changes that matter most.

1. **Get their version:** from Kowalah, or have them talk it through, from the form fill
   to the meeting: who does each part, and how long each part takes.
2. **Compare it step by step** with the reference map: same, different or missing. Use each step's
   escalation trigger and checks to probe where it goes wrong.
3. **Read the real numbers** where you can. Where you can't, say which are missing. An
   unmeasured step is a finding, not a zero.
4. **Lead with waiting time.** A lead usually waits hours in a queue for minutes of work.
   Show where it waits.
5. **Recommend two or three changes,** each with the step, the owner, the KPI it should
   move and how they'll know.

**With Kowalah,** offer to propose the redesign on their process with
`kowalah_propose_redesign`, and to record KPI baselines with `kowalah_save_process`
(`kpis`, by id: `baseline_value` now, `target_value` once agreed).

**Weak steps and agents.** For any step they want to hand to AI, check the shelf before
anyone builds: the step's `accelerators` in the reference map, then `kowalah_find_accelerator` with
words for the work. The reference map's `agents` are the templates to start from. If nothing fits,
offer `raise-idea`. Before a step goes to an agent, agree its check with the step's
owner, starting from the process's checks, or the reference map's; with Kowalah, save it with
`kowalah_save_process_step_eval`.

## Respond to a lead

When someone pastes or names one inbound lead (a form fill, a demo request, a chat, a
reply):

1. **Check the CRM** if it's connected: an existing customer or open deal goes to the
   account owner, not into a sequence.
2. **Qualify it** against the ICP tiers in the context, and say why in a line. Anything
   the process's escalation triggers name goes to a person.
3. **Find the why now:** what they asked for, what they looked at, what their company is
   doing. Every claim needs a source. If there's no specific trigger, say so; never invent
   one.
4. **Draft the reply** in the team's voice. It names the trigger, makes one ask (usually a
   meeting, with their booking link), invents nothing and makes no claim on the context's
   "claims we don't make" list.
5. **Never send it.** Show the draft. They approve or edit and send it, or you send it
   through their email or CRM tool only after an explicit yes.

## Follow up a signal

When someone brings a reason to reach out that isn't a hand-raise (a pricing-page visit,
an intent surge, a job change, event or webinar attendees, a download):

1. **Decide whether it's worth a touch,** and say why. One page view usually isn't; a
   target account showing intent on what you sell usually is.
2. **Apply the lawful basis check** (the team's, or the reference map's) to anyone found
   through a signal before drafting. If it isn't met or isn't recorded, stop and say
   what's needed. Without either, say a lawful basis check is needed first and to check
   with whoever owns data protection. Not legal advice.
3. **Draft the follow-up** as for a lead, with the signal made specific and honest. Never
   tell someone you watched them browse.
4. **Plan the sequence** as the process's follow-up loop describes, stopping at the first reply
   or opt-out. Draft the next touch only when it's due.

## Real numbers

For each KPI the process lists, find the tool that holds it, read it, and name the source and
date range. Most come from the CRM (timestamps, owners, stages, meetings, opportunities);
reply rates come from the email or sequence tool; signal KPIs from the intent tool and CRM
activity. If a KPI can't be read from anything connected, say so.

Compare each with its benchmark where there is one (the team's, or the reference map's),
with its source and date. A benchmark is what comparable teams report, not their target.
Where there's no reliable benchmark, say that too.

## Log what happened

At the end, offer to record what changed, in one go and only with a yes. With Kowalah:

- a reading on the number the work moves (a KPI on their process, or the team's number):
  `kowalah_record_reading`, naming the source. A target on that number moves with it;
- value delivered (hours saved, a meeting booked from a signal): offer `outcomes`.

Without Kowalah, add a dated line to `marketing-team-context.md`. If they told you
something new about the team, offer to update the context.

## Principles that hold whatever the version

Use these to judge anything, and on their own when no process is available.

- The clock starts when the buyer acts (the form fill), not when the lead is assigned.
- Every queue needs one named owner, and a rule for out of hours and absence.
- Check for an open deal or existing customer before anyone writes.
- Name the trigger. A reply that could go to anyone gets treated that way.
- Stop on the first reply or opt-out, every time.
- Qualification is agreed with sales, and every rejection carries a reason.
- The handoff carries the trigger, the research and what was said.
- Count meetings held and pipeline created, not meetings booked.

## Rules

- **Nothing is sent, booked or written to their CRM without an explicit yes** for that
  action.
- **No invented facts** in a draft or brief. Every claim traces to a source.
- **No steps, KPIs or benchmarks from memory.** They come from the team's process or the reference map, with sources and
  dates.
- **Say before anything costs credits** in their other tools, such as enrichment lookups.
- **Name the work, not the tool:** speed to lead, routing, handoffs.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
