---
id: TASK-319
title: Profile remaining weekly plan evaluations by source
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T19:20:30Z'
updated_date: '2026-12-30T19:43:45Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/plans
documentation:
  - doc-28
  - doc-27
modified_files:
  - >-
    backlog/docs/doc-28 -
    Pytest-bottlenecks-after-fixture-reuse-and-instructor-view-changes.md
type: spike
ordinal: 206000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Plans took 59.28 s after TASK-313. The first shared load contributes to the 9.68 s local briefs test. Lecture ownership took 7.90 s and several edited checkouts took about 5 s each.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Report call counts and elapsed time by test and source for baseline loads, lecture ownership, drafts and edited checkouts.
- [x] #2 Separate necessary invalidations from repeated work using source and import evidence, including checkpoint, topic and prerequisite edits.
- [x] #3 Record the highest-value safe opportunity or evidence against further reuse in doc-28, including a comparison with uncached validation.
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
1. Trace Nickel calls, elapsed time and import fingerprints for six plan tests in their usual order.
2. Repeat with export reuse disabled, checking validation outcomes and edited inputs.
3. Distinguish repeated work from required checks and report an evidence-based recommendation in doc-28.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Traced source digests and ordered imports. Preserved independent lecture exports, the copied labs and cross-week validation. A first class setup hook left the 122-call baseline unchanged. A method setup probe successfully reused the draft path while rebuilding each tree.

All six selected tests passed in fresh processes with the current cache, forced export misses and a temporary shared path. The latter reevaluated only edited PLAN-12 and PLAN-01 in the final two cases. Doc-28 records timings and reproduction. Scoped git diff --check passed. No full suite rerun for this documentation-only spike.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Profiled six weekly plan cases. Forced misses took 342 calls, current caching 122, and a shared temporary path 100. The probe saved 9.6 seconds in one comparison. Check alternate order and isolation before adopting the fixture.
<!-- SECTION:FINAL_SUMMARY:END -->
