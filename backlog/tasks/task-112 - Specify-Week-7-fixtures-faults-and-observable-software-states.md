---
id: TASK-112
title: Specify Week 7 fixtures, faults and observable software states
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:36:17Z'
updated_date: '2026-12-22T08:15:43Z'
labels:
  - curriculum
dependencies:
  - TASK-110
references:
  - design/software-variants/sv/SV-007.md
documentation:
  - doc-3
modified_files:
  - design/helpers/plans.py
  - design/helpers/render_scope.py
  - design/helpers/test_plans.py
  - design/plans/plan/PLAN-007/plan.toml
  - design/software-variants/README.md
  - design/software-variants/sv/SV-007.md
  - design/curriculum/tools.md
ordinal: 73000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The weekly scope needs to distinguish a working reference from two faults and staged repairs even when final tallies coincide. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 SV-007 identifies fixtures, transitions, reset, observations, constraints, hidden details and acceptance scenarios for each required state.
- [x] #2 Each scheduled activity and check resolves to its required state and observations or explicitly needs no software. Broken references fail validation.
- [x] #3 The working, 3/0, 2/0 and repaired states retain identity and control observations. Capability support remains unverified until tested.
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
1. Define local fixtures, faults, states, transitions and observations in SV-007 frontmatter. 2. Reference scenarios from scheduled activities and checks, validate references and state continuity in the shared loader. 3. Exercise broken references and replay expectations and run design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
SV-007 owns local acceptance scenarios. The plan references them for all 25 scheduled activities and checks or explains paper work. Consecutive steps reuse a scenario. Checks may cite saved observations without redeploying. The shared loader rejects dangling IDs and impossible sequencing. Expected observations remain unverified until a build is tested. All three design renders and drift checks passed, with only generated Week 7 tool source lines moving. All 54 tests passed (28 plan, 14 competency, 9 tool, 3 workload). git diff --check -- design passed. Repository-wide diff check flags pre-existing whitespace in syllabus.md:208. No private build was run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Specified Week 7 fixtures, staged repairs and expected observations. Independent review confirmed all 25 mappings and rejection of nine invalid inputs. All 54 tests and three drift checks passed. Actual capability support remains unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
