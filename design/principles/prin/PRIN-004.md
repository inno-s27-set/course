---
key: latest_accepted_update
status: proposed
---

# PRIN-004 · The latest accepted update determines a replacement value

When each accepted update replaces a value, select the last accepted update for each [key](../../../wiki/database.md#composite_key) to reconstruct [current state](../../../wiki/database.md#current_state_and_event_history).
Without a reliable order, conflicting updates leave the result ambiguous. This rule also cannot reconstruct a sum of increments.

> **Example — Lecture Polls.**
> For one poll and voter, A followed by B leaves B. Reverse the order and A remains.
> Query the [current choices](../../topics/database.md#worked-example) to check the prediction.
