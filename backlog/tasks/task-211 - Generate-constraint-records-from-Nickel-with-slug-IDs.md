---
id: TASK-211
title: Generate constraint records from Nickel with slug IDs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T07:41:37Z'
updated_date: '2026-12-26T07:49:16Z'
labels: []
dependencies: []
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Give constraints the same authoring and reference conventions as competencies.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel records generate all constraint pages and the index with slug keys and full IDs
- [x] #2 Active references and checks use the new identifiers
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
Reuse the catalog generator, migrate the 19 records and their references, then verify regeneration and links.

Remove redundant frontmatter from generated pages and verify that Nickel retains the metadata.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused catalog_records for filename, key, full ID and link checks. Preserved frontmatter and the retired record without origin. Grouped the index by topic and sorted titles within each topic.

Removed frontmatter from all 19 generated pages per review. Nickel retains status and origin. The drift check and all six constraint tests passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 19 constraints to Nickel with slug keys and full IDs. Generated pages omit frontmatter. Updated references and pinned the labs and assessment commits. Verified 166 links, catalog and brief drift checks, and the full suite with 174 tests and 139 subtests passing. Publish the submodule commits before publishing the course pin.
<!-- SECTION:FINAL_SUMMARY:END -->
