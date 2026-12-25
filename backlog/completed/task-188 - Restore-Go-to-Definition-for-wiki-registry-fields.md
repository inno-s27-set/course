---
id: TASK-188
title: Restore Go to Definition for wiki registry fields
status: Done
assignee: []
created_date: '2026-12-25T05:32:21Z'
updated_date: '2026-12-25T05:32:50Z'
labels: []
dependencies: []
references:
  - wiki/build.py
  - design/helpers/render_registry.py
type: bug
ordinal: 116000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
NLS 1.16.0 loses field definitions through dotted topic declarations. Directory-based nesting also makes child topics compete with fields in their parent article.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Go to Definition resolves all generated topic group references to the corresponding article fields.
- [x] #2 The wiki and design registries use one full relative path key per topic and keep parent and child articles independent.
- [x] #3 The migration preserves published IDs, course term aliases and rendered student pages.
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
Emit explicit records, use slash-separated keys, migrate references and verify both registries and navigation.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Explicit records let NLS follow imports. Quoted full-path keys avoid parent and child collisions without recursive merges. Existing nested lookups must use the quoted path. Updated both generators, references, guides and tests. All 20 wiki tests, 10 design registry tests and the affected plan test passed. NLS resolved 25 of 25 group references. Both registries match generated output. The wiki freshness check still flags 22 pre-existing Markdown differences. All 24 rendered pages, course terms and topic IDs matched HEAD.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Restored definition navigation and separated topic paths from article fields. All targeted tests passed. The existing Markdown formatting drift remains outside this change.
<!-- SECTION:FINAL_SUMMARY:END -->
