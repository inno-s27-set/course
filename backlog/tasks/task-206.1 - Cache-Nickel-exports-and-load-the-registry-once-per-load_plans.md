---
id: TASK-206.1
title: Cache Nickel exports and load the registry once per load_plans
status: To Do
assignee: []
created_date: '2026-12-25T21:12:20Z'
labels: []
dependencies: []
references:
  - design/helpers/plans.py
  - design/helpers/labs.py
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
- [ ] #1 load_plans evaluates registry.ncl at most once, and a second load_plans of unchanged inputs in the same process performs no Nickel evaluation
- [ ] #2 Mutating a returned plans or registry structure does not affect results returned later
- [ ] #3 Renderer drift checks and the full pytest suite pass unchanged
- [ ] #4 Before/after timing for load_plans and for the suite is recorded in the final summary
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
