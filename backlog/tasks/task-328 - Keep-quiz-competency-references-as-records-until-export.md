---
id: TASK-328
title: Keep quiz competency references as records until export
status: To Do
assignee: []
created_date: '2026-12-31T14:17:32Z'
labels:
  - nickel
dependencies:
  - TASK-325
references:
  - design/assessment/quiz.ncl
documentation:
  - doc-30
ordinal: 163000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Quiz questions select competency IDs before validation, leaving the contract only a string to check.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All competency references in quizzes 02–10 use registry records and reject unknown or wrong-kind targets.
- [ ] #2 Quiz exports retain the existing competency IDs and checks confirm unchanged question order and assessment alignment.
- [ ] #3 The quiz authoring guide includes a validated competency reference.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
