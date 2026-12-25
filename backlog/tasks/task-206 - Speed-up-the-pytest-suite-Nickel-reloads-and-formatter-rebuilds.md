---
id: TASK-206
title: Speed up the pytest suite (Nickel reloads and formatter rebuilds)
status: In Progress
assignee:
  - '@codex'
created_date: '2026-12-25T21:12:16Z'
updated_date: '2026-12-25T21:28:39Z'
labels: []
dependencies: []
references:
  - design/helpers/plans.py
  - design/helpers/labs.py
  - design/helpers/format_views.py
  - design/helpers/test_plans.py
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
- [ ] #1 Full pytest suite passes with unchanged assertions (no test weakened, skipped, or deleted)
- [ ] #2 Suite wall time is at least halved versus the ~233s warm-cache baseline, measured on the same machine
- [ ] #3 Slowest tests under --durations=10 are reported in the final summary with before/after numbers
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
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
<!-- SECTION:NOTES:END -->
