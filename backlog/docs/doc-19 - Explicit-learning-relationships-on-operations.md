---
id: doc-19
title: Explicit learning relationships on operations
created_date: '2026-12-28T11:32:02Z'
updated_date: '2026-12-28T11:35:24Z'
---
## Proposed authoring rules

An author should be able to read one operation and identify what students already need and what they will learn, practise or demonstrate. DOC-14 describes the existing context-dependent `competencies` field. TASK-271 and TASK-272 replace that field on operations.

The parent determines the operation type. An activity contains `LearningOperation` records that develop skills through explanation, demonstration or practice. A check contains `AssessmentOperation` records that elicit evidence for judgment. The same action can serve either purpose. Authors do not need a separate `kind` field.

Every operation must declare `requires`. Write `requires = []` when no prior learning is needed. Omission fails validation. This rule concerns learning prerequisites within an operation. Activity ordering and exercise dependencies keep their existing meanings.

| Operation | Required target | Forbidden fields |
| --- | --- | --- |
| `LearningOperation` | At least one nonempty list among `introduces` and `practises`. Both may appear for distinct targets. | `assesses` |
| `AssessmentOperation` | A nonempty `assesses` list | `introduces`, `practises` |

Use `introduces` when instruction explains or models a skill, `practises` when students apply it, and `assesses` when a prompt elicits evidence for judgment. Guidance describes the help students receive. A first guided attempt can count as practice.

Use each exact indicator level only once per operation. Requiring Basic and practising Intermediate on the same indicator is valid. To record a demonstration followed by practice of the same level, separate the two actions.

## Lab 7 example

This proposed revision of `start-and-launch` in Exercise 1 adds a reset and smoke check so the action covers the full Basic target. Confirm that the lab supplies those instructions before using it.

```nickel
start-and-launch = {
  action = "Verify the checkout, start the database, reset the fixture, build the client and launch the labelled server. Run the supplied smoke test and explain what it exercises.",
  result = "The launch directory, reset result, test command and output are recorded. The student explains what the test verified.",
  role = "guided",
  tools = {
    supporting = [r.tools.git, r.tools.docker-compose, r.tools.uv, r.tools.pnpm],
    targeted = [],
  },
  requires = [r.competencies.run-known-revision.indicators.identify-checkout.levels.basic],
  practises = [r.competencies.run-known-revision.indicators.start-and-check.levels.basic],
},
```

The registry path `r.competencies` stays unchanged. A separate check that samples this performance would declare its own prerequisites and put the sampled level in `assesses`.

## Migration and verification

1. TASK-271 adds the explicit syntax alongside legacy input. Test omitted prerequisites, empty targets, overlapping references, incompatible fields and equivalent coverage in Nickel and Python.
2. TASK-272 migrates course sources, examples and fixtures. Map assumed levels to `requires`, introductions to `introduces`, guided and independent practice to `practises`, and check targets to `assesses`. Review each mapping against the action and result.
3. For prerequisite-only steps such as Lab 7 Exercise 2 `locate-handler`, consider moving the demand to the operation that uses it while preserving the action and its timing. Review knowledge-only and tool-only steps individually. Preserve knowledge actions and tool classifications. Never invent competency credit to satisfy validation.
4. Compare coverage before and after by operation, level, relationship and guidance. Document regrouped steps and review any evidence changes. Retire legacy operation syntax and run the full validation and report checks.
