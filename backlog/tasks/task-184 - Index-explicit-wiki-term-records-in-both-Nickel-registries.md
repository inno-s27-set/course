---
id: TASK-184
title: Index explicit wiki term records in both Nickel registries
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T21:50:14Z'
updated_date: '2026-12-24T21:57:39Z'
labels: []
dependencies: []
modified_files:
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render_registry.py
  - design/helpers/test_briefs.py
  - design/helpers/test_labs.py
  - design/helpers/test_plans.py
  - design/helpers/test_registry.py
  - design/plans/plan/PLAN-03/outcomes.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/outcomes.ncl
  - design/plans/plan/PLAN-07/outcomes.ncl
  - design/plans/review.md
  - design/registry.ncl
  - lectures/lecture-03/session.ncl
  - lectures/lecture-04/session.ncl
  - lectures/lecture-07/lecture.ncl
  - lectures/lecture-07/session.ncl
  - wiki/CONTRIBUTING.md
  - wiki/access.ncl
  - wiki/architecture.ncl
  - wiki/backend.ncl
  - wiki/browser.ncl
  - wiki/build.py
  - wiki/catalog.ncl
  - wiki/containers/storage.ncl
  - wiki/contracts.ncl
  - wiki/database.ncl
  - wiki/devshell.ncl
  - wiki/examples/data_loss_after_redeployment.ncl
  - wiki/examples/meal_counts.ncl
  - wiki/examples/stale_release.ncl
  - wiki/examples/unreachable_forecast.ncl
  - wiki/examples/wrong_file.ncl
  - wiki/examples/wrong_temperature.ncl
  - wiki/infrastructure.ncl
  - wiki/integration.ncl
  - wiki/networking.ncl
  - wiki/observability.ncl
  - wiki/python.ncl
  - wiki/quality.ncl
  - wiki/registry.ncl
  - wiki/shell.ncl
  - wiki/ssh.ncl
  - wiki/test_build.py
  - wiki/testing.ncl
ordinal: 112000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Keep identity on each authored term and expose its metadata directly to consumers.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Catalog rejects inconsistent term IDs
- [x] #2 Wiki and course registries expose matching term records and consumers retain ID references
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
Declare and validate term IDs in Nickel. Expose term records in both registries, migrate ID consumers and verify generated content and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
All 54 wiki terms declare IDs. Nickel checks each ID against kind, topic and key. The course registry imports wiki records so metadata stays current. Lab contracts project IDs to keep the pinned checkout compatible. Isolated course builds now need the sibling wiki.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Both registries expose term records. All 146 tests passed across 13 suites, 11 plans validated, and wiki, design and lab output checks passed. Only readiness revisions for weeks 3, 4 and 7 changed among generated Markdown reports.
<!-- SECTION:FINAL_SUMMARY:END -->
