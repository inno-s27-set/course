---
id: doc-19
title: Explicit learning relationships on operations
created_date: '2026-12-28T11:32:02Z'
updated_date: '2026-12-28T12:47:52Z'
---
## Three operation contracts

This is the agreed direction for the migration. TASK-271 implemented the transitional two-contract model. DOC-14 describes the earlier use of `competencies`. The rules below supersede the requirement for a nonempty level target on every student learning step.

Choose the contract from the parent and actor. A staff activity contains demonstrations. A student activity contains learning operations. A check contains assessment operations, even when the student demonstrates a skill aloud. No separate `kind` field is needed on an operation.

| Contract | What happens | Target rule | Planned evidence |
| --- | --- | --- | --- |
| `Demonstration` | An instructor explains or models something students can observe. | Nonempty `introduces`. | Exposure to the named material. |
| `LearningOperation` | Students perform an action during learning. | Declare `practises` or `introduces`, or both. Use `practises = []` explicitly for an action with no learning target. | Only declared targets receive introduction or practice credit. |
| `AssessmentOperation` | Students produce evidence for judgment. | Nonempty `assesses`. | The check samples the declared targets under its stated conditions. |

A supporting action is a use of `LearningOperation`. It needs no fourth contract. Omitting both learning fields is an error. An empty `introduces` alone cannot signal a supporting action. Reserve `assesses` for checks and `practises` for student learning. Checks cannot declare introductions or practice.

## Field meanings

| Field | Authoring rule |
| --- | --- |
| `action` | State what the actor does. An instructor may trace a write while students watch. |
| `result` | Describe the observable outcome. A completed diagram can be the result of an instructor action. |
| `requires` | Always list what students need beforehand, including to follow a demonstration. Use `[]` for none. Concepts, principles, competencies and exact levels can be prerequisites. Activity ordering and exercise dependencies remain separate. |
| `introduces` | Identify what instruction or discovery makes available to students for the first time in this step. Exposure alone gives no practice credit. |
| `practises` | Identify what students apply themselves. An initial guided attempt can count. An empty list grants no practice credit. |
| `assesses` | Identify what the prompt and expected response allow an instructor to judge. A quiz topic alone cannot establish an exact level. |
| `observations` | Describe what students should notice in a demonstration. These are intended observations. Student understanding remains unverified. |
| `knowledge` | Identify the relevant concepts or principles and actions. Attribute explanation to the person explaining. |
| `tools` | Preserve supporting and targeted classifications independently of competency targets. Using a tool alone implies no competency credit. |
| `role`, guidance and `support` | Describe assistance and conditions. Checks supply their own guidance. Assistance does not determine the competency relationship. |

Use an exact indicator level only once per operation. Requiring Basic and practising Intermediate on the same indicator is valid. Separate modelling and practice of the same level. Keep the registry path `r.competencies` and unrelated catalogue and outcome fields.

## Worked example — Lecture 3

In `trace-writes`, the instructor traces a write inside a mount and another outside it. The diagram shows that only the mounted write reaches the named volume. Students can observe where each write goes. Record the instructor demonstration and the introduction of the writable layer and named volume. Watching supplies no evidence that students can explain either concept.

When students mark which records survive replacement, record a separate learning operation. The marked diagram gives an observable result. If students later justify their prediction for judgment, the check describes the evidence it elicits.

## Worked example — Lab 7

Exercise 2 keeps `locate-handler` at its original position. The following excerpt shows the relationships. Preserve the existing tool classification and guidance.

```nickel
locate-handler = {
  action = "Locate the vote handler in source.",
  result = "The vote handler is open in the editor.",
  requires = [r.competencies.locate-code],
  practises = [],
},
```

In Exercise 1, `start-and-launch` currently carries guided practice of `run-known-revision / start-and-check / basic`. Verify the full performance against the instructions. The lab supplies a fresh-data procedure and a manual page reload with a request and revision comparison in `reload-and-match`. Basic also asks students to explain what the smoke check exercises. Document any changes to instructions, prerequisites or the split between these steps. Do not claim that students ran an automated test.

## Decisions still needed before migration

TASK-273 will specify the permitted target references for knowledge, whole competencies and tools, how observations are recorded, and how to handle incidental steps within checks. Review the 45 quiz solutions without exact-level targets. Preserve broad sampling where the prompt supports only that claim. Where a genuine intended performance lacks a suitable indicator, review and add it through the competency catalogue workflow. A missing annotation alone is insufficient grounds for a new level.

TASK-274 will implement the documented contracts and coverage rules alongside legacy input. TASK-272 will migrate sources, examples and fixtures, compare evidence by operation and exact level, document reviewed changes, and remove legacy operation syntax.
