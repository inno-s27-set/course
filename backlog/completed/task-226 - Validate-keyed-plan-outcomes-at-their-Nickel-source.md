---
id: TASK-226
title: Validate keyed plan outcomes at their Nickel source
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T16:17:24Z'
updated_date: '2026-12-26T16:21:10Z'
labels: []
dependencies: []
modified_files:
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/tests/plans/test_activities.py
  - design/plans/review.md
  - design/plans/plan/PLAN-03/outcomes.ncl
  - design/plans/plan/PLAN-04/outcomes.ncl
  - design/plans/plan/PLAN-07/outcomes.ncl
ordinal: 149000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly outcome files can be evaluated independently of plan validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Direct exports reject malformed outcome definitions and keys
- [x] #2 Registry and plan identities and teaching order remain intact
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
Share the outcome fields between source and plan contracts. Apply to all three files and test direct exports and downstream use.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the source fields in the plan contract so only evaluated outcomes require IDs. Direct export regression cases passed. NLS resolved explain-count from plan and lab. All 11 plans, renderer, wiki, lab and diff checks passed. pytest passed 223 tests and 205 subtests.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Applied keyed outcome validation to Plans 03, 04 and 07. Generated changes are limited to input revisions. No known outstanding issues.
<!-- SECTION:FINAL_SUMMARY:END -->
