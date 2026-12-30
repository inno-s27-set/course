---
id: TASK-324.13
title: Show weekly time commitments and exercise estimates
status: To Do
assignee: []
created_date: '2026-12-30T21:52:00Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.10
references:
  - design/views/workload.md
  - design/helpers/render/render_workload.py
  - design/constraints/con/course-workload.md
  - design/plans/README.md
documentation:
  - doc-29
parent_task_id: TASK-324
type: feature
ordinal: 195000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The workload review mixes learner budgets with TA capacity. Students need to plan their week and pace exercises without treating an estimate as a deadline.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 students/views/workload.md separates scheduled sessions, exercise estimates where available, shared lab routines and independent preparation for every week with links back to the roadmap.
- [ ] #2 Week 1 preparation, quiz revision and the investigation and defense are counted in the correct periods. Unknowns, estimates and actual time limits are explicitly distinguished.
- [ ] #3 Tests reconcile totals with shared workload inputs without double counting and exclude TA queues, staffing scenarios and other instructor-only detail.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
