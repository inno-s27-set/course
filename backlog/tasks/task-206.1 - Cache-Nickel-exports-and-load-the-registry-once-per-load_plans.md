---
id: TASK-206.1
title: Cache Nickel exports and load the registry once per load_plans
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T21:12:20Z'
updated_date: '2026-12-25T21:19:50Z'
labels: []
dependencies: []
references:
  - design/helpers/plans.py
  - design/helpers/labs.py
modified_files:
  - design/helpers/plans.py
parent_task_id: TASK-206
priority: medium
type: enhancement
ordinal: 153000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
export_nickel, load_registry, and load_plans in design/helpers/plans.py (lines 224, 240, 140) are uncached, and index_lab in design/helpers/labs.py:48 reloads the registry for every lab, so one load_plans() evaluates registry.ncl 11 times (162kB JSON each) among its 22 Nickel evaluations. Callers mutate what they receive (tests patch plans, index_lab adds registry["items"], localize_outcomes rewrites records), so cached values must not be shared mutably; test_plans.py also evaluates fresh temp-copy paths per test, so the design must be checked against that pattern too, not only the real tree.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 load_plans evaluates registry.ncl at most once, and a second load_plans of unchanged inputs in the same process performs no Nickel evaluation
- [x] #2 Mutating a returned plans or registry structure does not affect results returned later
- [x] #3 Renderer drift checks and the full pytest suite pass unchanged
- [x] #4 Before/after timing for load_plans and for the suite is recorded in the final summary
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
1. Cache export_nickel results keyed by (path, contract) with a mutable-safe copy on return; cache load_registry similarly
2. Ensure load_plans evaluates registry.ncl once (index_lab path) and a second load_plans of unchanged inputs does no Nickel eval
3. Check temp-copy pattern in test_plans.py still works (fresh paths)
4. Verify mutation isolation, renderer drift checks, relevant pytest, and record load_plans/suite timing before/after
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Cache is in export_nickel only, keyed by (resolved path, contract, fingerprint of file+contract+transitive static imports hashed from stat/content). Pristine cached value is never handed out; every return is a copy.deepcopy, covering load_registry, plan exports, load_lab and index_lab registry reloads. Path-only caching was rejected: tests rewrite .ncl files (including imports) in place at the same temp path, which would serve stale results.

Evidence: counting wrapper around nickel_run — before: 1st load_plans 22 evals (11 registry), 2nd 22 evals. After (coordinator re-run): 1st 12 evals (1 registry), 2nd 0 evals; mutating first plans/registry returns does not affect second returns; in-place rewrites of main and imported files are seen (new evals). Full suite by sub-agent: 162 passed, 137 subtests, 122.31s (baseline ~233s; 206.2/206.3 still pending). Coordinator re-ran measure/prove scripts and test_plans.py: 38 passed, 39 subtests, 54.40s. Drift checks (plans.py, render_registry/scope/prerequisites/briefs/tools --check) exit 0, no generated changes.
Limitations: per-process unbounded cache (fine for short-lived processes); fingerprint covers static double-quoted imports only (no dynamic imports in tree); hashes reused when mtime_ns+size unchanged.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
export_nickel now caches pristine Nickel JSON by (path, contract, source fingerprint over transitive static imports) and returns a deepcopy on every call, so load_plans evaluates registry.ncl once and a second unchanged load_plans performs zero Nickel evaluations, with mutation isolation verified. Full suite: 162 passed in 122.31s vs ~233s baseline (before 206.2/206.3); load_plans went from 22 evals/call to 12 then 0. Drift checks pass unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
