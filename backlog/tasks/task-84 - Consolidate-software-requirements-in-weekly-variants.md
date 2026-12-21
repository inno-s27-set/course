---
id: TASK-84
title: Consolidate software requirements in weekly variants
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T11:00:48Z'
updated_date: '2026-12-21T11:01:59Z'
labels: []
dependencies: []
ordinal: 45000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The SW parent layer duplicates shared context and splits weekly readiness checks.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Weekly records under software-variants/sv cover application and environment requirements without SW parents
- [x] #2 Links, generated guides and helper tests reflect the new structure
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
Move the catalogue, update helpers, put scheduled checks in weekly variants and link unscheduled exercises to the full pilot. Regenerate and validate.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Only PLAN-003 and PLAN-004 explicitly schedule exercises. Preserved other environment rehearsals alongside the full pilot assessments to avoid assigning draft exercises to weeks. Shared VM evidence lives in the index.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed SW parents and migrated all 11 weekly variants to design/software-variants/sv. Updated generated guides, links and tooling. All 38 tests, three drift checks, 171 local reference checks and git diff --check passed. No lab builds were tested or readiness claims upgraded.
<!-- SECTION:FINAL_SUMMARY:END -->
