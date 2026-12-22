---
key: moving_preserves_total
status: proposed
---

# PRIN-005 · Moving one item between groups preserves the total

If each item belongs to exactly one group, moving an item between groups subtracts one from one count and adds one to another.
A total alone is therefore an incomplete [test oracle](../../concepts/concept/CONCEPT-007.md) for the distribution.
Adding a new item instead increases the total by one.

> **Example — Lecture Polls.**
> [Group the current votes](../../topics/database.md#worked-example) with a [read-only query](../../operations/op/OP-001.md).
> A switch from B to A changes 1/1 to 2/0. Both totals are two.
