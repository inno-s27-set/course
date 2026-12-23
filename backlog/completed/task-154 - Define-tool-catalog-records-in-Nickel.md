---
id: TASK-154
title: Define tool catalog records in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T07:53:56Z'
updated_date: '2026-12-23T07:55:51Z'
labels: []
dependencies: []
ordinal: 111000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Give tools the same checked sources and generated pages as concepts.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All tools have validated sources and reproducible pages and index
- [x] #2 Registry and exposure mappings remain stable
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
Migrate existing pages using shared catalog helpers, preserve grouping and order, test drift and downstream mappings.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Used the shared catalog generator. Explicit group and order preserve the inventory. Description-only records keep stack components separate from direct-use examples. All design renderer and lab README checks passed, along with 111 existing tests and 3 new tests. Scoped diff check passed. Unrelated syllabus whitespace left untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 33 records to Nickel with checked Markdown pages and grouped index. Registry and tool exposure output remain unchanged. Editing and validation steps are documented.
<!-- SECTION:FINAL_SUMMARY:END -->
