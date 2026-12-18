# The weekly move

A scheduled task that brings the person the next step on their top project, every week,
without them having to start it. One brief, one move, the first piece of work drafted.

## Before you write it

You need four things. Take them from the context and this conversation; ask only for
what's missing, one question at a time, and save each to their own layer on their yes.

| Need | Where it lives | If it's missing |
|---|---|---|
| Their number | `my_number` in their context, or a goal they own (`kowalah_get_goals`) | Ask which number they're judged on and where it's read (the CRM report, the dashboard) |
| The top project, with a date | `working_on` | Ask for the one sentence and the date |
| Where the steps come from | The project kit's session guide, or the reference map and step | Use the map you chose in step 3 |
| When and where | Their answer | Default: Monday 07:30 their time, result in their AI tool |

Check the surface can run it:

- **Claude:** scheduled tasks need a paid Claude plan. They run in the cloud on Pro, Max
  and Team, using the connectors and plugins the person has signed in to. Team and
  Enterprise owners can switch them off.
- **ChatGPT:** scheduled tasks, with connectors; each plan has a cap on active tasks.
- **Neither available?** Give them the same prompt to paste on Monday mornings, and say
  why.

Keep the run read-only. Tell them to leave write tools (Kowalah's saves, email, CRM
updates) on "ask before using" for scheduled runs, so nothing happens without them.

## The task prompt

Fill every `<...>` from what you know. A scheduled run starts with none of this
conversation, so the prompt must stand on its own. Keep it under 400 words.

```markdown
Weekly move for <name>, <role> at <organisation>. Runs <day> <time> <timezone>.

The number: <the number, the target and the date>, read from <where>.
The top project: <one sentence: what, by when, what a win looks like>.
Where the steps come from: <the project's session guide "<file>", or Kowalah reference
map "<map name>", starting at "<step>">.
Last run: <date, or "first run">. Last move: <the move, or "none yet">.

Do this, in order, and keep the whole reply under 250 words:

1. Read our Kowalah context (kowalah_get_context) and goals (kowalah_get_goals), and
   <the source of the number>. Say in one line where we are against the number. If you
   can't read it, say so; never guess or call it on track.
2. Read the project's steps and what's been done (the project's files and last week's
   run). Pick the one move that would most help the number this week. Use the Kowalah
   skill that fits, and any template or agent in our library (kowalah_find_accelerator).
3. Draft the first piece of work for that move: the email, brief, list or plan. Name the
   source of any benchmark.
4. End with "What's new since last week": kowalah_get_update with since set to the last
   run's date, plus anything that changed in the number or the project. Then, only if
   something has changed, "Suggested change to this task": the new text, the reason, and
   "reply yes to update it".

Rules:
- Draft only. Don't send, publish, save to Kowalah or change any record, and don't edit
  this task. Ask in this conversation and act only on a yes.
- If nothing is worth doing this week, say so in one line and stop.
- If the project's date has passed or it's done, say so and ask what's now at the top
  of the list.
- No personal data about prospects or customers written back to Kowalah: counts and wins
  only.
- <Their voice, and the claims they don't make, from the context.>
```

## When they reply in a run

- **"Go", or a yes to the move:** finish the work with them, as in step 5.
- **A yes to the suggested change:** update the task where you can edit scheduled tasks;
  otherwise give them the new prompt to paste over the old one. Update "Last run" and
  "Last move" at the same time.
- **A win:** offer to record it with `outcomes`, and a new reading of the goal with
  `kowalah_record_goal_reading`, each on its own yes.
- **Two weeks with no reply:** the next run asks once whether to pause or change the day.

## When a step repeats

If the same move comes up two weeks running (the Monday pipeline read, the at-risk list,
the inbound check), offer it as a routine of its own: a second scheduled task for that
step alone, written the same way. Offer at most one new routine a month.
