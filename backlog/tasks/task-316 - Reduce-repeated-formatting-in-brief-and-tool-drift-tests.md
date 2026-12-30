---
id: TASK-316
title: Reduce repeated formatting in brief and tool drift tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T19:20:26Z'
updated_date: '2026-12-30T19:28:36Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_tools.py
documentation:
  - doc-28
  - doc-27
modified_files:
  - design/helpers/tests/drift.py
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_tools.py
  - design/helpers/tests/test_format_views.py
  - >-
    backlog/docs/doc-28 -
    Pytest-bottlenecks-after-fixture-reuse-and-instructor-view-changes.md
type: enhancement
ordinal: 203000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Brief and tool drift calls took 11.78 s and 5.67 s. The TASK-315 probe in doc-27 saved about 5.7 s across the two medians. It left the tests unchanged.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Identical inputs need at most two formatter launches for briefs and one for tools in the measured scenario, with two independent real brief writes.
- [x] #2 Changed inputs and settings reach the real formatter. Both tests detect stale files and leave them untouched in check mode.
- [x] #3 Report paired launch counts and median call times over three fresh runs per version in doc-28.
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
1. Measure both drift tests with the doc-27 profiler in three fresh processes.
2. Reuse identical formatter batches locally during checks while preserving independent writes. Test changes to content, paths, order and mode.
3. Repeat the profile, run affected tests independently and together, and report in doc-28.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Scoped formatter reuse to each drift test so production behavior is unchanged. The first brief generation stays outside the patch to keep both byte-comparison writes independent. The cache keys include ordered paths, raw text and keyword settings. Identical checks assume stable formatter behavior within one test.

Both cases passed separately and in all six paired profiles. The three affected modules passed together (25 tests, 3 subtests). A real formatter probe confirmed misses on changed text and mode. The regression test also covers path changes, order and returned mapping isolation. Scoped git diff --check passed. Full serial suite deferred to the combined fixture verification after TASK-318.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reduced formatter launches from four to two for briefs and three to one for tools. Both tests still reject and preserve stale files. Doc-28 records three runs per version and the limitations of test-local reuse.
<!-- SECTION:FINAL_SUMMARY:END -->
