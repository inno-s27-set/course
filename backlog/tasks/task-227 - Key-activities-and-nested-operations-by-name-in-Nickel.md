---
id: TASK-227
title: Key activities and nested operations by name in Nickel
status: To Do
assignee: []
created_date: '2026-12-26T16:58:41Z'
labels: []
dependencies: []
references:
  - design/contracts.ncl
ordinal: 150000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly plans currently rebuild an activity index to reuse teaching text. Named fields would let authors navigate directly to a step or operation while keeping the teaching sequence visible.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Lecture sessions and lab exercises expose activities and nested operations by local key, with direct field access replacing the index in design/plans/teaching.ncl.
- [ ] #2 Each explicit order list appears immediately above its corresponding record. Validation rejects duplicate, missing and unknown keys, with tests for each case.
- [ ] #3 Regression tests preserve local and scoped ACT and OP identities, prerequisites, schedule order, coverage and rendered plans.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
