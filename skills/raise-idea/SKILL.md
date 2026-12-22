---
name: raise-idea
description: Raise an idea for where AI could help your team, properly. Check what already exists, say what it would move, score it, and put it on your organisation's backlog for triage. Not for testing a growth idea yourself (`growth-experiments`), or for asking Kowalah for a person or sending it feedback (`expert-help`). Use for "I've got an idea", "we should look into", "put this on our backlog", "log this for later", or when a process review turns up a gap someone wants to act on.
---

# Raise an idea

`kowalah_create_idea` is the single way onto the organisation's backlog for anything a
team might want help with: a quick question, a piece of work, a new agent, a project to scope. **They don't
need to decide in advance which it is.** They describe what they're trying to do. Anyone in
the organisation can raise one.

**The organisation triages its own backlog.** Its admins and core team review what's
raised, shortlist and score it, and decide where each idea goes: the team itself, a
partner, or Kowalah. Kowalah is one place an idea can go, not the gate.

**It doesn't send Kowalah a message.** If they want a person at Kowalah now, or have
feedback on Kowalah itself, use `expert-help`.

This skill is the four things to do before raising it. Skipping them is how thin ideas
that nobody can score end up on the backlog.

## Read before you ask

Read the team context (`kowalah_get_context`, or `marketing-team-context.md`): the team's
number, who owns what, its tools and processes. If the idea is about a process the team
has in Kowalah, read it with `kowalah_get_process`. Ask only for what isn't there.

## 1. Check what already exists

`kowalah_find_accelerator` before anything else. The shelf holds proven skills, plugins,
prompts, guides and templates: the organisation's own and Kowalah's, each tagged
`organization` or `kowalah`. Each result says how to get it for their assistant, how to
use it, and links to its page in the Kowalah app. For a step of a mapped process, pass its
`process_step_id`. A result with `access: "preview"` is one their plan shows only in
outline: say what it does and pass on the note, rather than guess at its contents.

Also read the list from `kowalah_find_reference_map` and judge whether a published map
covers this work: if one does, the right move may be to set it up rather than raise an
idea (for inbound, that's `inbound-response`).

**If something fits, the right outcome is them using it today**, not an idea raised for
something that exists. Offer it, and carry on only if it doesn't fit.

Search the problem, not the solution: "event follow-up" and "lead routing", not "an AI to
handle our webinar leads".

## 2. Make the description real

A one-line idea is slow to triage and easy to park. If the first message is thin, ask:

- What changes for the team if this works?
- What would good look like?
- What should the reviewer know that isn't obvious: tools, constraints, who's involved,
  what's been tried?

Write it as a paragraph or more, keeping their words for the goal.

## 3. Say what it would move

Name the team goal it counts towards and roughly by how much. Read `kowalah_get_goals`;
the team's number is usually there or linked from the context. "Speeds up first reply to
inbound from hours to minutes, towards the Q1 meetings target" is something a reviewer can
weigh.

If the organisation has an AI vision (`kowalah_get_vision`), also name the principle it
serves, applying both halves of it (the assertion and its counter-clause, "not a good
idea in search of one"). If it serves none, say so before raising it: that's a signal,
not a blocker. If the vision is more than a year old, say that too. Skip this when there's
no vision.

## 4. Score it

ICE: impact, confidence and ease, each 1 to 10, with a short reason for each. Optional in
the tool, expected in practice: unscored ideas are slower to triage. Skip it only if they
decline.

For impact, use the slot that fits, as a number the business recognises:

- **business:** "£400k more pipeline a quarter from inbound";
- **productivity:** "15 hours a week back for the two SDRs";
- **adoption:** "every inbound lead answered by the agent within five minutes".

The total is worked out by the server. Don't invent the numbers; ask. "What would this be
worth if it worked?" is a question a team leader can usually answer.

## Before you call the tool

- **Which organisation?** If they belong to more than one, ask. `kowalah_get_update` with
  no query lists them.
- **Answering a discovery?** Check `pending_discoveries` in the `kowalah_get_update` home
  view. If it is, pass its `discovery_id`, and anchor the impact to the discovery's
  `business_value_context`.
- **About a process they can't edit?** Use `kowalah_propose_process_change` instead: it
  files the idea against the process, optionally one step, for its owner.
- **Useful extras:** `department` ("Marketing"), `source_note` ("from Monday's pipeline
  review"), `requested_project_id`.
- **`requested_target_type`** (`deliverable` or `expert_request`) only if they have a
  strong view on the kind of help. Leave it out if they're unsure; a wrong guess pre-empts
  the triage.

## After

Give them the idea number (IDEA-0012; older ones may show OPP-) and say who looks at it next: their organisation's admins
and core team. `kowalah_get_update` with that number shows its status later. The response
also lists their recent ideas; show them if there are several in flight.
