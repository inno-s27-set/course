---
id: TASK-305
title: Reuse unchanged weekly plans across tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T14:06:51Z'
updated_date: '2026-12-30T15:14:42Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/plans/support.py
  - design/helpers/plans.py
documentation:
  - doc-26
modified_files:
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_validation.py
  - design/helpers/tests/plans/test_views.py
type: enhancement
ordinal: 199000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly plan tests took 210 seconds. Fresh paths can trigger repeated Nickel evaluation of all 11 weeks even when tests read identical inputs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Read-only cases perform fewer Nickel evaluations and the plan group has a lower median runtime using the doc-26 comparison.
- [x] #2 Source edits and mutations of returned plans stay isolated in individual and combined test runs.
- [x] #3 The full root suite passes with coverage preserved and before and after timings recorded.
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
1. Repeat doc-26 root timings and profile the activity sample separately.
2. Give unchanged-source cases deep copies of a single validated register. Retain temporary checkouts and direct loads for source changes.
3. Verify isolation alone and together, repeat profiling and root timings, and compare JUnit group totals and outcomes.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Unchanged-source cases now deep-copy one validated repository register per process. Source-changing cases retain temporary checkouts and direct loads. Production cache behavior is unchanged. At d59a610 the first root baseline passed 549 tests and 734 subtests in 371.00s pytest time, with 198.173s for plans. Stopped repeat timing per user request for a shorter turnaround. After the change the three doc-26 activity cases plus the new nested mutation and deleted-source regression passed together in 14.09s (4 tests, 6 subtests). git diff --check passed for design. Separate isolation run, Nickel profiling, repeated medians and post-change full suite still pending.

At bd271b0 the isolation regression passed alone in 5.24s. The separate doc-26 cProfile sample passed 3 tests and 6 subtests in 11.00s with 48 nickel.run calls taking 8.936s, down from 70 calls in doc-26. Repeated root comparisons and post-change suite verification remain open.

Final doc-26 comparison on the same machine with two alternating serial root runs per version. Baseline d59a610 used a temporary checkout with local pinned labs, lectures and assessment checkouts and links to the remaining pinned submodules. Optimized bd271b0 plus the one-line test_views.py fix used the working checkout. The first optimized attempt exposed a missing load_plans import in test_draft_schedule_keeps_checkpoints. It reads unchanged sources, so it now uses unchanged_plans and passed individually. Excluded that failed run, an interrupted baseline with conflicting linked Nickel contracts, and earlier exploratory timings.

Baseline wall times were 424.239 and 395.396 s (median 409.817), with 206.438 and 216.265 s in weekly-plan JUnit cases (median 211.352). Optimized wall times were 254.536 and 308.932 s (median 281.734), with 80.808 and 98.913 s for plans (median 89.861). Median child-process peak RSS was 12.41 vs 8.00 GiB. Both baseline runs passed 549 tests and both optimized runs passed 550, each with 734 passing subtests. JUnit identities matched exactly apart from the added isolation regression. No skips. Separate activity profiles confirmed 70 vs 48 Nickel calls. git diff --check passed for design. No generated output changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reused a validated register for unchanged weekly plans, deep-copying results and retaining fresh loads for source edits. Isolation passed alone and together. Median weekly-plan time fell 57.5% and root wall time fell 31.3% across two runs per version. All original tests passed with one regression added. Timings vary with machine load. Broader cache reuse and parallel memory behavior remain separate investigations.
<!-- SECTION:FINAL_SUMMARY:END -->
