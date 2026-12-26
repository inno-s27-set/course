---
id: TASK-233
title: Target indicator levels in weekly learning outcomes
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T18:11:31Z'
updated_date: '2026-12-26T18:27:29Z'
labels:
  - curriculum
dependencies:
  - TASK-232
references:
  - design/contracts.ncl
  - design/plans
documentation:
  - doc-11
modified_files:
  - design/contracts.ncl
  - design/curriculum/competencies.html
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_registry.py
  - design/model.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/outcomes.ncl
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/outcomes.ncl
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/outcomes.ncl
  - design/plans/review.md
ordinal: 156000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Whole competency targets obscure which actions students should perform in a given situation. One outcome can require different proficiency levels across indicators.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Outcome targets accept nonempty arrays of named level references, including multiple indicators at different levels. Unknown references and duplicate targets fail validation.
- [x] #2 Detailed plans use justified mappings or explicitly identify unresolved legacy targets. Bloom level, criteria, limits and prerequisites retain their meanings.
- [x] #3 Tests and generated reviews show each intended indicator and level while preserving competency groupings.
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
1. Validate named level references against the exported catalogue and retain competency owners for reviews.
2. Map each detailed outcome using its evidence and supplied help, documenting unresolved links.
3. Update review renderers, fixtures and guidance, regenerate and verify outputs and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Validated 11 plans. Compared all 13 detailed outcomes with HEAD, confirming only targets and rationale changed. Verified all 28 indicator/level paths in their weekly Markdown rows and corresponding HTML competency cards. Grouping by owner keeps one mapping per competency even when indicators differ. The trace-vote criterion does not require locating code, so its legacy link remains explicitly unresolved. The changed pair in vary-case calls for Intermediate patch prediction alongside Basic check adaptation.

All 232 tests and 238 subtests passed after updating the progression text assertions. Wiki, plan, renderer drift, lab README and git diff checks passed. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 13 outcomes to 28 named indicator levels. The loader rejects unknown levels and the contract rejects empty or duplicate targets. Weekly and HTML reviews show the levels grouped by competency. Bloom processes, criteria, limits and prerequisites are unchanged. Week 7 trace-vote still lacks evidence for a code-location target. All tests and generated review checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
