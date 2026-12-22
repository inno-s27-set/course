---
id: TASK-132
title: Define the course interface for a lab exercise
status: To Do
assignee: []
created_date: '2026-12-22T16:29:12Z'
updated_date: '2026-12-22T16:32:00Z'
labels:
  - curriculum
dependencies: []
references:
  - design/model.md
  - design/exercises/README.md
  - design/plans/README.md
  - labs/README.md
documentation:
  - doc-5
ordinal: 93000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current design splits an exercise across a reusable EX, weekly activities and a software variant. Authors need one place to describe what students practise while the lab controls the runnable implementation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The model and example define a stable EX for one lab only, with a directory reference in the pinned lab when implemented and an explicit draft state when no implementation exists.
- [ ] #2 Each EX lists only its required capabilities in concrete, checkable language. Repeated requirements are allowed without CAP IDs. Shared operations, tools and competencies remain linked.
- [ ] #3 EX owns locally identified activities, decisions, support, evidence and duration estimates. Plans link and schedule exercises with a time budget. Lecture and standalone activities stay in the plan.
- [ ] #4 The lab specifies the reproducible software version for each exercise, including any baseline, patches, fixtures, states and reset procedure. Shared code is allowed. Lecture and grading requirements have explicit owners outside EX where needed.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
