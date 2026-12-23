# PROB-001 · A saved vote disappears after container replacement

A student saves a vote and can reopen it after the database container restarts.
After the team replaces that container with the same configuration, a lookup by poll and voter no longer returns the choice.

The student expects a saved vote to remain available across routine deployments.
For a Software Project team, a release that loses customer data can undo work even when every service starts successfully.

## Exercises

- [Compare restart and replacement](../../plans/plan/PLAN-003/brief.md#lab-03ex-03) — What survives a restart, and what survives replacement?
- [Verify the storage repair](../../plans/plan/PLAN-003/brief.md#lab-03ex-04) — Which volume retains a fresh vote?
