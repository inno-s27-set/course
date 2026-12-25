---
id: TASK-160
title: Make independent exercises the unit of lab planning
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T09:30:05Z'
updated_date: '2026-12-23T09:52:51Z'
labels: []
dependencies: []
ordinal: 88000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students should be able to start each problem independently. Separate investigation records and lab plans split ownership of teaching material and scheduling.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab specs order exercise IDs and exercises own problems, starting conditions and budgets
- [x] #2 Reports and lab builds derive from lab and exercise specs without standalone lab plans or investigations
- [x] #3 Teaching material is retained and documentation and tests cover independent exercises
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
1. Flatten lab schedules and move budgets, starting states and teaching material into exercises.
2. Derive weekly reports from those specs and update references and fixtures.
3. Regenerate pages, run validation and document the migration.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Pinned labs b654380. Lab specs order local IDs and own shared setup, while exercise specs hold starting conditions, budgets and teaching evidence. Reports keep drafts visible even when other exercises already have activities. The loader checks the shared 80-minute routine or zero for a fully itemized session. Checked all 38 exercise titles and budgets against weekly guides and briefs. Each of the ten labs totals 180 minutes.

Validated all 11 plans, 13 helper suites, ten generated design checks and student README drift for ten labs plus the public fixture. Lecture 07 rebuilt byte-for-byte with SOURCE_DATE_EPOCH=315532800. Offline link and heading checks passed for changed pages and exercise instructions. In the broader scan, checked three GitHub line targets directly and validated the rendered HTML in place of its source template. External URLs and live classroom timings were not tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Replaced separate lab plans and investigations with ordered independent exercises and regenerated the course reports. Tests cover local prerequisites, mixed draft and implemented schedules, budgets and release safeguards. Rehearse timings separately and implement the software and fixtures for 34 drafts across nine labs.
<!-- SECTION:FINAL_SUMMARY:END -->
