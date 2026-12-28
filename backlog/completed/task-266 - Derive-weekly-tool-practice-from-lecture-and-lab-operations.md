---
id: TASK-266
title: Derive weekly tool practice from lecture and lab operations
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T22:37:39Z'
updated_date: '2026-12-27T23:03:24Z'
labels:
  - curriculum
dependencies:
  - TASK-265
references:
  - design/plans/plan
  - design/helpers/tests/test_weekly_evidence.py
documentation:
  - doc-17
modified_files:
  - design/coverage.md
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_tools.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-01/plan.ncl
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-02/plan.ncl
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/review.md
  - design/revision.md
  - labs
  - lectures
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
PLAN-01 and PLAN-02 duplicate eight guided tool procedures in weekly practice-evidence. Move responsibility for those claims to the actions students perform while preserving supplemental evidence that has no equivalent operation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lecture and lab activity operations classify tool use by instructional purpose. Any newly credited practice beyond the eight existing claims has a documented basis.
- [x] #2 PLAN-01 has no practice-evidence. Each of the eight former tool claims across weeks 1 and 2 is traceable once to the correct action with equivalent guidance, procedure, scope and citation. The Docker probe earns no practice credit.
- [x] #3 The PLAN-02 communication claim and PLAN-05 unresolved match retain their timing, support and resolution status. Remove the schema field only if all remaining uses are accounted for elsewhere.
- [x] #4 Regression tests and regenerated coverage and preparation reports verify the migration and explain any changes in timing or credit.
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
1. Inventory scheduled actions and verify the eight cited procedures against student instructions.
2. Classify activity tools, transfer the procedures to their operations and keep supplemental evidence.
3. Test real schedules and compare regenerated reports for timing and credit changes.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Classified 99 activities’ operations across labs and lectures. The eight cited procedures now inherit their operation timing and support. Their former incidental mentions and weekly rows collapse to eight practice events, reducing planned events from 561 to 553. Kept both week-end claims because neither has equivalent scheduled evidence. The Docker availability probe remains incidental.

The helper guide documents 23 additional procedure opportunities. Week 3 has ten guided Compose actions and one curl retry. Week 4 has three SSH and four OpenObserve actions. Week 7 has three independent psql lookups or captures and two guided query comparisons. Seven targeted assumptions remain demands only. The 30 additional demand paths bring coverage from 332 to 362, with three more OK paths from earlier SSH demonstrations and 27 more unknown. Readiness changes are input revisions only. Checkpoint and quiz classifications remain unchanged.

Validation covered all 387 tests across runs. The original suite passed 375 and all eight stale expectations passed after updating and rerunning them. The focused evidence run passed 42 tests including four new regressions. All 11 plans, renderer drift checks, wiki build check, lab README checks, formatting and staged whitespace checks passed. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved eight guided tool claims to their cited actions, preserved both supplemental claims, classified activity tools and regenerated the reports. Verified 31 practice events and seven assumptions across 99 operations. Local labs and lectures commits must be published before others can fetch the updated pins.
<!-- SECTION:FINAL_SUMMARY:END -->
