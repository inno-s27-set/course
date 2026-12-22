---
key: latest_accepted_update
status: proposed
---

# PRIN-004 · The latest accepted update determines a replacement value

When each accepted update replaces a value, select the last accepted update for each [key](../../concepts/concept/CONCEPT-009.md) to reconstruct [current state](../../concepts/concept/CONCEPT-010.md).
Without a reliable order, conflicting updates leave the result ambiguous. This rule also cannot reconstruct a sum of increments.

> **Example — Lecture Polls.**
> For one poll and voter, A followed by B leaves B. Reverse the order and A remains.
> [Query](../../operations/op/OP-001.md) the [current choices](../../topics/database.md#worked-example) to check the prediction.
