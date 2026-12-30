---
id: TASK-318
title: Reduce repeated evaluation in competency record tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T19:20:29Z'
updated_date: '2026-12-30T19:37:57Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_competency_records.py
documentation:
  - doc-28
  - doc-27
modified_files:
  - design/helpers/tests/test_competency_records.py
  - >-
    backlog/docs/doc-28 -
    Pytest-bottlenecks-after-fixture-reuse-and-instructor-view-changes.md
type: enhancement
ordinal: 205000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Competency record tests took 14.96 s. Each method creates a fresh competency tree, including unchanged records.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Record paired evaluator counts and module times in doc-28 showing fewer evaluations of unchanged records.
- [x] #2 Invalid indicators and changed sources still trigger contract or drift errors, and check mode preserves stale files.
- [x] #3 An isolated edit cannot affect a subsequent test. Verify affected cases alone and together.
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
1. Profile the unchanged test module three times and distinguish unchanged record evaluations from edits.
2. Rebuild a private tree at a stable class path. Verify clean copies and preserved stale views.
3. Repeat paired measurements, run affected tests separately and together and document results in doc-28.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Rebuild every writable file at a stable class path so the existing export cache can check source and import fingerprints. Methods need exclusive use of their class directory. No production change or extra cache was needed.

All 18 methods passed individually and together with 63 subtests. A new isolation case checks source edits and a deleted page across checkouts. Check mode preserved stale competency pages, index and expectations. Three profiles per version passed the same 17 tests, including all 36 indicator contract subtests. Scoped git diff --check passed. The parent agent handles full serial verification for TASK-316 through TASK-318.

Full serial verification for TASK-316 through TASK-318 passed 600 tests and 734 subtests in 228.59 s (.venv/bin/python -m pytest -q --durations=15). This single run overlapped targeted checks and is not a paired performance comparison.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reduced unchanged Nickel evaluations from 217 to 22 while retaining all 76 edited or renamed evaluations. Median module wall time fell from 14.597 to 4.483 seconds. Doc-28 records timings and reproduction instructions.
<!-- SECTION:FINAL_SUMMARY:END -->
