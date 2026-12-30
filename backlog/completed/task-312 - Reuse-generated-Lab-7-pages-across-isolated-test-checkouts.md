---
id: TASK-312
title: Reuse generated Lab 7 pages across isolated test checkouts
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T16:25:57Z'
updated_date: '2026-12-30T16:46:11Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_labs.py
  - design/helpers/render/render_lab_readmes.py
documentation:
  - doc-27
modified_files:
  - design/helpers/tests/test_labs.py
  - backlog/docs/doc-27 - Remaining-pytest-bottlenecks-after-fixture-reuse.md
type: enhancement
ordinal: 206000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
LabTests.setUp rewrites imports and generates the same pages for 28 tests. The first lab and two exercise evaluations per test consumed 12.03 s together. Separate rendering of the ten private labs checks a different behavior.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Initial fixture generation runs once across the lab class and each test gets independent writable files with working imports.
- [x] #2 Source edits, swapped imports, drift, release privacy and isolated private lab rendering retain their existing checks.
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
1. Profile LabTests setup and module evaluator calls and time.
2. Render a class template once and copy the checkout with its relative imports and support links for each method.
3. Verify isolation, targeted tests and the serial suite, then record paired measurements in doc-27.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Render once in setUpClass and copy the course tree with symlinks preserved. File copies let tests overwrite pages and sources or unlink design independently. Keeping the path-sensitive export cache unchanged costs some first reads in test bodies and preserves real validation of edits. The module passed both times, with 89 → 8 setup calls and 259 → 205 total calls. A two-instance check and five individual tests passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
LabTests now renders Lab 7 once and copies independent writable checkouts. All existing validation and private lab checks remain. Paired module runs fell from 32.67 s to 25.00 s, with 54 fewer Nickel evaluations. Doc-27 records isolation checks, the single-run timing limitation and the serial pass of 554 tests and 734 subtests. No checks skipped.
<!-- SECTION:FINAL_SUMMARY:END -->
