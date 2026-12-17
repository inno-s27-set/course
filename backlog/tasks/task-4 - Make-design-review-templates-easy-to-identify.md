---
id: TASK-4
title: Make design review templates easy to identify
status: Done
assignee: []
created_date: '2026-12-17T12:10:36Z'
updated_date: '2026-12-17T12:10:45Z'
labels: []
dependencies: []
ordinal: 4000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Readers encountered unresolved placeholders in a Markdown file that looked like a finished scope review. Keeping the native extension last also helps editors recognize each format.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Both review templates use .template before the native extension.
- [x] #2 Renderers and editing guides use the new filenames, and only the rendered scope carries the generation notice.
- [x] #3 Both drift checks and the competency tests pass.
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Renamed both templates and updated the renderers and editing guides. The scope renderer now adds the generation notice. Both drift checks and all six competency tests passed.
<!-- SECTION:FINAL_SUMMARY:END -->
