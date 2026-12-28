---
id: TASK-273
title: Document the three operation contracts and their evidence rules
status: To Do
assignee: []
created_date: '2026-12-28T12:46:55Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/helpers/README.md
  - lectures/lecture-03/session.ncl
documentation:
  - doc-19
ordinal: 168000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current activity contract treats instructor explanations and student actions alike. Authors need to distinguish exposure, practice, assessment and steps taken solely to complete a task before migrating course sources.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A field reference linked from the design index and model covers Demonstration, LearningOperation and AssessmentOperation, including required, optional and forbidden fields, permitted references, empty lists and coverage effects.
- [ ] #2 Worked examples distinguish Lecture 3 trace-writes from an active student prediction, Lab 7 locate-handler from intended practice, and an instructor demonstration from a student demonstration for judgment.
- [ ] #3 Resolve and record how knowledge actions, whole competencies, tools, quiz sampling and incidental solution steps are represented without inventing exact-level evidence. Identify genuine catalogue gaps for review.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
