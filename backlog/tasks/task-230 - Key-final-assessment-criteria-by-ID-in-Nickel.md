---
id: TASK-230
title: Key final assessment criteria by ID in Nickel
status: To Do
assignee: []
created_date: '2026-12-26T16:58:45Z'
labels: []
dependencies: []
references:
  - design/curriculum/competencies.ncl
ordinal: 153000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The final criteria in design/curriculum/competencies.ncl have stable names that authors should be able to reference directly while retaining the intended presentation sequence.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The final record exposes investigation, submission and response as fields without repeating their IDs in the definitions.
- [ ] #2 Each explicit order list appears immediately above its corresponding record. Validation rejects duplicate, missing and unknown keys, with tests for each case.
- [ ] #3 Regression tests preserve criterion IDs, targets, wording, competency mappings and rendered order.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
