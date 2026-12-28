---
id: TASK-280
title: Attach student and TA support to individual lab operations
status: To Do
assignee: []
created_date: '2026-12-28T21:15:26Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/labs/exercise.ncl
documentation:
  - doc-20
ordinal: 175000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Activity support is too coarse to place advice before a particular attempt and recovery help after it. Authors need to keep private solution steps separate from student instructions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Lab operations accept independently optional student and instructor entries for guidance and troubleshooting. Existing operations without them remain valid.
- [ ] #2 Student instructions can be matched to the relevant operation in order without duplicating prose or exposing private solution steps.
- [ ] #3 Checkpoint questions support optional private follow-ups alongside answers, hints and evidence limits.
- [ ] #4 Authoring examples and contract tests cover omitted fields, mixed audiences, invalid references and multiple operations in one activity.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
