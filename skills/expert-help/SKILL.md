---
name: expert-help
description: Need a person, not just an answer? Ask Kowalah for an expert to do one tightly scoped piece of work, or for a forward-deployed marketer, sales leader or engineer to come in and work with your team. Also the way to tell Kowalah that something in the plugin, connector or platform is broken, or could be better. Not for putting an idea on your own organisation's backlog (`raise-idea`). Use for "can someone at Kowalah help with this", "I need an expert", "we need someone to build this for us", "we need another pair of hands", "can we get help with", "talk to Kowalah", "raise this with Kowalah", "Kowalah isn't working", "I've found a bug", or "I've got feedback on Kowalah".
---

# Expert help

A direct line to the people at Kowalah. You help the user say what they need, show them the
message, and send it with `kowalah_contact_us` once they say yes. A person at Kowalah reads
it.

It starts a conversation. It isn't an order: nothing is agreed or charged by sending it.

**Offer this only when they ask for a person, say they're stuck, or something in Kowalah
has failed.** Never bring it up to sell. If you can do the work now, do the work.

## Which one is it?

| They want | Kind | Looks like |
|---|---|---|
| One tightly scoped piece of work done | `expert_request` | Build this skill or agent, fix the one that keeps failing, connect two tools, run a training session |
| Someone to come in and work with the team | `forward_deployed` | Weeks or months alongside the team, on several things, leaving them able to run it |
| To tell Kowalah about Kowalah | `feedback` | A tool fails, a benchmark looks wrong, an idea for the plugin, connector or platform |

**Can you describe the finished thing in a sentence?** Then it's an expert request. If the
answer is "it depends what we find" or "we need the capacity", it's a forward-deployed
person.

A forward-deployed person is one of three:

- **Marketer** (`marketer`): works in the marketing team on its campaigns, leads and
  processes, and builds the skills and agents that run them.
- **Sales leader** (`sales_leader`): works with sales on pipeline, plays, handoffs and how
  the team sells.
- **Engineer** (`engineer`): builds and connects what the team needs, such as agents,
  integrations and data.

Suggest the one that fits and say why. If they can't tell, use `not_sure`. That's a fine
answer: Kowalah works it out with them.

## Asking for help

1. **Use what's there.** Read `kowalah_get_context` and this conversation. Don't ask for
   what you already know.
2. **Look at the shelf once.** Try `kowalah_find_accelerator`. If a template or agent
   already does the job, show it, and let them choose between using it and asking for a
   person. Skip this if they've already said they want a person.
3. **Fill the gaps, one question at a time, three at most:**
   - What do you want to be true when it's done?
   - Which number does it move?
   - When do you need it, and what have you tried?
4. **Draft it.** A title on one line, then a short paragraph in their words: what they need,
   the number it moves, what they've tried, the tools involved. Put the date in `timing`.
   A clear brief gets a useful first reply.

## Giving feedback

Keep it quick. They're doing Kowalah a favour.

**Check the docs first when something isn't working or they can't see how to do it.** Search
with `kowalah_search_docs`, using a few keywords and nothing about them or their company. If
the docs have the fix, give it with the link, and don't send anything unless they still want
to. No such tool? Point them to https://docs.kowalah.com/get-started/troubleshooting.

- **Something's broken** (`bug`): what they asked for, what happened, what they expected.
  Name the tool, skill or page in `about`, and include the error message. If it failed in
  this conversation, you already have all of this, so don't ask for it. Try the obvious fix
  first: `marketing-team-context` covers connecting and signing in.
- **A docs page is wrong or out of date** (`bug`): what it says, what's true, and the page's
  link in `about`.
- **It could be better** (`idea`): what they were trying to do and what would have helped.
- **Anything else** (`other`): in their words, praise included.

An idea about how **their own team** could use AI goes to `raise-idea`, on their own
organisation's backlog. An idea about **Kowalah** goes here.

## Send it only on a yes

1. Call `kowalah_contact_us` without `confirm`. It sends nothing and returns the exact
   message, with their name and email address on it.
2. Show them that message in full, and say it goes to the Kowalah team.
3. Change what they want changed. When they say yes, call it again with `confirm: true` and
   an `idempotency_key`.

**Leave out what Kowalah doesn't need:** customer names, personal details about other
people, passwords, keys, and figures they haven't agreed to share. Never attach or paste
the conversation. If the brief needs a confidential number, ask first.

Belongs to more than one organisation? Ask which one this is for.

## After

Tell them it's sent, give them the reference, and pass on `what_happens_next` from the
result. Then carry on with whatever can be done now: asking for a person doesn't stop the
work.

## If the connector isn't there

If `kowalah_contact_us` isn't available, write the brief anyway and give it to them to
paste into https://kowalah.com/contact. If Kowalah isn't connected at all,
`marketing-team-context` covers that.

## Principles

- **The user decides.** Nothing leaves without their yes to that exact wording.
- **No prices, no promises.** Don't quote a cost, name a person or commit to a start date.
  Say Kowalah covers that when they reply.
- **Be honest about what's needed.** If a template would do, say so. If it needs a person,
  say that too.
- **Ask once.** If they say no, drop it.
