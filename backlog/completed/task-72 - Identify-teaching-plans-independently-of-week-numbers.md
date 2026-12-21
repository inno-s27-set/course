---
id: TASK-72
title: Identify teaching plans independently of week numbers
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T06:25:38Z'
updated_date: '2026-12-21T06:26:58Z'
labels: []
dependencies: []
ordinal: 33000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The model separates plans from scheduled positions, but WEEK identifiers suggest a fixed teaching order.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Plan sources and references use plans/PLAN-NNN and key
- [x] #2 Generated reviews and tests preserve scheduled week numbers after reordering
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
Migrate plan sources, helpers and links, regenerate the reviews, then check reordering, links and drift.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Preserved key values and evidence IDs to keep references stable. Week numbers remain derived from schedule order. Compared sources and generated reviews against HEAD after normalizing the intended renames.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 11 plans to plans/PLAN-NNN and key. Updated helpers and documentation. All 30 tests, three drift checks and 566 link checks passed. External bookmarks to old paths will need updating.
<!-- SECTION:FINAL_SUMMARY:END -->
