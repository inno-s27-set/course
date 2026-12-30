---
id: TASK-311
title: Reuse the unchanged wiki specification across build tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T16:25:56Z'
updated_date: '2026-12-30T16:35:37Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - wiki/test_build.py
  - wiki/build.py
documentation:
  - doc-27
modified_files:
  - wiki/test_build.py
  - backlog/docs/doc-27 - Remaining-pytest-bottlenecks-after-fixture-reuse.md
type: enhancement
ordinal: 205000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
WikiTest.setUp loads the full wiki for all 21 tests. The first four Nickel calls per test took 15.97 s in total, including 15.19 s after the first test.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The unchanged wiki baseline loads once when the module runs together.
- [x] #2 Nested mutations stay local, and edited checkouts still exercise real loading, invalid references and stale bindings.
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
1. Measure wiki module and baseline setup calls and timings.
2. Load once in setUpClass and deep-copy per test, preserving checkout loads.
3. Verify isolation and serial tests, then record measurements in doc-27.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
WikiTest.setUpClass owns the unchanged baseline. A deep copy per method preserves isolation for nested section edits at a small copying cost. A shallow copy would leak those edits. Keeping reuse inside the test class avoids cache invalidation for edited sources. The module passed before and after, with setup calls falling from 84 to 4 and 87 other Nickel calls unchanged. A two-instance probe verified one load and an unchanged baseline and second instance. Namespace, invalid reference, stale registry and title change tests also passed individually.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Loaded the wiki baseline once per WikiTest class and deep-copied it per method. Setup Nickel calls fell from 84 to 4 and module wall time from 22.03 s to 12.16 s in one run each. Isolation and edited checkout checks passed. The serial suite passed 554 tests and 734 subtests in 279.23 s. No checks skipped or generated outputs affected. See doc-27 for methodology and timing limitations.
<!-- SECTION:FINAL_SUMMARY:END -->
