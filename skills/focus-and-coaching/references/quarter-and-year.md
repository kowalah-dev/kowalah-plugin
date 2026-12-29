# The quarter or the year

Set or review the goals. Work in stages, and confirm each before moving on. This sets the
scoreboard. The budget, channels and headcount that get there are `marketing-plan`.

## Stages

1. **Direction.** `kowalah_get_vision` for what the organisation is aiming at, and the
   annual goals a quarter should serve. For a year, read the organisation layer of the
   context too.
2. **Review the period ending.** For each key result: baseline, end reading, target, met
   or not, and why. Refresh end-of-period readings and offer to record them. For a year,
   include achieved and retired goals, and `kowalah_get_numbers` for the numbers' history.
   Note which projects finished and which outcomes were recorded. Say what was never
   measured.
3. **Draft three to five objectives and their key results.** Build on the review. Each key
   result needs:
   - a number it's a target on, with a baseline and a target in one unit;
   - a start date (`periodStart`) and a target date;
   - an owner;
   - a `measuredBy` recipe: the system, the records that count, any filters, how often
     it's read.
   Check existing goals first so nothing is set twice.
4. **Put a plan behind each.** For each key result, the project that moves it
   (`kowalah_list_projects`), the process or reference map it runs from, and the system
   that holds the number (`kowalah_get_systems`). A key result with none of these is
   unsupported: say so, and offer a lean project for it. Benchmarks from a reference map
   are context, never the target.
5. **For a year, also:** which teams and processes change to hit the goals
   (`kowalah_get_operating_model_unit`), where AI takes steps (`kowalah_get_ai_estate`),
   which measurement gaps to close, and two or three bets for the first quarter, each with
   a signal that shows by its end whether it's working.
6. **Capacity.** Who owns each objective, who's carrying too much, and which handoffs the
   plan depends on.
7. **Save only on a yes.** Show the drafts back first. Then save goals with
   `kowalah_save_goal` (they save as drafts), and projects with `kowalah_save_project` and,
   on Business and above, milestones with `kowalah_save_milestone`. Publish goals only when
   they say so.

## Reply

A short block per stage. End with the objectives and key results, the project and system
behind each, and the decisions still open. Offer the whole plan as a document they can
share, and to carry the first month into `references/this-month.md`.
