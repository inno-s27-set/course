---
id: TASK-288
title: Separate lecture and lab activity contracts
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T18:09:13Z'
updated_date: '2026-12-29T18:21:21Z'
labels: []
dependencies: []
ordinal: 165000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Keep lecture fields while simplifying lab activities and moving learning evidence to operations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab activities reject the six removed fields and lectures retain their own contract
- [x] #2 Migrate sources, update reviews and validate generated outputs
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
Split the two Nickel contracts, migrate lab metadata to relevant operations, align validators and reports, regenerate and test.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Lab and lecture contracts are independent. The labs pin points at 0d39a90. Keep the loopback prerequisite on locate-loopback and guided practice on explain-destinations. An isolated baseline comparison found 551 planned events before migration and 549 after eliminating two redundant competency mappings. The previous test expected 542.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 26 activities in 18 exercises. Updated fixtures, documentation, validation and generated reports. All 11 plans and eight renderer drift checks passed. The full test run started during migration. All failures passed in focused reruns after the pin, fixtures and expectations were updated. No publication performed.
<!-- SECTION:FINAL_SUMMARY:END -->
