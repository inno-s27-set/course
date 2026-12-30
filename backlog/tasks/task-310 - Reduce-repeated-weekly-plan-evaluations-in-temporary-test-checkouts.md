---
id: TASK-310
title: Reduce repeated weekly plan evaluations in temporary test checkouts
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T15:43:37Z'
updated_date: '2026-12-30T16:01:52Z'
labels:
  - performance
  - testing
dependencies:
  - TASK-307
references:
  - design/helpers/tests/plans/support.py
documentation:
  - doc-26
modified_files:
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_validation.py
  - design/helpers/tests/plans/test_views.py
  - backlog/docs/doc-26 - Pytest-runtime-baseline-and-optimization-plan.md
type: enhancement
ordinal: 204000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-305 already covers tests reading unchanged repository plans. TASK-307 still measured 120 repeated plan.ncl evaluations costing 47.66 seconds in temporary checkouts. This is an upper bound. A shared cache across checkouts failed the swapped-symlink probe, so focus on test fixtures.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Identify which temporary checkout tests account for repeated plan exports and reduce measured duplicate plan evaluations without sharing production cache entries across checkouts.
- [x] #2 Tests that edit or delete sources, imports or contracts still exercise real loading and validation. Mutating one fixture result cannot affect another test.
- [x] #3 Affected tests pass alone and together, and the serial root suite retains existing coverage and outcomes.
- [x] #4 Record comparable before and after plan evaluation counts, evaluator time, serial wall time and peak RSS in doc-26, explaining any regressions.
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
1. Profile serial pytest by test and weekly entry, recording evaluator time, wall time and peak RSS.
2. Reuse a validated pristine draft fixture with deep copies, keeping local edits on load_plans. Test nested isolation.
3. Run affected tests individually and together, compare serial root runs and document measurements in doc-26.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The serial baseline at d01cf96 passed 553 tests and 734 subtests. Five tests each evaluated 12 identical weekly entries. A separate clean checkout now seeds one validated draft snapshot. Deep copies isolate consumers and the topic edit still loads its own source before and after mutation. This avoids relying on cross-checkout import equivalence or modifying production caching.

All seven affected tests passed individually and together. Serial root pytest passed 554 tests and 734 subtests, including the new isolation check. All 43 expected plan evaluator errors remained. Scoped git diff --check passed. The full diff has pre-existing trailing whitespace in backlog/TODO.md, left untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reused a pristine validated partial draft for five tests. Repeated plan evaluations fell from 120 to 72 with production caching unchanged. Doc-26 records the single serial comparison, including 324.78 to 256.08 seconds and 7.25 to 6.56 GiB peak RSS. Remaining repeats include deliberately independent source edits.
<!-- SECTION:FINAL_SUMMARY:END -->
