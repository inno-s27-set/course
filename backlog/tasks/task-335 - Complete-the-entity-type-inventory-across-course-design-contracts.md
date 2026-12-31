---
id: TASK-335
title: Complete the entity-type inventory across course design contracts
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T15:54:23Z'
updated_date: '2026-12-31T16:16:07Z'
labels:
  - nickel
dependencies: []
references:
  - design/model.md
documentation:
  - doc-31
  - doc-30
modified_files:
  - design/assumptions/assumption.ncl
  - design/constraints/constraint.ncl
  - design/course-decisions/decision.ncl
  - design/curriculum/competencies.ncl
  - design/curriculum/coverage-types.ncl
  - design/helpers/render/render_readiness.py
  - design/helpers/simulate_workload.py
  - design/helpers/tests/test_readiness.py
  - design/model.md
  - design/pain-points/pain-point.ncl
  - design/plans/plan.ncl
  - design/risks/risk.ncl
  - design/studies/ta-workload/scenarios.ncl
  - design/threshold-of-success/tos.ncl
  - design/helpers/tests/test_design_entities.py
ordinal: 170000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Plans and other course catalogues use their own conventions for identity. A documented boundary keeps independently addressable definitions discoverable without tagging arbitrary records containing an ID.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The course model lists the owning contract, identity scope and exported type for each entity family, accounting for plans, curriculum records, assumptions, constraints, risks, pain points, success thresholds and decisions.
- [x] #2 Remaining independently identifiable Nickel definitions outside teaching, assessment, wiki and competency contracts enforce the documented defaults. Exclusions explain which records are projections or property groups.
- [x] #3 Tests cover a valid default and a conflicting type for each additional family. Existing identities, references and rendered outputs are preserved.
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
1. Compare existing exports and inventory independently keyed definitions, including curriculum targets, final criteria, coverage claims and workload scenarios.
2. Enforce types in the owning contracts, document identity scopes and exclusions, and keep generated metadata out of authored readiness inputs and event maps.
3. Test defaults and conflicts, compare full exports and run focused renderer, coverage, workload and catalogue checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The inventory covers all 28 types, including named background claims, weekly targets, final criteria and workload scenarios. Inline background and relationship rows have no independent keys. Workload simulation skips the metadata when reading arrival times. Readiness hashes only authored target fields so the default cannot invalidate a review.

All 85 exports matched after excluding entity-type (136 added tags). Readiness output matched the pre-task render, including the pre-existing Week 1 revision difference from the checked-in report. All six catalogue checks and the workload renderer passed. The coordinator verified byte-identical student and instructor explorer exports and both builds. The initial focused run passed 126 tests and 8 subtests. After separating inline background from named claims, 55 tests and 39 subtests passed across exercises, entity types, readiness and reference exports. The coordinator runs the full suite at the end of the series.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Documented the owning contract and identity scope for each family. Added enforced defaults and conflict tests for eleven additional types. Existing references, rendered pages and workload results are preserved. The unrelated Week 1 readiness drift remains unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
