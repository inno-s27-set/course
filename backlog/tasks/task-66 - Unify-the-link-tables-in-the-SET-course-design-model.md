---
id: TASK-66
title: Unify the link tables in the SET course design model
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T05:15:16Z'
updated_date: '2026-12-21T05:16:09Z'
labels: []
dependencies: []
references:
  - design/model.md
modified_files:
  - design/model.md
type: docs
ordinal: 27000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The three tables under “Who maintains each link?” use the same columns and ownership rules. Readers have to scan several sections to find all links from an entity or spot duplicate relationships.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 One table covers catalogue, plans and assessment, and exercises and software, sorted by the source entity named at the start of each link.
- [x] #2 Each existing relationship appears once with its meaning, source, status and derived inverse preserved.
- [x] #3 Domain-specific guidance and examples remain outside the table, and links to the affected sections still resolve.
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
1. Consolidate the relationship rows in source entity order and retain the guidance headings.
2. Compare rows against HEAD and verify section links and Markdown.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the domain headings so existing links still lead to the relevant guidance. Compared all 22 rows against HEAD, checked ordering and uniqueness, verified 16 outgoing links and 17 incoming anchor references, and passed git diff --check. Renderer checks were unnecessary because no renderer inputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Combined three tables into one alphabetical lookup by source entity. All 22 rows and section headings are preserved. Link and whitespace checks passed. No outstanding follow-ups.
<!-- SECTION:FINAL_SUMMARY:END -->
