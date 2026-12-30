---
id: TASK-304.9
title: Reconcile weekly student workload and staff capacity
status: To Do
assignee: []
created_date: '2026-12-30T12:49:57Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.3
references:
  - design/constraints/con/course-workload.ncl
  - design/curriculum/scope-intro.template.md
  - design/curriculum/weeks.md
  - design/assessment/exam.md
  - design/studies/ta-workload/README.md
  - design/helpers/simulate_workload.py
  - design/helpers/tests/test_workload.py
  - TASK-97
  - TASK-98
documentation:
  - doc-25
parent_task_id: TASK-304
type: feature
ordinal: 190000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Moving the scope and weekly narratives could obscure the budget for setup, revision and recovery. Instructors need to see where the schedule fits, where it overruns and which assumptions still need timing. Existing workload studies are scenarios with stated limits.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 design/views/workload.md reconciles course and weekly budgets with scheduled lecture, lab, quiz, defense and independent work. Include Lab 0, catch-up, revision, exercise time, shared routines and remaining allowance without double-counting activities or nested budgets.
- [ ] #2 Separate student time from staff setup, marking, practical checks and defense capacity. Cite constraints and workload scenarios, and distinguish observed durations, estimates, unallocated time, unavailable figures and possible overruns.
- [ ] #3 Tests reconcile the current 81 clock hours and 48 scheduled hours with their source constraints. Cover the Week 3 shared routine and exercise totals, a partial schedule, a hypothetical overrun and Week 11 defense slots and transitions.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
