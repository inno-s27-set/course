---
id: TASK-214
title: Generate slug-based pain points from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T08:37:29Z'
updated_date: '2026-12-26T08:50:43Z'
labels: []
dependencies: []
ordinal: 163000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Align historical difficulty records with competency authoring and keep references consistent.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All 16 accounts and their index regenerate from documented Nickel records.
- [x] #2 Active course references resolve using PP slugs.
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
Migrate the accounts using the shared catalogue renderer, regenerate dependent pages, and check content, links and drift.

Review the migration against the original retrospective, preserve entry locations separately from slug IDs, and test incoming course references and regeneration.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the shared catalogue renderer. Kept dated evidence and risk review notes in the guide and removed external file references and numbered mappings. Compared all 16 generated accounts against the originals after normalizing IDs and citations.

Review found that removing the source mapping lost the distinction between two entries numbered 17. Restored entry and heading locations in the Nickel citations and risk review, keeping course links slug-based. Verified all 18 headings against the local retrospective, compared all 16 accounts with their originals, reproduced all pages and the index from scratch, and checked 45 outgoing links including anchors. Added regression coverage for design links and ID mismatches.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 16 accounts and their index to Nickel and updated course references to PP slugs. Restored traceability to all 18 retrospective entries and added a design link regression test. Clean regeneration, renderer and wiki checks, 11 weekly plans, git diff --check, 194 tests and 139 subtests passed. The original retrospective remains local to the planning checkout.
<!-- SECTION:FINAL_SUMMARY:END -->
