---
id: TASK-320
title: Measure avoidable work in the ten-lab isolation test
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T19:20:31Z'
updated_date: '2026-12-30T19:47:33Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_labs.py
documentation:
  - doc-28
  - doc-27
modified_files:
  - >-
    backlog/docs/doc-28 -
    Pytest-bottlenecks-after-fixture-reuse-and-instructor-view-changes.md
type: spike
ordinal: 207000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The private instructions test took 7.39 s of the 23.74 s lab group. TASK-312 already shares the initial Lab 7 render.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Quantify setup, evaluation and remaining generation costs per lab without double counting.
- [x] #2 Identify repeated inputs and distinguish them from work needed to check each lab without siblings.
- [x] #3 Record a measured recommendation in doc-28 that retains all ten isolated checks, including evidence if no change is warranted.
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
1. Time each isolated checkout, generator and nested evaluator across three fresh runs.
2. Inspect entry paths and fingerprints for shared inputs and verify all ten isolated checks.
3. Document disjoint costs and a coverage-preserving recommendation in doc-28.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Measured disjoint setup, evaluator, remaining generation and cleanup intervals with a temporary pytest plugin. Three fresh runs each passed one test and ten subtests. All 48 entry digests differed, although five shared dependencies appeared in every fingerprint. Independent exercise exports guard against swapped imports, whose regression also passed separately. Scoped git diff --check passed. No full suite rerun for this documentation-only investigation.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Doc-28 records per-lab timings and recommends retaining every isolated check. Nickel took 6.676 s of the 6.988 s middle run. Checkout setup and cleanup together accounted for under 25 ms. Sharing scheduled results would weaken coverage.
<!-- SECTION:FINAL_SUMMARY:END -->
