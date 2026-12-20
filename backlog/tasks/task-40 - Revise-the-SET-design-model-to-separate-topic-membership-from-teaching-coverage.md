---
id: TASK-40
title: >-
  Revise the SET design model to separate topic membership from teaching
  coverage
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T22:17:45Z'
updated_date: '2026-12-20T22:23:30Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/glossary.md
  - design/topics/README.md
modified_files:
  - design/model.md
  - design/glossary.md
  - design/topics/README.md
  - design/operations/README.md
type: docs
ordinal: 40000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current diagram says a topic introduces concepts and applies principles. A guide can group material used in several weeks, and a single activity can draw on multiple subjects. Authors need to know which links to maintain and what they can infer from them.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A Mermaid ERD or equivalent diagram shows cardinality and optionality for topic membership, reusable knowledge and capabilities, scheduled teaching, outcomes and assessment. It distinguishes a problem plan from its scheduled position.
- [x] #2 A relation table names each link, its meaning, authoritative record or field and derived inverse. It distinguishes proposed links from existing data and explains how to handle existing operation topic fields and plan notes.
- [x] #3 The model distinguishes introducing, practising, assuming and checking material, including guidance level where applicable. Neither membership nor a reading link implies coverage.
- [x] #4 A worked example shows partial coverage across weeks and an activity drawing on several topics. The glossary and authoring guides agree on when a topic guide adds value and what belongs elsewhere.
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
1. Map existing catalogue, schedule, pilot and assessment links and identify proposed links.
2. Revise the diagram and relation table, illustrate partial coverage and align author guidance.
3. Verify examples, local links, diagram consistency and design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The ERD separates stable plans from schedule positions. The relation tables propose maintaining membership once per guide because OP Topic can point to delivery guidance and notes only selects reading. Weeks 3 and 4 illustrate partial coverage, and Week 7 trace spans three topics with one time budget. Proposed item roles preserve differences in guidance and evidence.

Verified 24 relationships with the Mermaid ER parser, 117 local links and anchors, and the schedule and trace example against TOML. All three renderer drift checks and 18 design tests passed. No shared inputs changed, so regeneration was unnecessary. No visual render was performed. Scoped git diff --check passed. The repository-wide check reports pre-existing whitespace in syllabus.md:210.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Revised the model, glossary and topic and operation authoring guides to separate membership, teaching roles and assessment evidence. The diagram parsed and all design tests and drift checks passed. The Week 3 pilot and generated coverage review remain with TASK-41 and TASK-42.
<!-- SECTION:FINAL_SUMMARY:END -->
