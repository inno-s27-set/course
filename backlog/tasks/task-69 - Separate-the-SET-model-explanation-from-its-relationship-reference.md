---
id: TASK-69
title: Separate the SET model explanation from its relationship reference
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T05:24:36Z'
updated_date: '2026-12-21T05:30:19Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/helpers/README.md
modified_files:
  - design/model.md
  - design/helpers/relationships.md
  - design/helpers/README.md
  - design/README.md
type: docs
ordinal: 30000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The diagram and full field lookup interrupt the explanation of how practice leads to assessment. TASK-65 and TASK-66 made relationships traceable in one diagram and one searchable table. Readers need that lookup to remain available while authors need a clear place to maintain format-specific details.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Readers can follow the opening question through practice, assessment and the changed-vote example before encountering the detailed relationship reference.
- [x] #2 The model retains one diagram with all 32 relationships and cardinalities, explains link ownership and distinguishes recorded links, proposals and human judgments.
- [x] #3 One linked reference ordered by source entity preserves the meanings, field mappings, legacy and pilot status, and reverse lookup information from all 22 current rows without duplicating the table.
- [x] #4 Readers can distinguish outcome prerequisites from required items and planned evidence from observed work. All affected links and anchors resolve.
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
1. Lead with practice, assessment and the changed-vote example. Keep coverage rules, ownership and the unified diagram in the model.
2. Move the complete table into a linked helpers reference and connect it to the design index and helpers guide.
3. Compare all relationships and rows with HEAD, verify section order and local links, and check whitespace.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the unified diagram in the model so readers can trace relationships without switching documents. A single helpers reference preserves the full source and inverse lookup without interrupting the example. Verified the narrative order, unchanged worked example, identical Mermaid block with 32 edges, and 22 source-ordered rows against HEAD after adjusting relative links. Checked 57 local links, whitespace and the api-count evidence limit. No renderer inputs changed, so regeneration and renderer tests were skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The explanation now leads from practice to assessment and the changed-vote example. The model distinguishes prerequisites from teaching items and planned evidence from observations. The model and both guides link to one relationship reference. Preservation, link and whitespace checks passed. No outstanding follow-ups.
<!-- SECTION:FINAL_SUMMARY:END -->
