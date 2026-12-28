---
id: TASK-268
title: Resolve Software Project evidence by plan key in curriculum coverage
status: Done
assignee: []
created_date: '2026-12-27T23:21:10Z'
updated_date: '2026-12-27T23:22:15Z'
labels: []
dependencies: []
modified_files:
  - design/curriculum/swp-evidence.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-01/plan.ncl
  - design/plans/plan/PLAN-02/plan.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-05/plan.ncl
  - design/plans/plan/PLAN-06/plan.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/plan/PLAN-08/plan.ncl
  - design/plans/plan/PLAN-09/plan.ncl
  - design/plans/plan/PLAN-10/plan.ncl
  - design/plans/plan/PLAN-11/plan.ncl
  - design/plans/review.md
ordinal: 163000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly plans duplicate the connection to the central Software Project mapping. Keep alignment independent of teaching content so curriculum reviewers can maintain it in one place.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All eleven plan sources omit swp-evidence and the central mapping validates its annotations.
- [x] #2 Coverage resolves evidence by plan key and preserves all existing events and citations.
- [x] #3 Editing guidance and generated tool references reflect the change.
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
Move the Nickel contract to the central mapping, resolve it in weekly coverage and compare the complete event stream before and after.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Central validation keeps the evidence contract in force after removing all eleven imports. Unmapped plan keys contribute no SWP events. Refreshed tool links and weekly review revisions. Ran the focused suites and event comparison, skipping unrelated suites.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Coverage now reads Software Project evidence by plan key. All 546 events matched the prior output, including 16 SWP events across 11 weeks. All 54 focused tests and 7 subtests passed. The tools report check passed. No outstanding follow-ups.
<!-- SECTION:FINAL_SUMMARY:END -->
