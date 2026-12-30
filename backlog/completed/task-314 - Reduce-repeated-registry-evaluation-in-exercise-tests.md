---
id: TASK-314
title: Reduce repeated registry evaluation in exercise tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T16:26:00Z'
updated_date: '2026-12-30T17:22:08Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_exercises.py
  - design/helpers/plans.py
documentation:
  - doc-27
modified_files:
  - design/helpers/tests/test_exercises.py
  - backlog/docs/doc-27 - Remaining-pytest-bottlenecks-after-fixture-reuse.md
type: enhancement
ordinal: 208000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
ExerciseTests creates a registry wrapper for each temporary course. The profile measured 18 registry evaluations taking 10.27 s in this module.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Unchanged registry evaluations decrease across the module while each exercise and schedule remains independently editable.
- [x] #2 A regression test verifies that a changed registry or imported dependency is observed and cannot affect another checkout.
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
1. Measure registry and total Nickel evaluations in the exercise module at 9a5e823.
2. Recreate the temporary course at a stable per-class path to reuse verified exports. Add regression coverage for local registry edits and checkout isolation.
3. Compare the same tests and the expanded module, run the serial suite, and record results in doc-27.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
ExerciseTests rebuilds its course in a class-specific temporary directory before each method. Keeping the wrapper writable and the path stable lets the existing cache verify current sources without changing production cache keys or linking edits to the repository. The original 19 tests and 39 subtests passed with 19 then 2 registry calls. The new test passed alone and in the expanded module with two additional evaluations after registry and import edits.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reused the exercise checkout path within one class while recreating every file for each method. Registry evaluations fell from 19 to 2 for the original tests and reached 4 with the new registry and import regression. The standalone regression, expanded module and serial suite (555 tests and 734 subtests in 202.93 s) passed. See doc-27 for timings. Reuse is limited to sequential methods within the class. No checks skipped.
<!-- SECTION:FINAL_SUMMARY:END -->
