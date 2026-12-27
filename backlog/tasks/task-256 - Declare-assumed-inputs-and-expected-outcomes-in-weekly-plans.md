---
id: TASK-256
title: Declare assumed inputs and expected outcomes in weekly plans
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T20:49:10Z'
updated_date: '2026-12-27T20:58:08Z'
labels:
  - curriculum
dependencies: []
references:
  - design/plans/plan.ncl
documentation:
  - doc-15
modified_files:
  - design/AGENTS.md
  - design/contracts.ncl
  - design/curriculum/coverage-types.ncl
  - design/curriculum/reviews/README.md
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/tests/test_exercises.py
  - design/model.md
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-01/coverage.ncl
  - design/plans/plan/PLAN-01/plan.ncl
  - design/plans/plan/PLAN-02/coverage.ncl
  - design/plans/plan/PLAN-02/plan.ncl
  - design/plans/plan/PLAN-03/coverage.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/coverage.ncl
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-05/coverage.ncl
  - design/plans/plan/PLAN-05/plan.ncl
  - design/plans/plan/PLAN-06/coverage.ncl
  - design/plans/plan/PLAN-06/plan.ncl
  - design/plans/plan/PLAN-07/coverage.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/plan/PLAN-08/coverage.ncl
  - design/plans/plan/PLAN-08/plan.ncl
  - design/plans/plan/PLAN-09/coverage.ncl
  - design/plans/plan/PLAN-09/plan.ncl
  - design/plans/plan/PLAN-10/coverage.ncl
  - design/plans/plan/PLAN-10/plan.ncl
  - design/plans/plan/PLAN-11/coverage.ncl
  - design/plans/plan/PLAN-11/plan.ncl
  - design/plans/review.md
ordinal: 166000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need weekly intent that survives edits to lectures and labs. Course exit expectations alone cannot tell us what a particular week promises.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Weekly plan contracts accept inputs.assumed and outcomes.expected with direct registry references for knowledge actions, tools and competency indicator levels. Exports resolve IDs.
- [x] #2 All eleven plans validate. Retain supported assumptions and their limits, and distinguish undecided targets from explicit empty choices.
- [x] #3 Weekly targets reflect documented intent independently of scheduled activities. No authored checked list, outcome registry or change to course targets is required.
- [x] #4 Author guidance and contract tests cover valid references, invalid actions or levels and unresolved prior background.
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
1. Share direct reference contracts with operations and retain scoped background claims.
2. Declare weekly assumptions and selected goals from curriculum/weeks.md and exam guidance, leaving unsettled categories open.
3. Update author guidance and tests, validate plans and check generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Shared the operation target contract so weekly references resolve to the same IDs. Selected draft weekly goals from curriculum/weeks.md, scope guidance and the exam brief independently of practice. Omitted undecided categories. Week 11 explicitly leaves tool choice to students. Kept broad or unresolved experience as scoped background instead of inferring indicator levels. Compared all 19 exported claims against the original weekly lists and verified that the existing review receives the same claims.

Validation passed for all 11 plans, all renderer drift checks, wiki and lab README checks, and git diff --check. Pytest passed 354 tests and 428 subtests on the initial run. The one failing new fixture lacked a required draft question. Added it and verified the failed test with --lf and the entire exercise module (16 tests, 21 subtests). No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added weekly assumed inputs and expected outcomes, with direct registry references, scoped background, author guidance and contract tests. Preserved all 19 claims and course targets. Regenerated tool links and plan revision hashes. All 355 tests passed across runs. Undecided mappings stay open. TASK-257 covers comparison with scheduled evidence and TASK-258 covers removing the weekly review files.
<!-- SECTION:FINAL_SUMMARY:END -->
