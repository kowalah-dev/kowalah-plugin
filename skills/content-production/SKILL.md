---
name: content-production
description: How do we get more good content out without it all going through me? Set up, improve or run how your team takes content from brief to draft, review, approval, publishing, reuse and measurement, with owners, approval gates and reviewer response times. Use for "everything waits for my sign-off", "set up our content process", "write the brief for this piece", "review this draft against our voice", "turn this webinar into three pieces", "our content calendar keeps slipping", "who approves what", or "which content actually helps pipeline".
---

# Content production

For the marketing team leader who has become the bottleneck: every piece waits for their
review, deadlines slip, and good ideas never ship. The job is a process the team runs
without them in every step: clear briefs, drafts in the team's voice, reviewers who know
what they're checking and how fast, and content that gets reused and measured.

Most content slips in review, not in writing. Drafts wait for people who don't know they're
the reviewer, or who review everything because nobody said what they were checking for.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah's reference map** when there is one, so it stays
current. Never write steps, KPIs or benchmarks from memory and present them as Kowalah's.

Craft depth, such as search optimisation or copywriting technique, is outside this skill.
It drafts in the team's voice and leaves deeper craft to the team.

## Before you start

**1. Read the reference process.** Call `kowalah_get_reference_map` with
`content-production`.

- **If it returns,** use it as it returns it: `why_it_matters` opens the conversation,
  `steps` and `transitions` are the process, each step's `recommended_disposition`,
  `redesign_pattern` and `escalation_trigger` say how AI takes it and when a person
  decides, and its `kpis` and `checks` are what to measure and what good looks like. Say
  which version you're using.
- **If there's no published map,** say plainly that Kowalah has no reference process for
  this yet. Build the process with them, from how they work today and good practice, and
  label it as theirs, not a Kowalah reference. Quote no benchmark you can't source.
- **If Kowalah isn't connected,** say that connecting keeps the team's process, owners and
  voice in one place, and offer to connect it (`marketing-team-context` has the steps).
  Carry on with the principles at the end of this skill.

**2. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need the ICP, `positioning`, `voice` and `team_voice`, `claims_we_dont_make`, the team's
number, and who owns content. Every draft uses the voice and respects the claims list. If
positioning or voice is missing, offer `positioning-and-messaging` first, or ask for two
or three pieces they're proud of and work from those.

**3. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| Docs and files | Google Drive, SharePoint, Notion | Briefs, drafts, past pieces |
| Project tools | Asana, Monday, Jira, Trello | The calendar, owners, due dates, where pieces wait |
| CMS | WordPress, Webflow, HubSpot | What's published and when |
| Analytics | GA4 | Views, engagement and conversions by piece |
| CRM and marketing automation | HubSpot, Salesforce, Marketo | Which content touched pipeline |

Say which you'll use and what's missing.

**4. Check for their own version.** Look in the team's unit
(`kowalah_get_operating_model_unit`) for a content process, and read it with
`kowalah_get_process`. Where theirs and the reference differ, theirs comes first.

## Pick the mode

- **Set it up:** there's no agreed process, or everything routes through the leader.
- **Improve what we have:** it exists, but pieces slip, quality varies or nothing gets
  reused.
- **Run it this week:** work the pieces in flight.

## Set it up

The output is a **content workflow**: one page saying how a piece goes from idea to
measured. The frame is in `references/outputs.md`.

1. **Walk the stages with them:** idea, brief, draft, review, approval, publish, reuse,
   measure. For each, agree who owns it and how it's done (a person, AI drafting with a
   person editing, or automated).
2. **Split review by what's being checked.** Facts and product accuracy, voice and
   messaging, legal or compliance, final sign-off. Each has a named reviewer, what they
   check and what they don't, and how fast they respond.
3. **Decide what needs the leader.** Usually only certain kinds of piece. Everything else
   is approved by the owner once the checks are passed.
4. **Agree the brief:** every piece starts from one, so drafts don't get rewritten.
5. **Plan reuse at the brief,** not after publishing.
6. **Agree what's measured,** and how content is linked to pipeline in the CRM.

## Improve what we have

The output is a **content review**: where pieces wait, why, and the two or three changes
that matter most.

1. **Trace recent pieces** from brief to publish. Where did each wait, and for whom?
2. **Look at review rounds:** pieces that went back more than once usually had a weak brief
   or a reviewer checking the wrong thing.
3. **Check reuse:** how many pieces became more than one asset?
4. **Read the numbers** (below) and say which can't be read.
5. **Recommend changes,** each with the stage, the owner, the KPI it should move and how
   they'll know.

## Run it this week

The output is **this week's content list**: every piece in flight, its stage, who it's
waiting on, and what's late.

1. Pull pieces from the project tool, or ask for the list.
2. For each, name the next action and who owns it.
3. Draft nudges to late reviewers. Never send without a yes.

## Write the brief

From the topic and the context: who it's for, the one thing they should take away, which
pillar it supports, the proof points to use (with sources), the call to action, the
format and length, the owner, the reviewers and the dates. One page.

## Review this draft against our voice

Read the draft against the stored voice, positioning and claims we don't make. Mark each
issue with the line, the rule and a suggested rewrite. Flag any claim without a source and
any customer named without approval. Lead with a one-line verdict.

## Turn this into more pieces

From one source piece (a webinar, a report, a long article), propose the pieces it could
become, for which channel and audience, each with its angle. Draft them in the team's
voice. Each draft goes through the same review as any other piece.

## Keep it in Kowalah

- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map` and the
  team's `org_unit_id`, then capture how each step is done today with
  `kowalah_save_process_step` (`current_disposition`). Members suggest it to their admin
  through `raise-opportunity`.
- **Without a map,** offer to save their process with `kowalah_save_process` and
  `kowalah_save_process_step`: each stage with its owner and how it's done today. Add KPIs
  with `kowalah_save_process` `kpis`: `baseline_value` now, `target_value` once agreed, and
  `benchmark_value` only with a `benchmark_source`.
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "content
  brief", "voice review", "repurposing"). Before a step goes to an agent, agree its check
  with the owner and save it with `kowalah_save_process_step_eval`. Propose changes to an
  existing process with `kowalah_propose_redesign` or `kowalah_propose_process_change`. If
  nothing fits, offer `raise-opportunity`.

## Real numbers

Time in each stage and where pieces wait come from the project tool; publish dates from
the CMS; views and engagement from analytics; influence on pipeline from the CRM or
marketing automation. Name the source and date range. A number that can't be read is a
finding, not a zero.

## Log what happened

Offer to record what changed, only with a yes: a KPI reading with `kowalah_save_process`
`kpis` (`current_value`), progress on the team's goal with `kowalah_record_goal_reading`,
and time saved or output gained through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`.

## Principles that hold whatever the version

- Every piece starts from a brief.
- Each reviewer knows what they check, what they don't, and how fast to respond.
- The leader approves by exception, not by default.
- AI drafts; a person approves before anything is published.
- Reuse is planned at the brief.
- Every claim has a source, and customers are named only with approval.
- Content is measured against pipeline, not only views.

## Rules

- **Nothing is published, sent or written to their tools without an explicit yes.**
- **No invented facts, quotes or customer results.**
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Say before anything costs credits or spend** in their other tools.
- **Name the work, not the tool:** briefs, review, approval, reuse.
