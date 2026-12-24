---
id: TASK-182
title: Own lab assessment checks alongside lab activities
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T21:26:47Z'
updated_date: '2026-12-24T21:31:43Z'
labels: []
dependencies: []
modified_files:
  - design/README.md
  - design/contracts.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/test_exercises.py
  - design/helpers/test_labs.py
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/labs/README.md
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/model.md
  - design/plans/README.md
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/review.md
  - labs
ordinal: 110000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Editing assessment prompts currently requires synchronizing weekly plans with private lab exercises.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab checks live with their owning exercise or lab and weekly plans aggregate them once.
- [x] #2 Pinned labs are required for weekly validation and existing evidence and reports are preserved.
- [x] #3 Tests and author guidance cover ownership and missing labs.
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
Move exercise prompts to local Nickel records and submission checks to lab 7. Resolve local checkpoints and merge checks in schedule order before weekly validation. Retain the weekly quiz and existing pin requirement. Compare all resolved checks, regenerate reports and run design tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Nine exercise checks use local activity IDs and capabilities. Three submission checks span Week 7 and live on its lab. The quiz stays in the weekly plan. Tool links open the generated assessment tables so course readers can inspect them without private source access. The existing pinned checkout requirement remains in force.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved twelve checks to private labs commit 9fb7367 and staged the course pin. All 13 resolved records matched the baseline. All 11 plans, 131 design tests, renderer drift checks, wiki and student README checks passed in the development environment. The private commit must be available remotely before sharing the course pin.
<!-- SECTION:FINAL_SUMMARY:END -->
