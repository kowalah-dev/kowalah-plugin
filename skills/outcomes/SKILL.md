---
name: outcomes
description: Put your name on a win. Record and report what your team's work with AI has actually delivered, such as hours saved, meetings booked, pipeline won or a faster response, against the goal it counts towards, so you can show it to your CMO. Not for the pipeline review itself (`pipeline-review`). Use for "log that win", "we're saving 5 hours a week on this", "that signal turned into a meeting", "what has AI done for my team", "what has this agent delivered", "how are we tracking against our number", "I need results for my QBR", or checking a claimed result before it goes in a board pack.
---

# Outcomes

An outcome is value that has actually happened, not value an idea is expected to deliver.
This skill records the real thing when someone reports it, and reports what's been
delivered when someone asks.

**It's their win.** Record it with the name of the person who did it, so the credit goes
where it belongs: the team member who built the agent, the leader whose team moved the
number. Credit is why people come back and tell others. When results go up the line,
report them by team, and never report one person's productivity without their agreement.

The reader who matters is whoever has to stand behind the number: the team leader in
their QBR, or the CMO deciding whether to fund more of it. So record it in a way that
survives their questions.

**The best moment to record one is straight after the win,** while the figure and the
story are fresh. Other skills offer it at that point; take it from there.

## Read before you ask

Read the team context (`kowalah_get_context`, or `marketing-team-context.md`). It names
the team's number, usually linked to a goal, and the processes the team runs. Without
Kowalah, this skill can still help write the result up properly, but there's nowhere
shared to keep it: add it, dated, to the context file.

## Recording one

`kowalah_save_outcome` records an outcome. Anyone in the organisation can record one.

**Put it on the work it happened in.** `on` is what the value is on:

- `process_step`: "the enrichment agent saves two hours a day" is on the enrichment step.
  This is the most useful place, because the process then shows what it has delivered.
- `process`, `org_unit` or `idea` when it's wider than one step.
- `organization` only for organisation-wide milestones.
- `deliverable` or `expert_request` for value from a piece of Kowalah's work.

Find the id first: `kowalah_get_process` for steps, `kowalah_get_operating_model_unit` for
the team's processes. Members can only record on a deliverable or expert request they're a
stakeholder on.

**Link it to the number it moved.** Read `kowalah_get_numbers` and set `kpi_id`: the
person's own number or the team's (pipeline created, meetings booked). If a target sits on
that number, read `kowalah_get_goals` and set `goal_id` as well. That's how the result is
tied to what AI contributed to the number. If the number moved (meetings this month,
pipeline to date), also record the new value as a reading with `kowalah_record_reading`,
naming the source ("HubSpot pipeline report").

**Credit the project it came from.** When the win came out of one of their projects (their
top project, usually), set `project_id` from `kowalah_list_projects`, so it shows on the
project too.

**Link what produced it.** If an agent, skill or automation delivered it, set
`ai_asset_id` (from `kowalah_get_ai_estate`), so the team can see which tools earn their
keep.

**Make the figure comparable.** With a number, always set:

- `value_unit`: hours, count, percent or currency;
- `currency` for money, in its own ISO currency (record euros as EUR, not converted);
- `period`: `one_off`, or how often it recurs.

"Saves two hours a day" is `value: 10, value_unit: hours, period: weekly`, with the
working week said in the narrative. With no figure at all, still record it: a milestone
with a good narrative is an outcome.

**Ask how they know, and record it as `basis`:** `estimated` (a judgement), `sampled`
(timed on a few cases) or `measured` (from a system, such as the CRM). Don't upgrade a
guess: "about five hours, I reckon" is `estimated`, however confident they sound. Put a
link to the evidence in `evidence_url` if there is one.

**Write the narrative in their words:** what changed, for whom, and how they know. One
paragraph. `source` is `client` for the team's own work (the default), `kowalah` for
Kowalah's and `joint` for both.

## Claimed and verified

Every outcome starts as a **claim**. Admins and core team can **verify** one (`verify:
true`), in their name: the organisation standing behind the number.

- Changing a verified figure makes it a claim again. Tell them it needs verifying again.
- Only the person who recorded an outcome, or an admin or core team member, can edit or
  remove it. Removing keeps it in history. Give a `reason`.
- Never verify on someone's behalf, and never call a claim verified.

## Reporting what's been delivered

- **One process:** `kowalah_get_process` returns its outcomes, and its steps'.
- **Against the team's number:** `kowalah_get_goals` returns each goal's progress, its
  readings (with `goal_id`) and whether it's behind schedule. Put that beside the outcomes
  linked to it, from the process reads.
- **One tool or agent:** `kowalah_get_ai_estate` with its `id` lists its outcomes.

**Keep apart what should be kept apart:**

- **Verified and claimed.** Lead with verified, then say how much more is claimed.
- **Recurring and one-off.** `recurringPerYear` is recurring value annualised; `oneOff` is
  one-off value. Adding them gives a number that means nothing.
- **Different units.** Hours, pounds and euros are separate lines, never converted or
  summed.
- **`notComparable`.** Count them, say they couldn't be added up, and offer to fill in the
  figure.

**Say the basis.** "About 400 hours a year, mostly estimated" is honest. "400 hours a
year" over a set of guesses isn't. If most of it is estimated, the next step is usually to
measure one step properly, from the CRM if it's connected.

**A missing outcome is a finding, not a zero.** An agent running live with nothing
recorded hasn't been shown to be worthless; nobody has recorded what it does. Ask its
owner.

## What a good report says

1. What's verified, against the team's number, with what produced it.
2. What's claimed on top, and its basis.
3. What should have an outcome and doesn't.
4. The next step: someone to verify, a step to measure, or an owner to ask.

If they belong to more than one organisation, pass `organization_id`.
