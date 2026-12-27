---
id: TASK-267
title: Derive assessed tools from checkpoint and quiz operations
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T22:37:40Z'
updated_date: '2026-12-27T23:16:56Z'
labels:
  - curriculum
  - assessment
dependencies:
  - TASK-265
references:
  - design/helpers/render/render_tools.py
  - design/helpers/render/render_readiness.py
  - assessment
documentation:
  - doc-17
modified_files:
  - assessment
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tools.py
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/review.md
  - labs
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Check-wide tested-tools obscures which action demonstrates proficiency. Lab 03 EX-02 uses curl for the retry and Docker Compose for service comparison. Assessments and readiness reports need this distinction across public exercises and private quizzes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Exercise checks and private quiz operations classify tools at the relevant action. The pinned assessment revision and course exports agree, and private question content stays private.
- [x] #2 Coverage attributes assessed tools to the correct operation. Check summaries deduplicate targets and preserve assessment eligibility, guidance and the distinction between unknown and explicitly empty declarations.
- [x] #3 Tests cover the Lab 03 split, repeated targets, supporting use, missing declarations and paper questions. Regenerated readiness and tool reports account for any changes.
- [x] #4 The check-level tested-tools contract, readers and authoring instructions are retired after migration. Validation detects stale declarations.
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
1. Migrate lab check inventories and private paper questions to operation roles, preserving Lab 04 uncertainty and existing eligibility. Commit submodule changes and stage matching pins.
2. Remove the check-wide contract and fallback, reject stale fields, and update author guidance and regression tests.
3. Compare generated coverage, tools and readiness, run validation and record results.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated 16 exercise checks at labs 43f87ab and 45 paper responses at assessment 8c05d3c. The five samples with known targets retain seven tool/check pairs. Lab 04 still has two incomplete samples because inventories alone cannot establish assessment. Paper operations explicitly declare no targets. Practical summaries show operation IDs, while quiz summaries omit private solution details. Plan validation, lab formatting, and focused tests passed.

Seven redundant incidental mentions disappeared, reducing planned events from 553 to 546. All seven assessed pairs now cite operations and keep their guidance. Weekly tool totals and readiness statuses are unchanged. Wiki, plan validation, 15 renderer drift checks, lab README checks and staged whitespace passed. The first suite run had 379 passes and 10 failures. Nine exercised a transient syntax error during a concurrent Week 1 edit and passed on rerun. The obsolete event count was corrected and the coverage tests passed. Focused runs also covered the added contract and eligibility cases. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Derived tool assessment from solution operations and retired the check-wide field. Updated both submodule pins, authoring guidance, tests and generated reports. All tests passed across the suite and focused reruns. The two Lab 04 samples retain unknown targets pending explicit author decisions.
<!-- SECTION:FINAL_SUMMARY:END -->
