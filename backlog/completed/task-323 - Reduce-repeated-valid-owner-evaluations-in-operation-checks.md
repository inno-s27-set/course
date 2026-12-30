---
id: TASK-323
title: Reduce repeated valid owner evaluations in operation checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T20:00:25Z'
updated_date: '2026-12-30T20:19:18Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_relationships.py
documentation:
  - doc-28
modified_files:
  - design/helpers/tests/test_operation_checks.py
  - >-
    backlog/docs/doc-28 -
    Pytest-bottlenecks-after-fixture-reuse-and-instructor-view-changes.md
type: enhancement
ordinal: 210000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-321 measured seven identical successful validations per owner in test_only_exercises_and_quizzes_define_checks. The twelve extra calls cost about 0.91 seconds. All 170 expected failures across both modules were distinct, so the opportunity is limited to the valid plan and lab inputs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The 14 owner cases together evaluate each unchanged valid owner once. All 14 forbidden-field edits still reach Nickel and fail for the expected reason.
- [x] #2 Owner cases pass individually, together and in shuffled order with clean inputs after each mutation and no writable files shared across workers.
- [x] #3 Record paired evaluator counts and median timings over three fresh runs per version in doc-28. Both operation modules pass together with all distinct negative cases preserved.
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
1. Measure both operation modules in three fresh processes and inspect owner diagnostics.
2. Reuse worker-private filenames per owner, restoring pristine inputs for each case and matching Nickel rejection messages.
3. Repeat profiling, compare distinct failures, verify individual, shuffled and concurrent worker cases, run the serial suite and record results in doc-28.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The module fixture reserves one pytest temporary directory per worker. Each function writes a valid owner at a stable path before mutating it and removes the file on teardown. This retains the production fingerprint check and avoids keeping a writable mutated input between cases. The plan predicate reports a contract violation. The lab rejection also identifies the forbidden field.

All 14 owner cases passed individually, together and shuffled in two concurrent pytest processes. The workers had disjoint paths and teardown removed each input. Profiling verified two valid owner evaluations and 14 distinct contract rejections together. All six combined runs passed 185 tests with the same 170 distinct failing fingerprints. Doc-28 records both comparisons and timing limitations.

The full serial .venv/bin/python -m pytest -q run passed 601 tests and 734 subtests in 216.21 s. Targeted git diff --check passed. No required checks skipped or generated files changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Worker-private owner paths saved 12 Nickel calls while preserving every negative evaluation. All owner isolation checks, both operation modules and the serial suite passed. The 14-case median fell from 3.437 to 2.151 s. The combined median rose from 22.937 to 23.752 s amid variable timings, so an overall speedup remains unproven.
<!-- SECTION:FINAL_SUMMARY:END -->
