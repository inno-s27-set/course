---
id: TASK-285
title: Move software details out of lab schedules
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T11:28:04Z'
updated_date: '2026-12-29T12:59:54Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/helpers/render/render_readiness.py
documentation:
  - doc-21
modified_files:
  - design/delivery/full-pilot.md
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/lab/lab.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_readiness.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tools.py
  - design/labs/README.md
  - design/labs/lab.ncl
  - design/labs/lifecycle.md
  - design/plans/plan/PLAN-01/brief.md
  - design/plans/plan/PLAN-02/brief.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-04/brief.md
  - design/plans/plan/PLAN-05/brief.md
  - design/plans/plan/PLAN-06/brief.md
  - design/plans/plan/PLAN-08/brief.md
  - design/plans/plan/PLAN-09/brief.md
  - design/plans/plan/PLAN-10/brief.md
  - design/plans/review.md
  - labs/lab-01/lab/lab.ncl
  - labs/lab-02/lab/lab.ncl
  - labs/lab-03/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-03/lab/exercises/exercise-04/exercise.ncl
  - labs/lab-03/lab/lab.ncl
  - labs/lab-04/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-04/lab/lab.ncl
  - labs/lab-05/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-05/lab/lab.ncl
  - labs/lab-06/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-06/lab/lab.ncl
  - labs/lab-07/lab/lab.ncl
  - labs/lab-08/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-08/lab/lab.ncl
  - labs/lab-09/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-09/lab/lab.ncl
  - labs/lab-10/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-10/lab/lab.ncl
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab 03 mixes deployment facts, student tools and unfinished pilot work. Its PostgreSQL service illustrates why student tool use cannot describe the whole deployment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All ten schedules and the shared contract omit environment, stack and software-requirements. Briefs and other consumers work without them.
- [x] #2 Tool inventories use operations and distinguish missing draft coverage from known tool use. Infrastructure alone grants no practice credit.
- [x] #3 Setup and exercise sources retain necessary deployment, reset and recovery facts. Unresolved implementation work has linked Backlog records and private details stay private.
- [x] #4 Pilot evidence still identifies the observed environment. Tests cover missing and incompatible evidence without comparing against removed schedule prose.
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
1. Remove schedule fields and update loaders, fixtures and briefs while preserving defense requirements.
2. Preserve starting conditions in exercises and link outstanding work to Backlog. Verify operation-based coverage.
3. Compare observed pilot configuration to an independent review requirement, regenerate pages and run checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Labs commit f507103 moves starting conditions into private draft exercise sections. The release guide preserves Lab 01 and 02 packaging. TASK-259 and TASK-119 now carry the missing pilot implementation and rehearsal details, linked from design/delivery/full-pilot.md. Existing operation coverage already preserves known tools alongside unknown draft coverage. The rehearsal target lives beside the review so the actual environment can differ and remain recorded. Week 11 keeps its independent defense requirements.

All 11 plans, wiki, all renderer drift checks, ten lab page sets and the fixture passed. All 471 tests passed across split runs and the corrected lab test rerun. No live pilot was performed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed software fields from ten schedules and the shared contract. Preserved release steps and exercise starting conditions, verified operation-based tool coverage and compared observed configurations with review targets. Generated reviews and lab pages checked. TASK-259 and TASK-119 retain the outstanding pilot work.
<!-- SECTION:FINAL_SUMMARY:END -->
