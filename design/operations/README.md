# Student operations

An [activity](../glossary.md#activity) defines one expected sequence of actions in its own context.
Each operation states what the actor does and the result an instructor could look for.
An instructor can use this path to check feasibility and preparation. Students may choose a different path or stop early.
Only a check or observation can establish what actually happened.

## Adding a record

Write a nonempty `operations` array in the [activity source](../helpers/README.md#scheduling-activities).
Use the array order. The activity supplies the actor, task, time budget, support and outcomes.
Keep an action separate when its result, required knowledge, tools or guidance matter for review.
Include predictions and explanations that can be shown on paper.

| Field | What to record |
| --- | --- |
| `action`, `result` | A specific action and its expected observable result |
| `role` | `assume` for a familiar action, `introduce` for a demonstration, `guided` or `independent` for practice, `practise` if guidance is unknown |
| `tools` | Selected tool references in this setting. Use `[]` for an action without a tool. Omit when undecided. |
| `requires` | Concepts, principles or competencies needed before this action with the stated support |
| `introduces` | Learning the instruction makes available during this action |
| `practises` | Learning students exercise with the indicated level of help |

The last three lists are optional. Give an item one role per operation.
Use the [registry](../registry.ncl) for these learning references and tools.
An operation has no shared ID. Refer to its activity and position when reviewing a particular plan revision.

> **Example — Lecture Polls.**
> Students receive a lookup for a different voter. They must choose both filters themselves.
> The second action in [EX-006/inspect](../exercises/ex/EX-006.md#inspect--10-min) uses a composite key and practises inspecting stored state.
>
> ```nickel
> {
>   action = "Adapt the lookup to isolate Ana’s vote before the switch.",
>   result = "The selected row shows A in poll 17.",
>   role = "independent",
>   tools = [r.tools.psql],
>   requires = [r.concepts.composite_key],
>   practises = [r.competencies.inspect_stored_state],
> }
> ```
>
> Supplying both filters would remove the need to choose the key. Seeing the same row would then tell us less about independent selection.

## Earlier examples

These pages preserve worked examples and tool links for older references.
Their OP numbers have no role in Nickel, topic membership, prerequisites or coverage.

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
