# This week

End with three outcomes for the week and the moves that deliver them.

## Steps

1. **Refresh the weekly numbers.** For each active key result read weekly or monthly,
   follow `measuredBy` into the connected tool. Show each figure with its source and
   date, and offer to record new readings with `kowalah_record_reading`.
2. **Look back at last week.** What moved, what stalled, and whether last week's outcomes
   were met (the top project's latest update has them, if they were posted). Say where
   the evidence is missing.
3. **Find what slipped.** Key results behind pace (started, and `behindSchedule: true`),
   readings overdue, milestones due or missed (`kowalah_get_update` with the project id).
   `behindSchedule: null` goes under "can't say yet".
4. **Ground the moves.** For the key results that matter this week, find the project
   that should move them, the process behind it (`kowalah_get_process`) or the reference
   map, and the specific items in connected tools: deals stuck in one stage, contacts with
   no follow-up, meetings booked against target.
5. **Propose three outcomes.** Each is a result by Friday, not a task list, with:
   - the key result it moves: figure, target and pace;
   - the evidence that makes it matter this week;
   - one or two moves, each with an owner and a day.
6. **Offer to start the first piece of work:** a target list, follow-up drafts, a deal
   review or a meeting brief.

## Reply

Lead with the three outcomes. The numbers and the look back go underneath, short.

## Keep it

Offer, each only with a yes:

- **Post the three outcomes as an update on their top project**
  (`kowalah_post_project_update`), so the team sees them and tomorrow's "what should I do
  today?" starts from them. Works on every plan.
- **On Business and above,** move a milestone they've finished (`kowalah_save_milestone`)
  or the project's progress (`kowalah_update_project_progress`, owner only).
- **A Monday check-in,** once: refresh the numbers, review last week's outcomes, propose
  the next three. It reads and drafts, and never sends.
