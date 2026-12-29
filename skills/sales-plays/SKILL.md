---
name: sales-plays
description: How do we get sales to actually use what marketing makes? Run, improve or set up small sales plays, each for a specific buyer and seller situation, delivered where sellers already work, with bite-sized assets, and measured by what sellers do differently rather than by downloads. Not for battlecards (`win-loss-and-competitors`) or tools buyers use themselves (`buyer-enablement-tools`). Use for "sales never uses our content", "build a play for this", "what should sellers say to a CFO", "enable sales on the launch", "turn this battlecard into something they'll use", "which plays are working", or "set up how we enable sales".
---

# Sales plays

For the marketing team leader whose content, decks and battlecards sit in a folder sales
never opens. The job is many small plays, each for one buyer and one seller situation
("a finance lead asks about cost at the second meeting"), each with just enough to act on,
delivered where sellers already work, and judged by whether sellers do the thing.

Big enablement days fade within a week. Small plays that turn up at the right moment get
used.

This skill is the method: how to run the conversation, what to produce and where the
numbers come from. **The process itself (its steps, who or what runs each one, its KPIs,
benchmarks and checks) lives in Kowalah:** the team's own version if they have one, with
the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks
from memory and present them as Kowalah's.

## Before you start

**1. Read the team context.** `kowalah_get_context`, or `marketing-team-context.md`. You
need what they sell, the ICP tiers and buyer roles, positioning, voice and claims we don't
make, competitors, and the handoff to sales. Ask only for what's missing.

**2. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce, Pipedrive | Deal stages, where deals stall, who sellers are talking to |
| Call recording | Gong, Chorus | What buyers ask, and whether sellers use the play |
| Content and enablement tools | Google Drive, SharePoint, Highspot, Seismic | Where assets live, and whether they're used |
| Chat | Slack, Teams | Where plays can reach sellers in the flow of work |

Say which you'll use and what's missing. Read from their tools; never copy their CRM data
into Kowalah.

**3. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `sales-plays`. When they have
   their own process, use the map only to compare: where theirs differs, benchmarks their
   KPIs don't have, and anything the map has added since they set theirs up. Theirs wins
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

**If Kowalah isn't connected,** say that connecting keeps the plays process, its owners
and KPIs in one place for marketing and sales, and offer to connect it
(`marketing-team-context` has the steps). Carry on with the principles at the end of this
skill.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** build or refresh the plays sellers need now.

- **Set it up:** enablement is a folder and an occasional training session.
- **Improve what we have:** there are plays, but sellers don't use them, or nobody knows
  whether they do.

## Help with this one

The output is **this week's plays**: new or refreshed plays, ready for a seller to check.

1. Pick the situations that matter now: a launch (`product-launch`), a competitor push
   (`win-loss-and-competitors`), a stalled stage in the pipeline.
2. Draft each play in the team's voice, within the claims they make and the ones they
   don't.
3. Ask a seller to check it before it goes out. Nothing is posted to sellers without a yes.

## Set it up

The output is a **plays standard**: how plays are chosen, built, delivered and measured.
The frame is in `references/outputs.md`.

1. **Find the moments that matter** with sales: where deals stall, the questions buyers
   ask, the objections that lose deals. Call recordings and lost-deal reasons are the best
   source; `win-loss-and-competitors` feeds this.
2. **Agree the play format:** one buyer, one situation, what to say, one or two assets,
   and what to do next. Small enough to read in a couple of minutes.
3. **Agree where plays live:** in the tools sellers already open, not a separate portal.
4. **Agree the owners:** who in marketing writes plays, who in sales checks them before
   they go out, and who retires stale ones.
5. **Agree how a play is judged:** what a seller would do differently, and how you'd see
   it (in the CRM, in calls, in deal progress), not how often it's opened.

## Improve what we have

The output is a **plays review**: which plays are used and change behaviour, which aren't,
and the two or three changes that matter most.

1. **List the plays and assets** they have, and when each was last updated.
2. **Check use and effect** where the tools allow: are sellers using the play in calls or
   deals, and do those deals move better?
3. **Ask sellers** which plays help and what they wish they had. Their answers beat any
   download count.
4. **Retire what isn't used.** A smaller set people trust beats a big library.
5. **Recommend changes,** each with an owner and how they'll know.

## Build a play

When someone asks for one play: name the buyer and the situation, write what the seller
says (a few lines, in plain words), choose one or two assets (`content-production` or
`buyer-enablement-tools` may have them), and say what the seller does next. Every claim
needs a source. Make it short enough to read before a call.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **With a map,** admins and core team adopt it with `kowalah_adopt_reference_map` and the
  team's `org_unit_id`. Members suggest it through `raise-idea`.
- **Without a map,** offer to save their process with `kowalah_save_process` and
  `kowalah_save_process_step`: each step with its owner and how it's done today. Add KPIs
  with `kowalah_save_process` `kpis`: `baseline_value` now, `target_value` once agreed, and
  `benchmark_value` only with a `benchmark_source`.
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "call
  insights", "battlecard"). Before a step goes to an agent, agree its check with the owner
  and save it with `kowalah_save_process_step_eval`. If nothing fits, offer
  `raise-idea`.

## Real numbers

Use comes from call recording and enablement tools; effect comes from the CRM (stage
progression and win rates for deals where the play was used). Name the source and date
range. Opens and downloads are context, never the measure. If behaviour can't be seen in
any connected tool, say so and ask sellers.

## Log what happened

Offer to record what changed, only with a yes: a reading on the number the work moves with
`kowalah_record_reading` (a KPI on the process or the team's number; a target on it moves
too), and value delivered through `outcomes`. Without Kowalah, add a dated line to
`marketing-team-context.md`.

## Principles that hold whatever the version

- One play, one buyer, one situation.
- Plays come from what buyers actually ask and where deals actually stall.
- Plays turn up where sellers already work.
- Sellers check a play before it goes out.
- Measure what sellers do, not what they open.
- Retire stale plays; a small trusted set beats a big library.

## Rules

- **Nothing is posted to sellers or written to their tools without an explicit yes.**
- **No invented facts** about customers, results or competitors. Every claim has a source.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Name the work, not the tool:** plays, situations, behaviour.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
