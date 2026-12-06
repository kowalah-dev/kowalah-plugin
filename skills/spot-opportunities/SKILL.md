---
name: spot-opportunities
description: Talk through your team's work and find where AI would actually help you hit your number, starting from what you already run and what already exists, not generic advice. Not for getting your top project done (`top-project`), or work that has its own skill, such as `inbound-response`. Use for "where could AI help my team", "what should we be using AI for", "my team's drowning, what can we take off them", "what should I automate first", "the CEO wants an AI plan for marketing", or when someone has been asked to find AI opportunities and doesn't know where to start.
---

# Spot opportunities in your team's work

For the marketing team leader, or anyone in their team. They've usually been told to "find
where AI can help", and the internet has given them a list of fifty tools. This
conversation gets from "here's what my team does all week" to **something they can use
today** or **one well-formed opportunity**. Not a list of twelve ideas.

## Read before you ask

1. **The team context.** `kowalah_get_context`, or `marketing-team-context.md` without
   the connector. It holds what the team sells, its number, who owns what, its tools and
   the processes it runs today. Don't ask for any of that again. If there's nothing, ask
   two questions (what the team is on the hook for, and what fills the week) and offer
   `marketing-team-context` at the end.
2. **Their processes.** With Kowalah, look at their team's unit in
   `kowalah_get_operating_model_unit`. If the work they describe is already a mapped
   process, read it with `kowalah_get_process`: its steps, owners, timings and gaps are the
   conversation, and you don't need to ask.
3. **How good teams do it.** `kowalah_find_reference_map` lists every published map with
   its entry points and steps. Choose the map and entry point that fit the work they
   describe; don't rely on their words matching a map's. If one fits, it shows where AI
   usually takes each step, and `your_processes` shows a version their team already runs. If one of this plugin's process skills covers the work (for example
   `inbound-response`), hand over to it: it goes deeper than this conversation can.
4. **The organisation's AI vision,** if there is one: `kowalah_get_vision`. Use its
   principles in their own words when you test an idea. If it's empty, carry on without
   it; never invent one.

If `kowalah_get_update` shows they're the only admin of an organisation with nothing in
it, check they expected that (see `marketing-team-context`'s connecting notes) before
anything gets logged.

## Start from the number

Ask what the team is behind on, or worried about, this quarter: pipeline, meetings, speed,
content output, a launch. Opportunities that move the team's number are worth more than
ones that save a few minutes somewhere comfortable.

## Then follow the friction

Not a questionnaire. Ask what the team does, then follow what hurts.

**Their first answer will usually be a tool**: "we should get an AI SDR", "could AI write
our blogs". That's a solution. Take it, then go underneath: what makes the current way
painful?

Questions that surface real things:

- **What waits?** Leads sitting in a queue, briefs waiting for sign-off, a campaign
  waiting for data. Waiting is most of the elapsed time and shows on no timesheet.
- **What gets redone?** Rework means something upstream isn't right.
- **What gets chased?** Chasing sales for feedback, chasing agencies, chasing approvals.
- **Where is data copied between tools?** Re-keying between the CRM, spreadsheets and the
  ad platforms is the most common real finding, and nobody volunteers it.
- **What does the team dread?** The monthly report, list cleaning, the event follow-up.
- **What does only one person know how to do?** A risk as well as an opportunity.

Follow one thread properly rather than collecting six.

## Check what already exists

`kowalah_find_accelerator` as soon as you have something concrete. Search the problem, not
their proposed solution: "lead enrichment" and "CRM data quality", not "an AI tool to fix
our CRM". Each result says how to get it for their assistant, what it can read or do, and
whether a person approves its actions. For a step of a mapped process, pass its
`process_step_id`.

**If something fits, the best outcome is them using it today.** Say what you found and
offer it.

## Test it

Ask what it would move: which number, by roughly how much, and how they'd know. If the
organisation has an AI vision, name the principle it serves, using both halves of the
principle (the assertion and its counter-clause, "not a good idea in search of one"). If
it serves nothing, say so: plenty of good work sits outside a vision, and the mismatch is
worth saying out loud. If the vision is more than a year old, say that too.

## Where it goes

Pick one route, not all three.

- **Something exists** → hand it over and stop.
- **It's about a process already in Kowalah** → `kowalah_propose_process_change`, against
  the process and, if it fits, the step. The owner picks it up. Anyone can propose against
  any process they can see, and nothing changes until the owner acts.
- **It's new** → hand over to `raise-opportunity`, which writes it up, scores it and puts
  it on the organisation's backlog. Don't write the opportunity here.

## Be straight with them

- **Nothing is promised.** An opportunity is an idea the organisation's admins and core
  team weigh against everything else.
- **"Nothing here" is a fine outcome.** A team leader who understands their own process
  better, with nothing logged, has had a useful half hour.
- **They may not see everything.** Members see their own opportunities and those they're a
  stakeholder on. `kowalah_list_opportunities` shows what they've raised before; there may
  be work on this already that they can't see.
- **More than one organisation?** Ask which. Never guess.
