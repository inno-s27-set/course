---
id: TASK-308
title: Measure pytest memory growth and parallel speedup
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T14:07:06Z'
updated_date: '2026-12-30T20:46:19Z'
labels:
  - performance
  - testing
dependencies:
  - TASK-305
  - TASK-306
references:
  - pyproject.toml
documentation:
  - doc-26
  - doc-28
modified_files:
  - pyproject.toml
  - uv.lock
  - backlog/docs/doc-26 - Pytest-runtime-baseline-and-optimization-plan.md
type: spike
ordinal: 202000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Serial pytest used about one core and resident memory reached 10.8 GiB. Additional workers could duplicate expensive state or exhaust available memory.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Record serial memory over time and identify the main contributors or document remaining uncertainty.
- [x] #2 Compare elapsed time, aggregate peak memory and test outcomes for serial and a bounded multiworker run, or document a measured resource limit preventing a safe trial.
- [x] #3 Record a reproducible worker recommendation in doc-26, including when to stay serial and any isolation failures.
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
1. Sample the full serial pytest process tree and correlate RSS growth with tests and evaluator calls.
2. Check headroom and compare a guarded two-worker run with the same selection.
3. Document outcomes, limits and reproduction in doc-26 and verify the record.

4. Follow up with paired PSS and RSS readings from Linux smaps_rollup for both configurations and record the limits of attribution.

5. Apply the requested two-worker default in pytest configuration, lock xdist and verify the full run and serial override.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Discarded an initial partial trace that missed children launched by uv threads. Repeated with all threads sampled every 200 ms and a 3 GiB host reserve. Used temporary xdist 3.9.0 with loadfile to preserve per-file reuse. Matched all 601 unique node IDs and 734 passing subtests in each full run. Verified doc-26 via CLI readback and git diff --check. No code, dependency or generated output changes. Higher worker counts and focused selections were outside this comparison.

Repeated both runs with smaps_rollup. Verified matching test IDs, 601 passes and 734 passing subtests each. Peak PSS and RSS were unchanged when including samples with changing PID sets.

At user request, made two workers with loadfile the default for pytest invocations and added pytest-xdist to dev dependencies. Updated reproduction instructions for the serial override. uv lock --check and git diff --check passed. uv run --locked pytest created two workers and passed 601 tests in 154.76 s. The -n 0 override passed all three Nickel cache tests serially.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Recorded serial growth and two-worker guidance in doc-26. Two workers reduced wall time from 197.73 to 146.75 s with no observed isolation failures. Aggregate peak RSS rose from 4.07 to 7.17 GiB including potentially shared pages. Nickel calls accounted for 3.91 GiB of net serial RSS growth. Allocation ownership and repeatability remain uncertain.

Follow-up PSS peaked at 4.067 GiB serial and 4.994 GiB with two workers (+23%). The original RSS spike did not recur and its PSS remains unknown.

The default now uses the measured two-worker configuration. Use uv run pytest -n 0 for serial execution.
<!-- SECTION:FINAL_SUMMARY:END -->
