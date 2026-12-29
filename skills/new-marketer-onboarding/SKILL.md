---
name: new-marketer-onboarding
description: We've hired someone. How do they learn how we work here? Build a new marketer's first weeks from what the team already keeps (what we sell, the number, who owns what, our processes and their KPIs), so they learn how things are done here, not from a stale wiki. Not for setting up the team context in the first place (`marketing-team-context`). Use for "we've got a new starter on Monday", "write an onboarding plan for our new demand gen manager", "how do I get up to speed", "I've just joined the marketing team", "what should a new hire read first", "who should they meet", or "set up onboarding for the team".
---

# New marketer onboarding

For the marketing team leader with a new starter, and for the new starter themselves. The
job is a first few weeks that teach how this team works: what it sells and to whom, the
number, who owns what, the processes the new hire will run, and how good looks. Not a pile
of links.

Most onboarding fails because "how we work here" lives in people's heads. Where the team
has kept its context and processes in Kowalah, the plan is built from them, and it's only
as good as what's been kept. That's worth saying out loud.

This skill is the method: how to run the conversation, what to produce and where the
content comes from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks from memory and present them as Kowalah's.

## Before you start

**1. Work out who you're talking to.**

- **The leader preparing the plan:** they know the role, the starter's name and start date,
  and who the starter will work with.
- **The new hire running it themselves:** they can read the organisation and team context
  and the team's processes, and set up their own person layer. Their person layer is
  private to them, and only they set it.

**2. Read what the team has kept.** With Kowalah:

- the organisation and team context: `kowalah_get_context` (what we sell and to whom,
  positioning, voice, claims we don't make, competitors, the team's scope and number,
  channels and systems, handoffs, who owns what);
- the team's processes: `kowalah_get_operating_model_unit` for the team's unit, then
  `kowalah_get_process` for each process the new hire will touch (steps, owners, KPIs);
- the team's goals: `kowalah_get_goals`;
- the people: `kowalah_find_person` for each person in the team and the people they hand
  work to.

Without Kowalah, read `marketing-team-context.md`.

**3. Say what's missing.** List the gaps plainly: no positioning written down, a process
with no owner, a KPI with no baseline, nobody named for the sales handoff. A gap is a
finding, not a reason to guess. Suggest which gaps the new hire could fill as part of their
onboarding, with the owner's sign-off.

**4. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `new-marketer-onboarding`. When they have their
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

**If Kowalah isn't connected,** build the plan from `marketing-team-context.md` and what
they tell you. Say that connecting lets a new hire read the team's context and processes
for themselves, and offer to connect it (`marketing-team-context` has the steps).

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** the new hire's week, day by day.

- **Set it up:** a plan for one new starter, or a standard plan for the team.
- **Improve what we have:** there's a plan, but new starters still take too long to get
  going.

## Help with this one

The output is **the new hire's week**: what to read, who to meet and what to do each day,
built from the plan. When the new hire runs it themselves, offer to set up their own
person layer as they go (their role, what they're working on, how they like help), with
`kowalah_update_context` at `scope: "person"`. Only they can set it, and only with their
yes.

## Set it up

The output is an **onboarding plan**. The frame is in `references/outputs.md`.

1. **Start from the role.** What will they own, which processes will they run, and which
   number will they move? Read it from who owns what and the team's processes.
2. **Week one: how we work here.** The organisation and team context, in the order a new
   hire needs it: what we sell and to whom, the number, who's who, the voice and the claims
   we don't make.
3. **The processes they'll run,** one at a time, from Kowalah: the steps, who owns each,
   the KPIs and the current figures. Where the team has adopted a reference map, include
   how the team's version differs.
4. **Who to meet,** from the people and handoffs: their manager, the people they hand work
   to and from, and the owners of the processes they'll run. One line each on why.
5. **First pieces of real work,** small and owned, inside a process they're learning.
6. **What good looks like** by the end of the first weeks, in terms of the processes and
   KPIs they'll own, agreed with the leader.
7. **Add the new hire,** if they're not in Kowalah yet, with `kowalah_save_person`, only
   with a yes. Look first with `kowalah_find_person`. Adding an email doesn't invite them;
   inviting someone to log in is separate.

## Improve what we have

The output is an **onboarding review**: where new starters get stuck, and the two or three
changes that matter most.

1. Ask what the last starters struggled with, and what they had to find out by asking.
2. Check each against what the team has kept. Most "had to ask" moments are gaps in the
   context or an unwritten process.
3. Recommend changes: usually filling a gap in the context, writing down a process, or
   naming an owner. Each with who does it and how they'll know it worked.

## Answer "how do we do this here?"

When the new hire asks about any part of the team's work, answer from what the team has
kept first: the context, then the process and its owner. Name where the answer came from.
If it isn't kept anywhere, say so, point them to the owner, and offer to draft it for the
owner to confirm.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map` and the
  team's `org_unit_id`. Members suggest it to their admin through `raise-idea`.
- **Without a map,** offer to save the onboarding process itself with
  `kowalah_save_process` and `kowalah_save_process_step`, so the next starter gets the same
  plan. Add KPIs with `kowalah_save_process` `kpis`: `baseline_value` now, `target_value`
  once agreed, and `benchmark_value` only with a `benchmark_source`.
- **Gaps the new hire fills** go back through `marketing-team-context` or the process
  skill that owns them, as drafts for the owner to confirm.
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example
  "onboarding", "induction"). Propose changes to an existing process with
  `kowalah_propose_redesign` or `kowalah_propose_process_change`. If nothing fits, offer
  `raise-idea`.

## Real numbers

Onboarding has few numbers of its own. Use the KPIs of the processes the new hire will run,
read from the connected tools that hold them, as the measure of when they're up to speed.
Name the source and date range for each.

## Log what happened

Offer to record what changed, only with a yes: the new hire added with
`kowalah_save_person`, gaps filled in the context, and time saved through `outcomes`.
Without Kowalah, add a dated line to `marketing-team-context.md` and the new hire to its
"Who owns what".

## Principles that hold whatever the version

- Teach how this team works, not marketing in general.
- Start from the role: the processes they'll run and the number they'll move.
- Use what the team has kept, and name where each answer came from.
- A gap in what's kept is a finding. Fill it, don't guess it.
- Meet the people they hand work to, early.
- Real work, small and owned, in the first weeks.
- Agree what good looks like before they start, not after.

## Rules

- **The new hire's person layer is theirs.** Only they set it, and nobody else reads it.
- **Never record a judgement about a person:** what they own, not how good they are.
- **Nothing is sent, and nobody is added to Kowalah, without an explicit yes.**
- **No invented facts** about the team, its processes or its people.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Name the work, not the tool:** how we work here, who owns what, what good looks like.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
