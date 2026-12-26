---
id: TASK-207
title: Organize design helper tests by responsibility
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T06:09:18Z'
updated_date: '2026-12-26T06:12:29Z'
labels: []
dependencies: []
ordinal: 156000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Tests are interleaved with helper scripts and the plan suite spans multiple independent concerns.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Helper tests live under design/helpers/tests with focused plan modules.
- [x] #2 Documented commands and fixture paths work and pytest preserves coverage of existing cases.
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
Move helper tests, split plan checks by subject with shared temporary setup, update commands and compare pytest collection and results.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept public fixtures in place for authoring guides. Shared the temporary plan setup across five suites and extracted exercise source data. Verified the same 162 collected names and 142 helper test bodies after normalizing the fixture path. Updated documentation paths resolve. No renderer inputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved helper tests under design/helpers/tests, split the plan suite and updated pytest discovery and guides. Full pytest passed with 162 tests and 137 subtests. git diff --check passed. No outstanding follow-ups.
<!-- SECTION:FINAL_SUMMARY:END -->
