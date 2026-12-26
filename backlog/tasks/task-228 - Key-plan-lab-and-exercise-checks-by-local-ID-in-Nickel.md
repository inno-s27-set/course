---
id: TASK-228
title: Key plan, lab and exercise checks by local ID in Nickel
status: To Do
assignee: []
created_date: '2026-12-26T16:58:42Z'
labels: []
dependencies: []
references:
  - design/plans/plan/PLAN-07/plan.ncl
ordinal: 151000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Checks are referenced by name across assessment and curriculum records. Their definitions currently require searching an array. Quiz blueprint rows in assessment/quizzes lack local IDs and are outside this change.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Plan, lab and exercise checks are fields keyed by the existing local ID within each owner, with no repeated ID in the definition.
- [ ] #2 Each explicit order list appears immediately above its corresponding record. Validation rejects duplicate, missing and unknown keys, with tests for each case.
- [ ] #3 Regression tests preserve check IDs, checkpoint and outcome links, curriculum mappings and rendered check order.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
