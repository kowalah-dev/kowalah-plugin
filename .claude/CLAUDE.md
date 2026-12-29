# kowalah-plugin

Public. The Kowalah plugin for Claude, Codex and Cursor, and the source of the skills
the Microsoft 365 Copilot package uses.

- Read `RELEASING.md` before changing versions, merging to `main` or tagging. Merging to
  `main` sends the plugin to Anthropic's directory for review: batch on `staging`.
- Branch from `staging` and open PRs to `staging`. Never open a PR to `main` except the
  release PR.
- Anthropic's directory scans the whole repo. Don't add store listing material, review
  test cases, screenshots or packaging for other stores here; they go in the private
  companion repo `kowalah-plugin-review` (usually checked out at
  `~/Code/kowalah-plugin-review`).
- When checking a change for another platform, verify in the companion repo with its
  `scripts/verify.sh`, which builds from a released tag of this repo.
- Never commit tenant IDs, app IDs, client names, client data or test results.
- British English, plain and short.

## Testing and scope

Claude checks its own work more since Opus 5.6, so long runs come from re-testing rather than from the work itself.

- Run the tests for what you changed, once. Run the full set of checks once at the end.
- Don't benchmark, compare old and new, or re-run passing tests unless asked.
- Do what was asked. If you notice other work worth doing, list it at the end and leave it alone.
- For a bug that's hard to reproduce, or a risky change such as a migration, check as much as you need to.
