# Student operations

An operation is an action a student can perform and show someone else.
A [topic](../topics/README.md) describes what they study, a [tool](../tools/README.md) helps them act, and a [competency](../competencies/README.md) describes what they can decide and explain independently.

For example, two students can run the same query and get the same row.
If the instructions specify the voter, both have practised executing SQL.
To see whether either can investigate a lost vote, change the case and ask which row would distinguish a lost write from a stale display.

## Proposed records

- [OP-001 · Execute a read-only SQL query](op/OP-001.md)
- [OP-002 · Run a Python program](op/OP-002.md)
- [OP-003 · Pause at a breakpoint and inspect a value](op/OP-003.md)
- [OP-004 · Find a request in the logs](op/OP-004.md)
- [OP-005 · Browse stored rows](op/OP-005.md)
- [OP-006 · Check a page after a browser action](op/OP-006.md)
- [OP-007 · Find a call in source code](op/OP-007.md)
- [OP-008 · Run a supplied test](op/OP-008.md)
- [OP-009 · Deploy a revision to staging](op/OP-009.md)
- [OP-010 · Apply a supplied patch](op/OP-010.md)
- [OP-011 · Activate the project environment](op/OP-011.md)
- [OP-012 · Send an HTTP request](op/OP-012.md)
- [OP-013 · Review a proposed change](op/OP-013.md)
- [OP-014 · Inspect a workflow run](op/OP-014.md)
- [OP-015 · Inspect a running container](op/OP-015.md)
- [OP-016 · Run a supplied static check](op/OP-016.md)

## Adding a record

Give a reusable action a verb and an observable result.
Keep tool-specific instructions in the linked tool record and session-specific steps in the [scheduled activity](../exercises/README.md#scheduling-and-review).
If only the tool changes, link another tool to the same operation.

Copy an existing record and assign the next unused number above the highest issued ID.
Keep IDs stable and never reuse retired numbers.
Update this index and the tool record.
During migration, keep the existing **Topic** field for navigation.
For example, [OP-011](op/OP-011.md) points to lab setup in delivery guidance.
That link neither makes lab setup a topic nor lists all the topics that use the operation.
Follow the [topic guide rules](../topics/README.md#what-belongs-in-a-topic-guide) for membership.
Keep the activity and its guidance in the problem plan.
Use the [topic review](../curriculum/topic-outcomes.md#reading-the-review) to distinguish guided practice from independent decisions in each exercise.
A proposed operation adds no exam requirement.
