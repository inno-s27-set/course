---
id: TASK-305
title: Reuse unchanged weekly plans across tests
status: In Progress
assignee:
  - '@codex'
created_date: '2026-12-30T14:06:51Z'
updated_date: '2026-12-30T14:42:18Z'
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
- [ ] #1 Read-only cases perform fewer Nickel evaluations and the plan group has a lower median runtime using the doc-26 comparison.
- [ ] #2 Source edits and mutations of returned plans stay isolated in individual and combined test runs.
- [ ] #3 The full root suite passes with coverage preserved and before and after timings recorded.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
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
<!-- SECTION:NOTES:END -->
