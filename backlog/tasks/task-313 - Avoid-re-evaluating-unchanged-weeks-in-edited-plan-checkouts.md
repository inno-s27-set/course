---
id: TASK-313
title: Avoid re-evaluating unchanged weeks in edited plan checkouts
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T16:25:59Z'
updated_date: '2026-12-30T17:15:36Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_validation.py
  - design/helpers/tests/plans/test_activities.py
documentation:
  - doc-27
  - doc-26
modified_files:
  - design/helpers/tests/plans/support.py
  - backlog/docs/doc-27 - Remaining-pytest-bottlenecks-after-fixture-reuse.md
type: enhancement
ordinal: 207000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
After TASK-310, doc-26 counted 72 matching plan outputs across paths. Tests that change a single source can still evaluate all eleven published weeks. Matching output alone cannot establish safe reuse.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 At least one edited-checkout scenario evaluates fewer unchanged weeks and matches a fresh full load for both valid and invalid inputs.
- [x] #2 Changed weeks and affected dependencies receive fresh evaluation, cross-week validation still runs and production cache isolation is preserved.
- [x] #3 Record before and after evaluator counts, timings, isolation checks and serial suite results in doc-27.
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
1. Profile topic and validation tests at a2edb1d with the doc-27 evaluator timer.
2. Give each class a stable temporary path while rebuilding its checkout for every method so the existing source-aware cache can reuse unchanged weeks. Keep all production loading and validation intact.
3. Compare edited plans, import invalidation and cross-week errors against fresh loads, check isolation, rerun paired modules and serial suite, and record results in doc-27.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Recreated the course tree at a stable per-class path. This retains per-test filesystem isolation and lets the existing fingerprint handle edits without relying on matching output or changing production cache identity. Topic and validation tests passed (22 tests, 29 subtests), dropping weekly calls from 78 to 67 and wall time from 56.30 s to 42.32 s in single runs. Valid and invalid imported prerequisites matched fresh eleven-week loads with one evaluation each. Clean reload, separate readings and prerequisite tests, and all three cache tests passed. Coordinator will add results to doc-27 and record the serial run.

PlanTestCase rebuilds the checkout at a stable path within each class and removes it after every test. Production inputs, path-sensitive fingerprinting and validation remain unchanged. This limits reuse to sequential methods in the same class, avoiding cross-checkout equivalence assumptions. Paired topic and validation runs reduced weekly evaluator calls from 78 to 67. A separate probe matched empty-cache results on a valid edit, a forward prerequisite and an imported lecture edit. Each warmed load evaluated only PLAN-01.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Rebuilt each plan checkout at a stable per-class path so unchanged weeks can use the existing source-aware cache. A second paired measurement in doc-27 also found 78 versus 67 weekly evaluations (38.75 s versus 37.53 s). Valid, invalid and imported edits matched fresh full loads. Four isolated tests, three cache tests and the serial suite (554 tests and 734 subtests in 260.63 s) passed. Reuse is limited to methods sharing the class path. No production changes or skipped checks.
<!-- SECTION:FINAL_SUMMARY:END -->
