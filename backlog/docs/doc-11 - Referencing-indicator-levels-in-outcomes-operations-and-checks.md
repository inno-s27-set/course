---
id: doc-11
title: Referencing indicator levels in outcomes, operations and checks
created_date: '2026-12-26T18:11:12Z'
labels:
  - curriculum
---
## Proposal

An outcome puts one or more indicators from doc-10 into a specific situation. Its action, criterion and limits explain what success looks like there. A target is a reference to an indicator at a level. It needs no separate target ID.

Today the registry imports competency records. Selecting a level returns performance and evidence, and the path used to select it disappears after Nickel evaluation. Give indicators and levels stable IDs derived from keys so that reviewers can trace exported references back to the descriptors.

| Referent | Proposed evaluated ID |
| --- | --- |
| Competency (existing) | `CMP:inspect-stored-state` |
| Indicator | `IND@CMP:inspect-stored-state//compare-rows` |
| Level | `LVL@CMP:inspect-stored-state//compare-rows/intermediate` |

Keep the definitions in the competency catalogue. Authors should select references by name in Nickel. Export the ID string wherever a reference is expected. The examples below use `cmp` as shorthand for a proposed set of bindings. The exact registry path remains open.

## What each reference means

| Field | Question |
| --- | --- |
| Outcome `targets` | Which performances does the situation call for? |
| Operation `requires` | What must students already be able to do? |
| Operation `introduces` or `practises` | What does this step teach or let students try? |
| Check `assesses` | Which performances could the prompt and permitted help reveal? |

Keep activity and check links to outcomes. An activity can contain several operations and a check can sample part of an outcome or several outcomes. Preserve concept, principle and tool references. Keep Bloom’s cognitive process separate from proficiency. Derive broader competency groupings from resolved references where possible.

## Worked example

A voter changes a choice. Students adapt a supplied SQL query for a different poll, compare matching rows before and after the change, and justify whether the change persisted. The outcome targets Intermediate performance on two indicators.

```nickel
targets = [
  cmp.inspect-stored-state.compare-rows.intermediate,
  cmp.inspect-stored-state.interpret-row.intermediate,
]
```

The operation that asks students to adapt and explain the filter practises `compare-rows.intermediate`. A later check gives students the row and two predictions. They must explain which prediction fits and what the display might still show.

```nickel
assesses = [cmp.inspect-stored-state.interpret-row.basic]
```

The check samples Basic interpretation. It gives no evidence of query adaptation. Report both gaps against the intended outcome. A check describes an opportunity to observe performance. Judging a student requires their actual response and a record of help received.

## Review boundaries

Validate references against the catalogue. Treat a difference between planned and checked proficiency as a review finding. Avoid assigning a default level to legacy competency links where the decision or evidence is unclear. TASK-221 covers curriculum alignment with entry, minimum and target expectations. This proposal leaves grading rules unchanged.
