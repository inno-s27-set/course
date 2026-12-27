---
id: TASK-247
title: Give shared prerequisites and review judgments authoritative sources
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T13:35:21Z'
updated_date: '2026-12-27T14:55:29Z'
labels:
  - curriculum
dependencies:
  - TASK-245
documentation:
  - doc-13
modified_files:
  - design/assumptions/README.md
  - design/assumptions/coverage.ncl
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/competencies.ncl
  - design/curriculum/coverage-types.ncl
  - design/curriculum/coverage.ncl
  - design/curriculum/prerequisites.ncl
  - design/curriculum/reviews/PLAN-01.ncl
  - design/curriculum/reviews/PLAN-02.ncl
  - design/curriculum/reviews/PLAN-03.ncl
  - design/curriculum/reviews/PLAN-04.ncl
  - design/curriculum/reviews/PLAN-05.ncl
  - design/curriculum/reviews/PLAN-06.ncl
  - design/curriculum/reviews/PLAN-07.ncl
  - design/curriculum/reviews/PLAN-08.ncl
  - design/curriculum/reviews/PLAN-09.ncl
  - design/curriculum/reviews/PLAN-10.ncl
  - design/curriculum/reviews/PLAN-11.ncl
  - design/curriculum/reviews/README.md
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/coverage.ncl
  - design/helpers/render/render_coverage.py
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_operation_levels.py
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
  - wiki/containers/storage.ncl
  - wiki/contracts.ncl
  - wiki/database.ncl
  - wiki/networking.ncl
ordinal: 157000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A prerequisite can affect multiple weeks. Entry assumptions, observations and review limits also need explicit ownership so deleting a weekly file cannot erase an instructor judgment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Shared and course-specific prerequisite edges have canonical owners and retain rationale and source. Local demands remain attached to their activities.
- [x] #2 Entry expectations, assumptions, diagnostics and review boundaries from all eleven weeks remain traceable at the correct scope without a parallel weekly event list.
- [x] #3 Tests verify stable ID matching independent of prose, indirect demands across weeks, unknown evidence and protection of instructor-only material.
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
1. Capture exported judgments and prerequisite edges for parity. Move shared dependencies to wiki terms and SET dependencies to competency expectations.
2. Reference scoped assumptions and private review boundaries from plans, preserving the legacy action loader for TASK-248.
3. Verify ID matching, cross-week paths, unknowns, privacy, export parity and report drift.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved five shared edges to four wiki principles and seven SET edges to competency expectations. Plan imports now own private boundaries and reference named coverage claims under assumptions. The legacy contract accepts actions only. Decision IDs join scoped evidence while prose-only scope remains unverified. The prior eleven exports match the split sources exactly, including all 45 local demands, 19 claims, 169 boundaries, 648 item references and empty entry and diagnostic arrays. Instructor findings retain 628 paths. Revision is unchanged. Regenerated instructor links, readiness input hashes and tool line links.

The initial full pytest run passed 229 tests and exposed 35 isolated plan fixture failures plus an invalid synthetic exercise location. Fixed both and reran all affected suites. All 48 plan tests and 25 coverage, weekly evidence and operation level tests passed, including a new source test. Wiki, plan validation, renderer drift checks, lab README checks and git diff --check passed. No remaining failed tests. The entire suite was not repeated after the targeted reruns.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All eleven plans now retain instructor judgments independently of legacy actions. Prerequisite paths use the wiki and SET expectations, and scoped evidence matches by item and decision ID. Export parity and privacy tests passed. TASK-248 still owns the action loader cutover and retirement of weekly files.
<!-- SECTION:FINAL_SUMMARY:END -->
