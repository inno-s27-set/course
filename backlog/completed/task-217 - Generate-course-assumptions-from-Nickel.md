---
id: TASK-217
title: Generate course assumptions from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T09:11:23Z'
updated_date: '2026-12-26T09:20:21Z'
labels: []
dependencies: []
ordinal: 166000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Keep the assumption index and records consistent using the competency generation workflow.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All three ASM records and the index render from validated Nickel with existing links intact.
- [x] #2 Generation and freshness checks cover assumptions.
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
Use stable ASM:<key> references and snake_case filenames like competencies. Update inbound links, regenerate dependent catalogues and verify freshness and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Replaced numbered IDs with ASM:<key> and matching snake_case filenames to reuse the competency-style catalogue checks. Updated inbound links in design sources and pages. Old numbered paths have no aliases.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated all three assumptions and the index from validated Nickel using descriptive slugs. Verified all 46 assumption links, seven catalogue freshness checks and git diff --check. Full pytest passed with 206 tests and 139 subtests.
<!-- SECTION:FINAL_SUMMARY:END -->
