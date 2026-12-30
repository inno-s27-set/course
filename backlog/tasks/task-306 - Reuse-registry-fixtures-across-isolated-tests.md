---
id: TASK-306
title: Reuse registry fixtures across isolated tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T14:06:52Z'
updated_date: '2026-12-30T15:29:23Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_registry.py
documentation:
  - doc-26
modified_files:
  - design/helpers/tests/test_registry.py
type: enhancement
ordinal: 200000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The registry module took 53 seconds. Each of its 14 tests copies inputs and generates a registry, including cases that only read it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Measure setup separately and demonstrate fewer repeated generations and a lower median module runtime.
- [x] #2 Edited inputs remain isolated and generation, drift and invalid binding checks still exercise the intended behavior.
- [x] #3 Registry tests pass alone and in the full root suite with before and after timings recorded.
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
1. Time the unmodified root suite and three isolated registry runs. Measure unittest setup separately.
2. Generate one temporary baseline per class and copy it for each test to preserve isolated edits. Keep explicit generation and drift checks.
3. Repeat timings and validate the registry tests alone and in the root suite. Record results and tradeoffs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Generate a temporary template once in setUpClass and copy its full tree for every test. This retains independent paths even for read-only cases at a small copy cost. No production cache changes or shared writable files. A separate perf_counter probe ran class setup and 14 individual setups once per version, counting calls to generate. Setup fell from 14 generations in 23.347 s to one in 1.837 s (1.740 s class setup, 0.097 s individual setups combined). After each setup the probe overwrote the wiki source, competency index and both generated files, verified cleanup and checked the next copy was clean.

Compared f197500 with the fixture change on the same machine using serial uv run --frozen pytest and doc-26 JUnit settings. Three isolated wall times before were 36.92, 44.39, 37.12 s and after were 20.34, 18.64, 18.53 s. Median JUnit totals fell from 36.709 to 18.312 s. Median peak RSS fell from 1,852,636 to 972,776 KiB. All six runs passed 14 tests and 9 subtests, including explicit regeneration, stale output and invalid reference cases. One root run per version passed 550 tests and 734 subtests each. Wall time was 260.65 vs 263.35 s, registry JUnit time 29.750 vs 15.283 s, peak RSS 8,393,604 vs 7,514,400 KiB. All paired JUnit identities matched with zero skips. git diff --check passed for design. No generated output or documentation affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated the registry once per class and copied it into isolated test directories. Median isolated wall time fell from 37.12 to 18.64 s. Isolation checks and all root tests passed. Registry time also fell within the full suite, though the single root comparison showed no overall speedup.
<!-- SECTION:FINAL_SUMMARY:END -->
