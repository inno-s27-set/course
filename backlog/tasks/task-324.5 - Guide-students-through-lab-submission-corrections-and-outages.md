---
id: TASK-324.5
title: Guide students through lab submission, corrections and outages
status: To Do
assignee: []
created_date: '2026-12-30T21:51:04Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.4
references:
  - design/assessment/assessment.md
  - design/delivery/collaboration.md
  - design/delivery/lab-lifecycle.md
  - TASK-96
documentation:
  - doc-29
parent_task_id: TASK-324
type: docs
ordinal: 187000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A successful local check or a push may leave a student unsure which revision counts. The current submission design mixes the proposed interface, checker internals and student responsibilities.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 students/submissions.md explains what to hand in, report completeness, review and deployment evidence, and how to confirm the recorded revision and time where supported. It distinguishes ordinary lab attempts from the frozen exam submission.
- [ ] #2 A student can follow the applicable guidance after a report edit, a code edit, a failed check or an outage and find the official deadline or help channel. Proposed recovery procedures are clearly separated from available actions.
- [ ] #3 The guide links to the owner of each review rule and lab template. Handbook, FAQ and staff procedures use the same guidance without duplicating checker algorithms or sensitive records.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
