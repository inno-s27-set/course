---
id: TASK-286
title: Centralize routine estimates and compare them with student timings
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T11:28:06Z'
updated_date: '2026-12-29T13:13:34Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/helpers/plans.py
documentation:
  - doc-21
modified_files:
  - labs
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/TA.md
  - design/helpers/fixtures/lab-07/lab/lab.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_lab_readmes.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_labs.py
  - design/labs/README.md
  - design/labs/lab.ncl
  - design/labs/schedule.ncl
  - design/plans/review.md
ordinal: 163000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Repeated 80-minute allocations hide the individual estimates. TASK-93 needs comparable planned and observed times when students try the labs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 One shared definition supplies the four estimates in doc-21. Labs 02–09 include it by default and Labs 01 and 10 explicitly opt out without authored routine-minutes.
- [x] #2 All ten labs retain independent session budgets and exercise estimates. Validation rejects over- and under-allocation and TA timing reflects the applicable routine.
- [x] #3 A documented sample comparison for TASK-93 matches observations by revision and exercise ID or routine activity, preserves estimates and distinguishes incomplete attempts and delays. No live trial is required for this task.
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
1. Use the existing ROUTINE entries to derive timing from a default-on Nickel flag and migrate schedules. 2. Verify both budget errors and TA output across labs. 3. Document a revision-specific TASK-93 comparison and run drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused plans.ROUTINE for both the summed allocation and TA breakdown. The schedule contract applies the default even to raw imports. Retained the derived routine-minutes in resolved views for existing consumers. Migrated all ten labs in local labs commit d897af1 and staged the pin. Documented synthetic TASK-93 matching in design/labs/README.md.

Validated 11 plans, all ten labs and fixture pages, wiki and all design renderer drift checks. Full pytest passed (471 tests, 569 subtests). Focused run including new default and contract assertions passed (28 tests, 98 subtests). Formatting passed. Scoped whitespace checks passed. Unrelated backlog/TODO.md has existing trailing whitespace. No live trial per scope.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Labs 02–09 inherit the four routine estimates. Labs 01 and 10 opt out. Both budget mismatches fail validation and TA pages show applicable timings. The TASK-93 worked example separates revisions, delays and incomplete attempts. All tests and drift checks passed. Live trials remain with TASK-93. Publish labs d897af1 before sharing the new course pin.
<!-- SECTION:FINAL_SUMMARY:END -->
