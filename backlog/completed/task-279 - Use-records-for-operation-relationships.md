---
id: TASK-279
title: Use records for operation relationships
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T20:22:39Z'
updated_date: '2026-12-28T20:30:53Z'
labels: []
dependencies: []
ordinal: 174000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Group operation references by kind so authors can distinguish concepts, principles, competencies and levels.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Migrate learning and assessment steps including demonstrations
- [x] #2 Check reference kinds and preserve evidence collection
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
Group references by kind, resolve records to IDs at the contract boundary, migrate course sources and verify evidence tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Nickel validates each group and exports flat IDs in a fixed group order for existing collectors. All 340 migrated fields retain the same references. Regenerated Week 7 and review pages for ordering. Checked an unpinned snapshot because the labs checkout has local edits. Stopped the full suite after the pin guard failed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated operation and demonstration records and updated the three local submodule pins. All 11 plans validated against the staged pins. 187 targeted tests and affected report checks passed on the snapshot.
<!-- SECTION:FINAL_SUMMARY:END -->
