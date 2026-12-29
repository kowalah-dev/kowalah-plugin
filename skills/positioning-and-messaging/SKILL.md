---
name: positioning-and-messaging
description: Is everyone saying the same thing about us? Run, improve or set up your positioning and messaging, from the one line that says what you do and for whom to the pillars, proof points, voice and claims you never make, kept in one place the whole team and every skill reads. Not for why deals are lost (`win-loss-and-competitors`) or a customer interview programme (`customer-interviews`). Use for "write our positioning", "build a messaging house", "our website, sales deck and ads all say different things", "what's our tone of voice", "check this copy is on message", "what claims can we make", "a new competitor launched, do we need to change our messaging", or "update our positioning".
---

# Positioning and messaging

For the marketing team leader who hears the company described five different ways: one on
the website, another in the sales deck, a third in the ads. The job is one agreed account
of what the organisation does, for whom, and why it's better than the alternatives, with
the proof behind it and the voice it's said in, kept where everyone can use it.

Positioning drifts because it lives in a slide nobody opens. Here it lives in the
organisation's context, so every other skill drafts from it and checks against it.

This skill is the method: how to run the conversation, what to produce and where the
evidence comes from. **The process itself (its steps, who or what runs each one, its
KPIs, benchmarks and checks) lives in Kowalah:** the team's own version if they
have one, with the reference map behind it, so it stays current. Never write steps, KPIs or benchmarks from memory and present them as
Kowalah's. **The messaging itself lives in the organisation's context**, not in this skill.

## Before you start

**1. Read what's stored.** `kowalah_get_context` with no arguments. The organisation layer
holds `what_we_do`, `customers_and_icp`, `positioning`, `voice`, `claims_we_dont_make` and
`competitors`; the team layer may hold `team_voice` and `icp_focus`. Note what's
**stated**, what's still a **draft**, and what's missing. Play it back before asking
anything.

**2. Check who can change it.** The organisation layer can be changed by admins and core
team only. If the person is a member, they draft here and send the draft to whoever owns
it; don't try the write. A team leader can change their own team's voice.

**3. See what's connected.**

| Kind | Examples | What it gives this process |
|---|---|---|
| CRM | HubSpot, Salesforce | Won and lost reasons, competitors named on deals |
| Call recording | Gong, Chorus | How buyers describe the problem, in their words |
| Website and content | CMS, Google Drive, SharePoint | Live copy to audit |
| Reviews | G2, Capterra | How customers describe you and your competitors |
| Analytics | GA4 | Which pages and messages hold attention |

Say which you'll use and what's missing. Pasted copy and links work too.

**4. Find the process to run from.** In this order:

1. **Their own process.** The team's version comes first, whether they adopted it from a
   reference map or mapped it themselves: it's the one they've agreed. Look for it in the
   `playbooks` section of the team context, then among the processes in their team's unit
   (`kowalah_get_operating_model_unit`). If you can't tell which process is the one for
   this work, ask. Read it with `kowalah_get_process`: its steps, owners, KPIs, baselines
   and targets are what you run from. If the team context doesn't link it yet, offer to
   add the link through `marketing-team-context`.
2. **The reference map:** `kowalah_get_reference_map` with `positioning-and-messaging`. When they have their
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

**If Kowalah isn't connected,** say that connecting keeps the messaging in one place the
whole team and every skill reads, and offer to connect it (`marketing-team-context` has
the steps). Meanwhile, keep it in the Organisation section of `marketing-team-context.md`,
and carry on with the principles at the end of this skill.

## Pick the mode

Start with **Help with this one**: the work in front of them, whenever it's due. Setting
up or improving how the team does it every time is an offer for after a win, unless they
ask for it first. Never show these as a menu to choose from.

- **Help with this one:** check a draft, a deck or a page against the messaging.

- **Set it up:** there's no agreed positioning, or it lives in one person's head.
- **Improve what we have:** it exists, but the copy doesn't match it, or the market has
  moved.

## Help with this one

The output is a **check** on what they bring: a draft, a deck, a page.

1. Read the draft against the stored positioning, voice and claims we don't make.
2. Mark each issue with the line, the rule it breaks and a suggested rewrite.
3. Flag any claim without a source, and any customer named without their approval.
4. Lead with a one-line verdict: on message, nearly, or off.

## Set it up

The output is a **messaging house**: one page the whole team works from. The frame is in
`references/outputs.md`.

1. **Start from the buyer, not the product.** Who are the best customers, what were they
   doing before, and why did they switch? Use won deals, call recordings and reviews where
   they're connected. Their words beat the team's.
2. **Name the alternatives,** including doing nothing and building it themselves. Positioning
   is only meaningful against what the buyer would otherwise choose.
3. **Write the one line:** what it is, for whom, and the difference that matters to them.
   Offer two or three versions; let them choose.
4. **Agree three or so pillars,** each a reason to choose you, with proof points under each.
   **Every proof point needs a source** the team could show a buyer. Never invent a
   customer name, quote or result. A pillar with no proof yet is marked as a gap.
5. **Write the voice rules** as do and don't pairs, with an example of each.
6. **List the claims we don't make:** things that are untrue, unprovable, legally risky or
   that a competitor owns.
7. **Save it** (see "Keep it in Kowalah").

## Improve what we have

The output is a **messaging audit**: where live copy matches the stored positioning, where
it drifts, and the two or three fixes that matter most.

1. **Collect the copy:** the homepage, a product page, the sales deck, recent ads and
   emails. Ask for pastes or links.
2. **Check each piece against the stored messaging:** the one line, the pillars, the voice,
   and the claims we don't make. Quote the lines that drift.
3. **Check the messaging against the market:** new competitors in the CRM or reviews, new
   reasons customers give for buying or leaving. If the market has moved, the fix is the
   messaging, not the copy.
4. **Recommend changes,** each with the page or asset, the owner, and the wording to use.

## Keep it in Kowalah

Offer this after a win, in their words ("keep this as how we run events"), never as a
mapping exercise.

- **They already have their own process:** it's already kept. Changes they agree go back
  into it: owners and how each step is done today with `kowalah_save_process_step`, KPI
  readings with `kowalah_save_process` `kpis`. If they can't edit it, propose the change
  to its owner with `kowalah_propose_process_change`.
- **The messaging:** save with `kowalah_update_context`, `scope: "organization"`, section
  by section (`positioning`, `voice`, `claims_we_dont_make`, `competitors`,
  `customers_and_icp`, `what_we_do`), or `scope: "org_unit"` for `team_voice`. Save as
  `source: "proposed"` (a draft) until the person has confirmed the exact wording, then
  `"stated"`. A draft can't replace a stated section. Give a one-line `reason`: everyone in
  the organisation sees the history. For proof points and pillars, use a custom section
  such as `custom:messaging_pillars`.
- **The process,** with a map: admins and core team adopt it with
  `kowalah_adopt_reference_map`. Without a map, offer to save their process (who drafts,
  who approves, how often it's reviewed) with `kowalah_save_process` and
  `kowalah_save_process_step`, and KPIs with `kowalah_save_process` `kpis` (`baseline_value`
  now, `target_value` once agreed, `benchmark_value` only with a `benchmark_source`).
- **Weak steps:** check the shelf with `kowalah_find_accelerator` (for example "message
  testing", "copy review"). Before a step goes to an agent, agree its check with the owner
  and save it with `kowalah_save_process_step_eval`. If nothing fits, offer
  `raise-idea`.

## Real numbers

Win and loss reasons and competitors on deals come from the CRM; buyer language from call
recordings; how customers describe you from review sites; which messages hold attention
from analytics. Name the source and date range. If nothing measures whether the messaging
lands, say so: that's a finding.

## Log what happened

Offer to record what changed, only with a yes: a reading on the number it moves with
`kowalah_record_reading`, and value delivered through `outcomes`. Without Kowalah, date the
Organisation section of `marketing-team-context.md`.

## Principles that hold whatever the version

- Positioning is chosen against the buyer's real alternatives, including doing nothing.
- The buyer's words beat the team's.
- Every proof point has a source someone could check.
- Fewer pillars, held consistently, beat many.
- Voice is shown with examples, not adjectives.
- The claims you don't make are as important as the ones you do.
- Messaging is reviewed when the market moves, not only once a year.

## Rules

- **Nothing is published, sent or saved without an explicit yes.** Context saves are drafts
  until the exact wording is confirmed.
- **No invented customers, quotes, results or awards.** Name a customer only with their
  approval.
- **No steps, KPIs or benchmarks from memory presented as Kowalah's or as sourced.**
- **Only admins and core team change the organisation layer.** Members draft and send.
- **Never store Kowalah's own labels for a person** in the context.
- **Name the work, not the tool:** positioning, proof, voice.
- **Talk about the work, not the process.** Don't say process, step or map to them
  unless they do.
