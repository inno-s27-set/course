---
id: TASK-277
title: Show CompetencyLevel on level references
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T19:13:31Z'
updated_date: '2026-12-28T19:32:18Z'
labels: []
dependencies: []
modified_files:
  - design/competencies/competency.ncl
ordinal: 172000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Keep the hover change scoped to competency levels in the shared indicator schema.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Keep the exported exercise unchanged
- [x] #2 Verify hover for all three competency levels with nls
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
Rename the shared contract and verify hover and exported values.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The shared schema propagates the contract name without per-entry annotations. Reverted the concept prototype changes at user request. Temporary nls probes and the existing navigation test passed, with 7 tests and 18 subtests. Registry and exercise exports matched the originals.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Only the shared Level contract and its three uses were renamed to CompetencyLevel. Verified all ranks with nls.
<!-- SECTION:FINAL_SUMMARY:END -->
