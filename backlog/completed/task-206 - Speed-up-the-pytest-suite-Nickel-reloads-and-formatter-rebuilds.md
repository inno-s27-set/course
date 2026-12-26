---
id: TASK-206
title: Speed up the pytest suite (Nickel reloads and formatter rebuilds)
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T21:12:16Z'
updated_date: '2026-12-25T21:30:57Z'
labels: []
dependencies: []
references:
  - design/helpers/plans.py
  - design/helpers/labs.py
  - design/helpers/format_views.py
  - design/helpers/test_plans.py
modified_files:
  - design/helpers/plans.py
  - design/helpers/format_views.py
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/helpers/test_briefs.py
  - design/helpers/test_competencies.py
  - design/helpers/test_readiness.py
priority: medium
type: enhancement
ordinal: 152000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The 162-test suite takes 233-268s (measured with --durations=0: test_plans.py 106s/38 tests, test_briefs.py 27s/5, test_tools.py 26s/10, test_competencies.py 19s/15). Profiling shows no giant payloads (largest single Nickel export is the 162kB registry, PLAN-07 plan is 74kB, assembled plans 279kB); the cost is repetition: one load_plans() makes 22 Nickel evaluations (~1.1s real tree, ~1.7s temp copy) with no caching, tests reload plans in setUp and loops, and format_pages re-runs nix build on every call (~2.8s). The subtasks remove those repetitions without weakening any check; parent completes when all subtasks are done and the halved wall time is demonstrated.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Full pytest suite passes with unchanged assertions (no test weakened, skipped, or deleted)
- [x] #2 Suite wall time is at least halved versus the ~233s warm-cache baseline, measured on the same machine
- [x] #3 Slowest tests under --durations=10 are reported in the final summary with before/after numbers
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
1. TASK-206.1: cache Nickel exports and load registry once per load_plans (deep-copy on return)
2. TASK-206.2: stop reloading all plans in test setUp and loop tests
3. TASK-206.3: build markdown formatter once per process in format_views
4. Measure full suite vs ~233s baseline, report slowest tests, finalize parent
Sequential: one sub-agent per subtask, coordinator verifies and commits after each.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
TASK-206.1 done and committed separately; full suite 122.31s after 206.1 alone (baseline ~233s). Starting 206.2 next.

TASK-206.2 done; affected files 101.04s -> ~75s, no assertion lines changed. Starting 206.3 next.

TASK-206.3 done; exactly 1 nix build per process (was per call). Running parent full-suite measurement next.

Subtasks landed sequentially (one sub-agent each, coordinator-verified and committed after each): 206.1 194ce42 cached Nickel exports by source fingerprint in export_nickel (registry 11 evals -> 1, second load_plans 0 evals, deepcopy isolation; suite 122.31s after this alone). 206.2 a6f5274 removed per-test/per-case plan reloads from setUps and loop tests (affected files 101.04s -> ~75s, no assertion lines changed). 206.3 30b33e0 builds the md-format formatter once per process (1 nix build/process, subsequent format_pages 0.7-0.95s vs 2.5-3.9s).
Parent measurement (same machine): uv run pytest -q --durations=10 -> 162 passed, 137 subtests, 86.88s vs ~233s warm-cache baseline (63% reduction, more than halved). Slowest 10 after: test_briefs test_determinism_and_drift 10.19s (was 23s), test_tools test_drift 4.44s (was 14s), test_plans test_lecture_ownership_and_defense 3.11s, test_exercises test_shared_schedule 2.29s, test_labs test_invalid_sources 1.97s, test_plans test_checks_follow_exercises_then_submission_then_quiz 1.63s, wiki test_invalid_investigation_references 1.48s, test_plans test_lecture_guide_and_lab_clock 1.45s, test_plans test_partial_draft 1.44s, wiki test_standalone_build_and_export 1.40s. Before (from task creation profiling): test_plans.py 106s/38, test_briefs.py 27s/5, test_tools.py 26s/10, test_competencies.py 19s/15.
Also verified at parent close: all renderer --check commands (competency records, registry, scope, prerequisites, coverage, revision, competencies, tools, briefs, readiness), wiki/build.py --check, and plans.py (Validated 11 weekly plans) pass with no generated-file changes. No test was weakened, skipped or deleted (206.2 diff contains no assert lines; suite counts unchanged at 162 passed/137 subtests).
Remaining cost is legitimate work: per-test temp copytrees in PlanTests body loads and the treefmt run per format_pages call.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All three subtasks committed sequentially (194ce42, a6f5274, 30b33e0): Nickel exports cached by source fingerprint with deepcopy isolation, test setUps/loops no longer reload all plans per test/case, and the markdown formatter is built once per process. Full suite: 162 passed, 137 subtests in 86.88s vs ~233s warm baseline (more than halved), no assertions weakened/skipped/deleted; slowest test now test_briefs test_determinism_and_drift at 10.19s (was ~23s). All renderer drift checks pass.
<!-- SECTION:FINAL_SUMMARY:END -->
