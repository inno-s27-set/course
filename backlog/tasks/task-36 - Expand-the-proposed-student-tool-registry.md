---
id: TASK-36
title: Expand the proposed student tool registry
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T18:00:22Z'
updated_date: '2026-12-20T18:02:09Z'
labels: []
dependencies: []
ordinal: 36000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Designers need a broad inventory to prune as exercises settle, including staff-managed services.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Registry distinguishes direct use, setup, supplied commands and recognition with examples and links.
- [x] #2 Operation links and design checks pass.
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
Group proposed tools by student use, document setup and recognition, link operations and verify the catalogue and generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept staff-managed names separate to preserve the operation-based tool definition. Grouped supplied commands separately so running Poe does not imply task authoring. Verified index coverage and reciprocal links for 31 tools and 16 operations, both renderer drift checks, git diff --check and 8 tests. No lab installation or exercise execution was attempted for this design inventory.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added 25 proposed tools and six supporting operations. Listed background technologies separately. All catalogue and design checks passed. Candidate tools remain open for pruning.
<!-- SECTION:FINAL_SUMMARY:END -->
