---
id: TASK-65
title: Consolidate exercises and software into the SET course design model
status: Done
assignee: []
created_date: '2026-12-21T05:06:52Z'
updated_date: '2026-12-21T05:09:03Z'
labels: []
dependencies: []
references:
  - design/model.md
modified_files:
  - design/model.md
type: docs
ordinal: 26000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The separate diagram introduced in TASK-43 makes readers switch views to trace how software requirements affect learning outcomes. It also repeats the activity-to-outcome relationship.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 One Mermaid diagram shows all 32 distinct relationships with their original cardinalities.
- [x] #2 The tables document the activity-to-outcome link once and explain how to derive exercise outcomes through scheduled activities.
- [x] #3 The rendered diagram is legible and existing model section links still resolve.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
One diagram lets readers trace software requirements to outcomes without switching views. Deriving outcomes through scheduled activities keeps reusable exercises independent of individual plans. The user confirmed readability. Local Mermaid rendering was unavailable. All 29 tests, three drift checks, 17 incoming section links and the whitespace check passed. Comparison with HEAD verified all 32 relationships and cardinalities.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Merged the exercise and software relationships into the main diagram and removed the duplicate activity-to-outcome row. The user approved the layout and all automated checks passed. No outstanding work.
<!-- SECTION:FINAL_SUMMARY:END -->
