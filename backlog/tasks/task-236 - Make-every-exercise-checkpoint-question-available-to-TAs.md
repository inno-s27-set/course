---
id: TASK-236
title: Make every exercise checkpoint question available to TAs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T20:58:57Z'
updated_date: '2026-12-26T21:01:14Z'
labels: []
dependencies: []
ordinal: 159000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Practice-only labels encourage students to skip questions. Align assessment policy and displayed guidance with one checkpoint at exercise end.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Any published checkpoint question may be asked, with no change to required visits.
- [x] #2 Student and instructor guidance remove the practice-only distinction.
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
Update the agreed policy, TA guidance and generated schedule labels. Regenerate and check affected outputs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Removed practice-only labels so every published question is worth preparing. Retained two demonstrations and the current activity references for reporting. Verified both renderers, both working tree diffs and plan tests (48 passed, 73 subtests). Full suite not run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Updated exercise checkpoint policy, TA guidance, schedules and competency report. No migration of Nickel IDs or new question banks in this policy change.
<!-- SECTION:FINAL_SUMMARY:END -->
