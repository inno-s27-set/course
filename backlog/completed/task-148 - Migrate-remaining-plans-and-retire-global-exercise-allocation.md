---
id: TASK-148
title: Migrate remaining plans and retire global exercise allocation
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T21:50:37Z'
updated_date: '2026-12-23T09:13:32Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-147
references:
  - design/plans/README.md
  - design/helpers/README.md
  - design/curriculum/week-7.md
documentation:
  - doc-6
modified_files:
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render_scope.py
  - design/helpers/test_plans.py
  - design/plans/README.md
  - design/plans/plan/PLAN-001/plan.ncl
  - design/plans/plan/PLAN-002/plan.ncl
  - design/plans/plan/PLAN-003/plan.ncl
  - design/plans/plan/PLAN-004/plan.ncl
  - design/plans/plan/PLAN-005/plan.ncl
  - design/plans/plan/PLAN-006/plan.ncl
  - design/plans/plan/PLAN-008/plan.ncl
  - design/plans/plan/PLAN-009/plan.ncl
  - design/plans/plan/PLAN-010/plan.ncl
  - design/plans/review.md
  - lectures/lecture-01/session.ncl
  - lectures/lecture-02/session.ncl
  - lectures/lecture-03/session.ncl
  - lectures/lecture-04/session.ncl
  - lectures/lecture-05/session.ncl
  - lectures/lecture-06/session.ncl
  - lectures/lecture-08/session.ncl
  - lectures/lecture-09/session.ncl
  - lectures/lecture-10/session.ncl
  - design/helpers/fixtures/lab-07/lab/lab.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/test_labs.py
  - labs/README.md
ordinal: 105000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The pilot leaves other plans, proposals and author guidance using the old ownership rules. Follow-up week design tasks need one consistent authoring model.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Remaining existing lecture and lab schedules move to their owning specs. Summary weeks and the defense retain explicit scope without inventing implementations or coverage.
- [x] #2 Preserve proposal rationale and historical mappings, update active references and remove global EX allocation and legacy readers once no live records depend on them.
- [x] #3 Author guidance, model diagrams and generated indexes agree. Full and course-only validation compare coverage, timing and links with the pre-migration baseline and explain any changes.
- [x] #4 Move the public lab fixture from labs/example/ to design/helpers/fixtures/ and remove the old path. Update tests, commands and documentation so course-only validation still exercises the lab contracts without private repository access.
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
Handle independent criterion 4 early at user request. Move the fixture, rebase imports for the temporary test checkouts and verify both layouts. Leave the migration pending TASK-147.

Retire design EX per user request. Compare existing lab sources, preserve cross-exercise prerequisites and proposal notes, switch reports and tests to lab sources, then verify coverage and links. Leave unrelated pilot criteria open.

Review the staged retirement, enforce pinned inputs for reports and test drift through the shared loader. Recheck public validation and generated outputs.

Move the nine remaining lecture records into public sessions, keeping Week 3 outcome alignment in PLAN-003. Preserve summary scope and the course-owned defense. Compare all resolved plans, test course-only validation and regenerate reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved the example to design/helpers/fixtures/lab-07 and updated the lab guide. Test copies adjust Nickel imports for pinned checkout paths. The documented validator and four lab tests passed, including equivalence of both layouts. No active references to the old path remain. Criteria 1–3 still await TASK-147.

Retired the design EX catalogue, contract and renderer. Labs c6ea1db maps EX-001 and EX-002 to investigation-2 in LAB-03 and LAB-04. EX-015, EX-006, EX-013 and EX-014 map to LAB-07/EX-01 through EX-04 in that order, including setup. Preserved cross-exercise outcome dependencies in lab-07/lab/plan.ncl. Proposals EX-003, 004, 005, 007, 008, 009, 010, 011 and 012 moved respectively to the observability, integration, backend, browser, security, testing, architecture, quality and database topic guides. They add no coverage. All 11 normalized plans match the previous schedules, activities, capabilities, outcomes and checks. All 109 tests, renderer drift checks, lab README checks and changed document links passed. The isolated public copy validated sessions and the fixture, with only the private checkout test skipped. Remaining lecture migration and TASK-147 pilot review are outside the requested EX retirement.

Review found that weekly renderers bypassed checkout validation and mixed lab schedules lost draft teaching evidence. Moved pin and Nickel drift checks into load_plans and expanded shared teaching once per draft investigation in schedule order. Added regression tests. All 110 tests and six weekly renderer drift checks passed. Isolated public sessions and fixture checks passed with the private checkout test skipped. Criterion 1 remains pending TASK-147.

Moved nine lecture records into public sessions. Eight summaries omit activities so unknown detail stays unknown. PLAN-003 aligns four activity IDs to outcomes. All 11 resolved plans matched the saved baseline exactly. Generated changes are session links, shifted tool source lines and nine input revisions. All 112 tests, ten renderer checks, lab README checks and 54 changed-line link targets passed. An isolated course copy validated sessions and the fixture with only the private checkout test skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Weeks 1–10 now compose public lecture sessions and pinned lab schedules. Course plans retain outcome alignment, checks and the Week 11 defense. Historical EX mappings and proposal rationale are preserved, and the public fixture supports course-only validation. All 112 tests passed with unchanged resolved timing and coverage. Private lab evidence still requires the pinned checkout.
<!-- SECTION:FINAL_SUMMARY:END -->
