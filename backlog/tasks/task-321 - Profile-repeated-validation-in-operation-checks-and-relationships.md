---
id: TASK-321
title: Profile repeated validation in operation checks and relationships
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T19:20:33Z'
updated_date: '2026-12-30T19:50:41Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_relationships.py
documentation:
  - doc-28
  - doc-27
modified_files:
  - >-
    backlog/docs/doc-28 -
    Pytest-bottlenecks-after-fixture-reuse-and-instructor-view-changes.md
type: spike
ordinal: 208000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Operation checks and relationships took 18.89 s combined. Earlier profiling attributed most time to Nickel, but the current split is unknown.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Measure evaluator counts, evaluator time and remaining time for each module alone and together.
- [x] #2 Distinguish repeated unchanged inputs from intentional contract failures and source changes.
- [x] #3 Record a reproducible recommendation in doc-28 with estimated savings and coverage risks, or explain why reuse is unsafe.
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
1. Profile both modules in separate and combined processes.
2. Compare source digests, import fingerprints and failure outcomes.
3. Report costs, coverage risks and recommendation in doc-28.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Three fresh runs per selection passed 82 checks, 103 relationships and 185 combined tests. Grouped fingerprints only for analysis. All 170 expected failures were distinct, so keep their individual evaluations. Doc-28 records the method, costs and isolation risks. Scoped diff check passed. No full suite rerun for this documentation-only spike.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Measured 215 Nickel calls in 17.006 s of the 19.106 s combined median. Twelve repeated valid owner calls cost about 0.91 s. Consider private owner paths only with mutation and isolation coverage. No cache or test changes.
<!-- SECTION:FINAL_SUMMARY:END -->
