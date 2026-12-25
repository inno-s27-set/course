---
id: TASK-187
title: Expose wiki topic documents through a single import per topic
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T05:18:58Z'
updated_date: '2026-12-25T05:22:17Z'
labels: []
dependencies: []
ordinal: 115000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Declare topic IDs in their source documents, reuse imports for term groups, and preserve generated student pages.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Topic references resolve through .id and inconsistent IDs fail validation
- [x] #2 The generated registry imports each topic once and wiki checks pass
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
1. Add document IDs and validate against source paths. 2. Bind topics to documents and reuse them for term groups. 3. Migrate references and verify wiki and design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Both registries expose full documents to preserve .id paths when children appear. Child names must avoid parent document fields. Each of 16 topics is imported once. Verified all 24 generated pages are byte-identical to a clean baseline build. Kept checked-in Markdown unchanged because 22 stale files predate this task.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Declared and validated topic IDs, shared imports, migrated readings and updated documentation. Passed 20 wiki tests, 10 registry tests, design registry check and 37 of 38 plan tests. Reproduced the week-number HTML assertion failure and stale Markdown check on HEAD. Wiki --check passes after generation.
<!-- SECTION:FINAL_SUMMARY:END -->
