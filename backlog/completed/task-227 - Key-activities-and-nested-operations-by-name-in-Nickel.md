---
id: TASK-227
title: Key activities and nested operations by name in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T16:58:41Z'
updated_date: '2026-12-26T17:15:23Z'
labels: []
dependencies: []
references:
  - design/contracts.ncl
modified_files:
  - design/contracts.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/render/render_tools.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/test_tools.py
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/review.md
  - design/plans/teaching.ncl
  - labs
  - lectures
ordinal: 150000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly plans currently rebuild an activity index to reuse teaching text. Named fields would let authors navigate directly to a step or operation while keeping the teaching sequence visible.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lecture sessions and lab exercises expose activities and nested operations by local key, with direct field access replacing the index in design/plans/teaching.ncl.
- [x] #2 Each explicit order list appears immediately above its corresponding record. Validation rejects duplicate, missing and unknown keys, with tests for each case.
- [x] #3 Regression tests preserve local and scoped ACT and OP identities, prerequisites, schedule order, coverage and rendered plans.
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
1. Add a shared Nickel order validator and derive ordered views from named activity and operation records.
2. Migrate lecture and lab sources and weekly references, preserving downstream array exports and identities.
3. Test invalid orders and direct access, check existing plan and rendering regressions, and update author guidance.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Named activity and operation records remain accessible in Nickel. Ordered arrays alone are exported so existing readers, coverage and renderers keep their input shape. The shared validator compares sorted order keys with record fields to reject duplicate, omitted and unknown names. The lab schedule supplies the scope for named exercises and retains the original array path for public fixtures and standalone tests exercising legacy ID-only inputs. All 11 detailed lab exercises and both detailed lectures now use named records. New direct-identity and order tests passed, including six invalid-order cases. Full checkout checks require committed submodule pins because the loader rejects modified lab sources.

Independent review verified all 40 order lists. The full suite exposed a lecture link regression. Updated the tool renderer and verified all five links against their definitions. All 70 Nickel exports matched the baseline, and loaded plans changed only in the labs revision. All 11 plans, wiki, renderer drift and lab README checks passed. Pytest passed 225 tests and 211 subtests. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Activities and operations now support direct field access with validated teaching order. Updated the course references, submodule pins, author guidance and generated reviews. Legacy array fixtures remain supported. Independent review and all checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
