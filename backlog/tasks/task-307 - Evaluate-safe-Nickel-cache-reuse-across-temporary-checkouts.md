---
id: TASK-307
title: Evaluate safe Nickel cache reuse across temporary checkouts
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T14:07:05Z'
updated_date: '2026-12-30T15:41:01Z'
labels:
  - performance
  - testing
dependencies:
  - TASK-305
  - TASK-306
references:
  - design/helpers/plans.py
documentation:
  - doc-26
modified_files:
  - backlog/docs/doc-26 - Pytest-runtime-baseline-and-optimization-plan.md
type: spike
ordinal: 201000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Absolute paths distinguish otherwise equivalent exports. After fixture reuse, determine whether remaining duplicate evaluations justify changing cache semantics.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Quantify remaining equivalent exports, evaluation time and potential savings on the improved serial suite.
- [x] #2 Probe equivalent copies and divergent relative imports, transitive edits, symlink targets and contracts against uncached results.
- [x] #3 Record a recommendation in doc-26 with correctness risks, memory costs and evidence for retaining or changing the cache.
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
1. Profile serial pytest after both fixture changes, grouping successful evaluations by inputs and confirming output equality. Estimate time and memory impact.
2. Compare cached and uncached exports in temporary trees with divergent dependencies, links and contracts.
3. Document measurements, risks and recommendation in doc-26 and verify the record.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared normal export_nickel, a simulated relative-path/digest cache and forced fresh evaluation (source_fingerprint returning None). Equivalent copies, changed imports, ordinary transitive edits, a retargeted link and contract rejection behaved as expected. Swapping two link targets across checkouts fooled the simulated key. In-place swaps and same-size edits with restored mtime also exposed stale results in the current cache. Kept the production code untouched for this spike.

One instrumented serial root run at 2d51faf passed 550 tests and 734 subtests in 244.69 s wall time with 7.17 GiB peak RSS. Of 1,548 evaluations, 694 cross-checkout repeats matched normalized inputs and raw output and consumed 88.55 s. Recorded the method, memory estimates and probe results in doc-26. Verified the CLI readback and git diff --check for the task and document. No generated files affected. No implementation benchmark or parallel run was needed for this spike.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Documented the serial profile and fresh-evaluation comparisons in doc-26. Retain path isolation because swapped symlinks can defeat normalized fingerprints. Weekly plan repeats alone cost 47.66 s and merit targeted fixture work. The 88.55 s total is an upper bound for this grouping. Existing in-place invalidation gaps remain open.
<!-- SECTION:FINAL_SUMMARY:END -->
