---
id: TASK-309
title: Invalidate Nickel exports after symlink swaps and same-size edits
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T15:43:36Z'
updated_date: '2026-12-30T15:47:58Z'
labels:
  - nickel
  - testing
dependencies:
  - TASK-307
references:
  - design/helpers/plans.py
documentation:
  - doc-26
modified_files:
  - design/helpers/plans.py
  - design/helpers/tests/test_nickel_cache.py
type: bug
ordinal: 203000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-307 reproduced stale exports within a single checkout. Reversing two symlinks preserves the set of resolved files and hashes, while restoring the modification time after a same-size edit fools source reuse. Either case can hide a change during validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 After warming the cache and swapping left.ncl and right.ncl symlink targets in place, a regression test observes [9, 8] instead of [8, 9], matching fresh evaluation.
- [x] #2 After a transitive leaf changes from 1 to 7 with identical size and restored nanosecond mtime, a regression test observes 7 from both normal and uncached exports.
- [x] #3 Separate checkouts remain isolated, contract import spelling is preserved and changing an accepting contract to a rejecting one still produces the fresh evaluation error.
- [x] #4 Record the effect on repeated unchanged exports and run the affected Nickel and plan tests.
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
1. Reproduce both stale results against uncached Nickel and cover checkout and contract identity.
2. Hash current bytes and include ordered import targets in each fingerprint.
3. Compare warm export timings and evaluator calls, then run plan and Nickel tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Both regression tests failed on the original code (stale [8, 9] and 1). Fingerprint current bytes on every call because size and mtime can be restored. Cache only import strings by digest, resolving them against each source directory on every traversal and retaining target order to detect swaps. Unreadable dependencies bypass export caching. Absolute checkout and contract spellings stay in the export key.

Warm export benchmark with one warmup per file and nickel_run wrapped to count calls, median of five batches of 30 unchanged exports without an explicit contract. design/registry.ncl went from 5.42 to 6.49 ms per call and PLAN-07/plan.ncl from 4.70 to 6.18 ms. Both versions made zero evaluator calls during all 150 repeats per file. All 11 weekly plan graphs with the plan contract produced fingerprints.

uv run --frozen pytest -q design/helpers/tests/test_nickel_cache.py design/helpers/tests/plans design/helpers/tests/test_labs.py design/helpers/tests/test_registry.py --tb=short passed 99 tests and 191 subtests in 132.21 s. Full suite skipped. git diff --check -- design passed. Repository-wide whitespace check flagged pre-existing backlog/TODO.md line 42. No generated outputs or guides affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Warm exports now match uncached Nickel after symlink swaps and same-size transitive edits with restored timestamps. Tests verify separate checkout evaluations, unchanged cache hits, contract path spelling and matching rejection errors. All 99 targeted tests and 191 subtests passed. Validation adds about 1–1.5 ms per measured warm export and still relies on static import discovery.
<!-- SECTION:FINAL_SUMMARY:END -->
