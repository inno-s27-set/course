---
id: TASK-322
title: Reuse unchanged weeks across draft, topic and prerequisite tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T20:00:23Z'
updated_date: '2026-12-30T20:11:34Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_validation.py
documentation:
  - doc-28
modified_files:
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_validation.py
  - >-
    backlog/docs/doc-28 -
    Pytest-bottlenecks-after-fixture-reuse-and-instructor-view-changes.md
type: enhancement
ordinal: 209000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-319 found repeated weekly exports across three independently rebuilt checkouts. A temporary probe cut the six-case selection from 122 to 100 Nickel calls and saved 9.6 seconds in one run. The remaining risk is that an edited tree or cached result could leak between tests.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The six-case selection in doc-28 performs fewer unchanged weekly evaluations. Record paired call counts and median wall times from three fresh processes per version in doc-28.
- [x] #2 Edits to PLAN-12, the PLAN-01 prerequisite and the imported Lab 7 checkpoint still trigger evaluation and the expected validation outcomes. Independent lecture and lab comparisons remain intact.
- [x] #3 Affected cases pass alone, together and in a different order. Verify clean checkouts after edits and isolation for nested loads and separate workers without changing production cache semantics.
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
1. Profile the doc-28 six tests in three fresh processes at dc91725 and repeat after the fixture change.
2. Reserve a worker-local checkout for the draft baseline, topics and validation, rebuilding files per use with a private fallback for nested loads. Keep independent lab and lecture exports.
3. Test cleanup and nesting, probe concurrent workers, run alone, together, reordered and in the serial suite, and record results in doc-28.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
All three baseline runs passed with 122 calls, 58 under the weekly contract. The checkout helper reserves a stable path with mkdir, rebuilds files per use, and uses a private directory if already occupied. Only topics and validation opt into the draft path. The nested checkout regression passed. A two-process probe forked after warming the workspace and verified distinct paths, simultaneous edits and pristine copies on reuse.

The six-case selection passed three times with 100 calls, 36 weekly, reducing median wall time from 42.889 to 40.359 s. See doc-28 for the raw times. Fingerprints confirmed changes to the named-volume draft, forward prerequisite and Lab 7 exercise 4. The independent lecture and lab comparison retained 30 exports. A cold nested draft loaded successfully while the outer PLAN-01 was invalid and left it untouched. Explicit per-process cleanup removed a ResourceWarning seen with implicit shutdown cleanup.

All six tests passed individually and together in reverse order. A fresh checkout after mutation restored the original PLAN-01. No production cache changes were required.

The full serial .venv/bin/python -m pytest -q run passed 601 tests and 734 subtests in 257.87 s. The targeted git diff --check passed. No required checks skipped or generated file changes.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Rebuilt topic, prerequisite and draft fixtures at a worker-private path. Unchanged inputs reused 22 weekly evaluations while edits still reached Nickel and cross-week validation. All six cases passed separately, together and reversed, and the full suite passed. Nested loads use private directories and may save fewer calls in other orders. See doc-28 for timing variability.
<!-- SECTION:FINAL_SUMMARY:END -->
