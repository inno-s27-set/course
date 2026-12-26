---
id: TASK-216
title: Generate threshold of success pages and index from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T09:03:18Z'
updated_date: '2026-12-26T09:07:34Z'
labels: []
dependencies: []
ordinal: 165000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Maintain each goal once alongside the other design catalogs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Both goals and index regenerate with CMP-style slug IDs, migrated links and unchanged goal content.
- [x] #2 Checks detect stale output and invalid records.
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
Use TOS:<key> and slug filenames per user request. Reuse catalog generation, migrate references, regenerate dependent pages and verify.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Used cohort_attainment and supported_passes from the risk coverage map to fit the CMP slug convention and reuse the shared catalog renderer. Kept iteration guidance outside the generated table. Compared both pages with HEAD after normalizing IDs, links and notices. Verified goal links and anchors, six catalog drift checks, git diff --check and full pytest (199 tests and 139 subtests passed).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated goal pages and index from Nickel, migrated design links and added contract, drift and link tests. External bookmarks to the numbered paths need updating.
<!-- SECTION:FINAL_SUMMARY:END -->
