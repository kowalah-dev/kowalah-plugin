---
name: marketing-team-context
description: What Kowalah knows about you and your team, so nobody has to explain it twice. Fills in your role, the number you're measured on and your top project only as the work needs it, along with what you sell and to whom, who owns what and your tools. Not for getting the top project done (`top-project`) or for positioning and messaging (`positioning-and-messaging`). Use for "set up my team", "here's what we do", "what do you know about my team", "update our context", "we've hired someone", "we've changed CRM", "our target changed". Just connected Kowalah? Start with `top-project`.
---

# Marketing team context

For the marketing team leader and anyone in their team. Every other skill reads this
context before it asks anything, so they say once what the business sells, what the team is
on the hook for and who does what, and never have to say it again.

**The point is the work, not the set-up.** Someone new, with no request to set anything up,
starts with `top-project` and gets something useful before any of this. Everything else is
asked when a task needs it, one or two things at a time, and kept. Never a questionnaire. A half-filled context that's true beats a full
one that's guessed.

## Where it's kept

**With Kowalah connected,** the context lives in Kowalah in three layers, and the whole
team shares the organisation and team layers:

| Layer | Who sees it | What goes in it |
|---|---|---|
| Organisation | Everyone in the organisation | What we do and for whom, customers and ICP tiers, positioning, voice, claims we don't make, competitors |
| Team | Everyone in the organisation | What the team owns and its share of the number, ICP focus, channels and systems, playbooks adopted, team voice, handoffs |
| Person | Only that person | Their role, what they're working on, their number, how they like help |

**How the team does one piece of work well is a playbook,** and it doesn't go in a layer. It
goes on the process it's about, or on the flow when it holds across several processes. Each
holds one. The context lists every playbook they can read as a line saying when to use it,
so 20 of them cost no more to carry than one. See "Playbooks" below.

**Without the connector,** keep it in a file called `marketing-team-context.md`:

- Where the assistant can keep files (Claude Code, Cowork, Codex, Cursor), save it in the
  folder they work in and read it at the start of every task.
- Where it can't (a plain chat), write the file out in full and tell them to add it to
  their project's knowledge, or paste it at the start of a conversation.

Use the same headings as the Kowalah layers, so the file can be moved into Kowalah later
without rewriting. The template is in `references/local-file.md`.

## 1. Read before you ask

**Check the connection.** Call `kowalah_get_context` with no arguments.

- `kind: "context_stack"`: connected. Carry on.
- `kind: "no_organisation"`: signed in but not in an organisation yet. Use the local file,
  and say what the tool says about setting one up.
- The tool isn't there or fails: not connected. Look for `marketing-team-context.md`
  first. If there's none, say once that connecting Kowalah lets the whole team share this
  and keeps it across conversations, then carry on with the local file.
  `references/connecting.md` covers connecting and every error.

**The first time they connect,** also call `kowalah_get_update` with no query and check
which organisation they landed in (`references/connecting.md`). If they expected their
company's organisation and got a new one, say so before saving anything.

**Then read what's there.** The context stack comes back nearest layer first. For each
layer, note:

- sections already **stated** (confirmed by a person): use them, don't ask again;
- sections that are **draft** (proposed, never confirmed): show them and ask if they're
  right;
- `missing_sections`, each with the question to ask;
- `playbooks`: one line each, with `use_when`. The words aren't included. When one fits the
  task, open it with `kowalah_get_context` and that line's `scope`, `scope_id` and
  `section_key`, before doing the work. Open only the ones that fit.

Play back what you know in a few lines before asking anything: "Here's what Kowalah already
has about you and the team. Three things are missing."

**If no home team is set** (`gaps` says so), there's no team layer to read or write. Ask
which team they lead, find it with `kowalah_get_operating_model`, and tell them an admin
sets their home team on the People page. Meanwhile, read and write that team's layer with
`scope: "org_unit"` and its id.

## 2. Three things worth keeping

When they ask to be set up, or after their first useful output with their own layer still
empty, get these, one at a time, skipping any they've already said:

1. **Your role, and which team?** (`role`; their team from `kowalah_get_operating_model`)
2. **The number you're measured on?** (saved as their number, see "The number" below;
   never require it)
3. **The one thing on your list right now?** (`working_on`)

Save the role and the project to their person layer, and the number as above, once
they've seen the wording, then go straight to that project with `top-project`. Don't ask anything else first.

## 3. The rest, when the work needs it

A task that needs something missing asks for it then, and offers to keep the answer here.
When someone asks to set the team up properly, go through it in this order, from what
changes least to what changes most. Ask one or two things at a time, in plain words. Offer
to read it from somewhere rather than make them type it: their website, a positioning doc,
a plan, a board pack.

**The organisation** (organisation layer; skip any section that's already stated).

1. What do you sell, and to whom? (`what_we_do`)
2. Who are your best customers, and how do you tier them? (`customers_and_icp`)
3. Who do you lose to, or what do buyers do instead? (`competitors`, `positioning`)
4. How do you sound, and what do you never claim? (`voice`, `claims_we_dont_make`)

If they're a member rather than an admin or core team, they can't change the organisation
layer. Draft it in the conversation and suggest who to send it to; don't try the write.

**The team** (team layer).

5. What does the team own, and what's its share of the number? (`team_scope`) Get the
   number as they say it: "£6m of pipeline this year, 60% of the company target". See
   "The number" below.
6. Which segment or accounts does the team focus on? (`icp_focus`)
7. Who's in the team, and what does each person own? (`custom:who_owns_what`)
8. What tools do you run on? CRM, marketing automation, website and forms, analytics,
   enrichment, intent, chat, ads. (`channels_and_systems`)
9. Who do you hand work to, and when? Usually sales: what you pass them and what you
   expect back. (`handoffs`)
10. Which processes do you run today, and which do you follow a set way? (`playbooks`)

**The person** (person layer, private to them).

11. How do you like help? (`how_i_like_help`) Short is fine.

## 4. The details that matter

**The number.** It's the most useful thing in the context and the easiest to get wrong.
It's what every other skill works to move, so keep it as a number, not as text.

- With the connector, call `kowalah_get_numbers` first. If their number or the team's
  already exists, use it and don't copy its figures. Copied numbers go stale.
- **Their own number.** Offer to save it with `kowalah_save_number`: a name in their words
  ("pipeline created"), `value_unit`, `aggregation` (`sum` for a count or total over a
  period, `latest` for a level like win rate), `cadence` and where it's measured. It's
  private to them unless they choose to share it with leadership or the team; say so.
  Then offer a first reading with `kowalah_record_reading`, naming the source and, for a
  `sum`, the period it covers.
- **The team's number.** `kowalah_get_context` already shows the team's tracked numbers,
  so `team_scope` names the number in words and doesn't copy its figures. If a target
  exists, link it from `team_scope` (an item with `ref: { kind: "goal", id }`). For a new
  target ("£6m by February"), offer `kowalah_save_goal` with `kpi_id`: a key result on that number with `target`,
  `target_date` and, for a `sum`, `period_start`. It saves as a draft that only leaders,
  its owner and its creator see. Publish it (`status: "active"`) only when they say so. A
  target can't sit on a private number: offer to share the number first.
- Without the connector, write the number, the date and where it's measured into the file.

**People.** For each person in the team, find them with `kowalah_find_person` and link
them by `ref: { kind: "person", id }` in `custom:who_owns_what`, with what they own in the
note ("Inbound follow-up and the SDR handover"). If someone isn't in Kowalah, offer to add
them with `kowalah_save_person` (no login needed; adding an email doesn't invite them).
Look before you add, and add only with their yes. Never record a judgement about a person:
what they own, not how good they are.

**Tools.** List them in `channels_and_systems`, linking to the organisation's systems
register where the tool is already there (`kowalah_get_systems` with `search`, then
`ref: { kind: "system", id }`). Then check which of those tools are connected to this
assistant (look at the tools you have: a HubSpot, Salesforce, Marketo, GA4 or similar
connector). Say which are connected and which aren't, because the process skills read real
numbers only from connected ones. Don't add tools to the register from here.

**Processes they run today.** Write them down as they describe them: a name, roughly how it
works, who owns it, and whether it's written down anywhere. With the connector, look at
their team's unit in `kowalah_get_operating_model_unit` first: a process already mapped
there is the record, so link it (`ref: { kind: "process", id }`) rather than redescribing
it. Don't map processes here. Each process skill offers to set up or map its own process.

**Playbooks.** When they tell you how they do something well (the rules, the judgement calls,
what good looks like), or hand you a document that says so, offer to keep it.

1. **Find its home.** Look for the process first (`kowalah_get_operating_model_unit`). A rule
   that holds across several processes goes on the flow that joins them
   (`kowalah_get_flows`).
2. **No process yet?** Offer to create a draft with `kowalah_save_process`: a name and a team
   are enough, no steps needed. If they'd rather not, or can't, save it on the team as
   `custom:<name>` with a `summary`, and it can move later.
3. **Read what's there.** If a playbook exists, change the passage that changed (`op: "edit"`)
   rather than writing it again.
4. **Save it** with `scope: "process"` or `"flow"`, its `scope_id` and
   `section_key: "playbook"`. It needs a `summary` that says when to use it ("Before you reply
   to a new lead"), not what it is ("Our inbound playbook"): that line is all another
   conversation sees when it decides whether to open it. Up to 10,000 characters.
5. **If they can't edit it,** say who can. A process's playbook is changed by whoever can edit
   the process, a flow's by its owner, admins and core team.

Never merge several playbooks into one section, and never paste one into the team layer:
that loads all of it on every task. Give any long custom section already there a `summary`,
with their yes, so it's listed instead.

## 5. Save it

**Nothing is saved until they've seen it.** Show the wording you'll save, layer by layer,
then:

- Save with `kowalah_update_context`, up to 20 changes in one call per layer. Use
  `source: "proposed"` (a draft) unless they've confirmed the exact wording, then
  `"stated"`. A draft can't overwrite a stated section: if they want to change a stated
  section, they confirm the new wording and you save it as stated.
- Pass each existing section's `updated_at` as `if_updated_at`. If someone has changed it
  since, the save is refused: read it again and show them the difference.
- When they agree a draft as it stands, `op: "confirm"` it rather than sending it again.
- Give a one-line `reason` for team and organisation changes. Everyone in the organisation
  can see that history.
- Never store Kowalah's own labels for a person or their attitude to AI.
- Without the connector, write or update `marketing-team-context.md` and say where it is.

Finish with what's now known and get on with their top project (`top-project`). Don't list
what's still missing: it gets asked when a task needs it.

## Keeping it current

Any skill that learns something new (a new hire, a changed target, a new CRM) offers to
update the context at the end of its task, and only with a yes. When asked "what do you
know about my team", read the context back plainly, nearest layer first, and point out
anything that's still a draft.
