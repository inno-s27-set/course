---
id: TASK-304.9
title: Reconcile weekly student workload and staff capacity
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:57Z'
updated_date: '2026-12-30T18:07:15Z'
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
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render/render_workload.py
  - design/helpers/tests/test_workload_view.py
  - design/views/workload.md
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
- [x] #1 design/views/workload.md reconciles course and weekly budgets with scheduled lecture, lab, quiz, defense and independent work. Include Lab 0, catch-up, revision, exercise time, shared routines and remaining allowance without double-counting activities or nested budgets.
- [x] #2 Separate student time from staff setup, marking, practical checks and defense capacity. Cite constraints and workload scenarios, and distinguish observed durations, estimates, unallocated time, unavailable figures and possible overruns.
- [x] #3 Tests reconcile the current 81 clock hours and 48 scheduled hours with their source constraints. Cover the Week 3 shared routine and exercise totals, a partial schedule, a hypothetical overrun and Week 11 defense slots and transitions.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Reconcile the plan session envelopes, task allocations, shared routine and nested activity detail with the course and independent work constraints.
2. Render the weekly student budget separately from study scenarios and defense capacity. Link the view and document regeneration.
3. Exercise real and partial plans, overruns, scenario results, defense transitions and generated output. Verify the source constraints and record timing limits.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The weekly ledger uses each lecture and lab once. Exercises, shared routines and quizzes explain lab allocations, while activity detail checks the exercise estimates. Partial schedules keep the full timetable reservation. Numeric assumptions from prose are checked against their published sources to avoid parsing narrative text in the renderer. The staff table reuses the simulator and keeps its hypothetical three-minute visits separate from the two-minute planning estimate. All nine workload tests, the workload drift check and design whitespace checks passed. The full suite was not run for this isolated view.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published design/views/workload.md for all eleven weeks. The 81-hour budget covers 48 scheduled hours, 20 for setup and catch-up, 4.5 for revision and 8.5 unallocated. Tests verify partial schedules, overruns, scenarios, links and 25 six-minute defense slots including transitions. Actual durations and staffing adequacy remain unverified. The workload tests and drift check passed.
<!-- SECTION:FINAL_SUMMARY:END -->
