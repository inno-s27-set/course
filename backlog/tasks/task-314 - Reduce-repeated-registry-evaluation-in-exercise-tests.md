---
id: TASK-314
title: Reduce repeated registry evaluation in exercise tests
status: To Do
assignee: []
created_date: '2026-12-30T16:26:00Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_exercises.py
  - design/helpers/plans.py
documentation:
  - doc-27
type: enhancement
ordinal: 208000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
ExerciseTests creates a registry wrapper for each temporary course. The profile measured 18 registry evaluations taking 10.27 s in this module.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Unchanged registry evaluations decrease across the module while each exercise and schedule remains independently editable.
- [ ] #2 A regression test verifies that a changed registry or imported dependency is observed and cannot affect another checkout.
- [ ] #3 Record before and after evaluator counts, timings, isolation checks and serial suite results in doc-27.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
