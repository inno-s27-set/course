---
id: TASK-180
title: Expose exercise specs by ID from Nickel labs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T20:53:03Z'
updated_date: '2026-12-24T20:56:57Z'
labels: []
dependencies: []
modified_files:
  - labs
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/lab/lab.ncl
  - design/helpers/labs.py
  - design/helpers/render_prerequisites.py
  - design/helpers/test_exercises.py
  - design/helpers/test_labs.py
  - design/helpers/test_plans.py
  - design/helpers/test_prerequisites.py
  - design/labs/README.md
  - design/labs/lab.ncl
  - design/model.md
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/review.md
ordinal: 108000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Let weekly plans reuse exercise records through their lab import without knowing exercise paths.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All ten labs export ID-keyed specs and PLAN-07 uses the lab import.
- [x] #2 Validation rejects mismatched IDs and preserves sorted schedules and generated materials.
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
Migrate labs and contract to ID-keyed imports, reuse evaluated specs in Python and PLAN-07, then verify sorted order, ID integrity and generated output.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Labs commit d2a1133 exports specs keyed by EX-NN. Sorting keys preserves the current recommended order and makes field order immaterial. The loader checks each spec ID and reuses evaluated records. Plans 03, 04 and 07 each import their lab once.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Validated 11 plans, ten lab README sets and the fixture, wiki and all nine renderer checks. Of 129 helper tests, 128 passed initially. Corrected one position-dependent test and all eight prerequisite tests passed on rerun. Generated differences are line links and review hashes. The labs commit is local and the course pin is staged.
<!-- SECTION:FINAL_SUMMARY:END -->
