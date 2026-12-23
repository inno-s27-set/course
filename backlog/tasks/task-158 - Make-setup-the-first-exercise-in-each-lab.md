---
id: TASK-158
title: Make setup the first exercise in each lab
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T08:21:43Z'
updated_date: '2026-12-23T08:27:04Z'
labels: []
dependencies: []
ordinal: 115000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students should verify a working starting state as a scheduled part of practice.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each lab opens with a relevant setup check and preserves existing learning tasks.
- [x] #2 Schedules, generated instructions and course references agree.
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
Adapt existing checks and add missing setup exercises. Preserve budgets and quiz order, update references, regenerate and validate.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Labs 01 and 04 reuse existing opening checks. Lab 10 keeps the supervised quiz first, then checks the workspace. Lab 07 uses 10 minutes from the opening 45 for setup. Other draft labs share investigation budgets. Private labs commit 9644214 excludes the pre-existing staged TODO.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Setup now opens practical work across all ten labs. Updated exercise links, schedules, course records and generated reviews. All 114 design tests passed after rerunning the affected suites, along with renderer checks, lab indexes and Week 7 exercise links. No live classroom rehearsal or app startup was performed. Timing remains provisional.
<!-- SECTION:FINAL_SUMMARY:END -->
