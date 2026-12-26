---
id: TASK-229
title: Key authored lecture session slides by ID in Nickel
status: To Do
assignee: []
created_date: '2026-12-26T16:58:43Z'
labels: []
dependencies: []
references:
  - lectures/lecture-02/session.ncl
ordinal: 152000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Most session files embed slide IDs in ordered arrays. Named definitions would make teaching metadata directly accessible. Lecture 07 already derives the sequence from keyed material and section lists.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Manually authored session slides use their existing IDs as field names without repeating them in definitions. Lecture 07 retains a single source for its derived sequence.
- [ ] #2 Each explicit order list appears immediately above its corresponding record. Validation rejects duplicate, missing and unknown keys, with tests for each case.
- [ ] #3 Regression tests preserve slide IDs, sequence, teaching coverage and BOPPPS metadata across all sessions.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
