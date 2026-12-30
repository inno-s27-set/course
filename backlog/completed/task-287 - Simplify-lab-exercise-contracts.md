---
id: TASK-287
title: Simplify lab exercise contracts
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T17:09:20Z'
updated_date: '2026-12-29T17:28:10Z'
labels: []
dependencies: []
modified_files:
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/knowledge-index.ncl
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/topic-coverage.md
  - design/glossary.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/fixtures/operation-checks.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_briefs.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_check_rendering.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_prerequisites.py
  - design/helpers/tests/test_readiness.py
  - design/labs/README.md
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/model.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-01/brief.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-02/brief.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/brief.md
  - design/plans/plan/PLAN-05/brief.md
  - design/plans/plan/PLAN-06/brief.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/brief.md
  - design/plans/plan/PLAN-08/brief.md
  - design/plans/plan/PLAN-09/brief.md
  - design/plans/plan/PLAN-10/brief.md
  - design/plans/plan/PLAN-11/brief.md
  - design/plans/review.md
  - labs
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Remove duplicated exercise metadata and the separate capability inventory at the author’s request.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Exercises omit requires, capabilities and instructor.evidence
- [x] #2 Views and validation use remaining activity, operation and checkpoint data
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
Remove the three fields from both exercise schemas and migrate labs and fixtures. Keep instructor notes, operation prerequisites, checkpoint answers and rehearsal observations. Update consumers, docs and tests, then regenerate and verify course views.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated 18 exercises in labs commit 0296a38. Exercise entry requirements come from ordered activity and operation learning. Lab 03 deployment verification moved to deploy-patch and named-volume practice now precedes its use. Instructor notes and checkpoint answers remain. Rehearsal requires activity observations without separate capability verdicts. All 11 plans, generated design views, wiki, lab pages and TA pages passed validation and drift checks.

The first full test run exposed duplicate coverage counts. The prerequisite report still derives entry requirements, while Python coverage and the Nickel knowledge index now count uses only where declared. This removes nine duplicate planned uses (551 to 542). Regenerated coverage, scope and revision reports and verified them with --check. All 44 focused tests and 256 subtests passed. The remaining test groups are running.

Final verification covered all 474 collected tests in eight groups. All 474 tests and 569 subtests passed. Regression tests reject the removed fields and check inferred entry requirements, checkpoint rendering and rehearsal observations. The glossary and model now explain how to verify software behavior from tasks and expected observations. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed exercise-level requires, capabilities and instructor.evidence from the schemas and migrated 18 exercises. Reports derive prior learning from ordered actions and retain checkpoint answers and instructor notes. All tests and generated-view checks passed. The course pin references local labs commit 0296a38, which needs to be published before other checkouts can fetch it.
<!-- SECTION:FINAL_SUMMARY:END -->
