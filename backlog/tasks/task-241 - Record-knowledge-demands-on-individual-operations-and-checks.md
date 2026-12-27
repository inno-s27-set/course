---
id: TASK-241
title: Record knowledge demands on individual operations and checks
status: To Do
assignee: []
created_date: '2026-12-27T10:21:29Z'
labels:
  - curriculum
dependencies:
  - TASK-240
references:
  - design/contracts.ncl
  - design/curriculum/coverage.ncl
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/README.md
documentation:
  - doc-12
  - doc-9
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An operation may require a concept, practise a different principle and supply the command. A checkpoint can sample only one part with more help. Item IDs alone cannot distinguish recall from a prediction made with a supplied rule. Preserve the direct references established by TASK-239.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Lecture and lab operations can specify the performance for each required, introduced and practised concept or principle. One operation can give different items different roles and performances.
- [ ] #2 Each check can identify only the knowledge actions it samples alongside its exact competency levels, guidance, evidence and limits. A knowledge-only prompt can explicitly assess no indicator levels.
- [ ] #3 Existing coverage reviews retain the meaning of procedure, changed case, support and unknown information. Legacy references remain traceable without an inferred performance or double counting.
- [ ] #4 Validation and regression examples cover mixed roles, multiple actions, a partial check, a supplied procedure and a guided changed case. Existing tool and competency mappings still resolve.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
