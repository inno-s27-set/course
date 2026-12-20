---
id: TASK-40
title: >-
  Revise the SET design model to separate topic membership from teaching
  coverage
status: To Do
assignee: []
created_date: '2026-12-20T22:17:45Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/glossary.md
  - design/topics/README.md
type: docs
ordinal: 40000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current diagram says a topic introduces concepts and applies principles. A guide can group material used in several weeks, and a single activity can draw on multiple subjects. Authors need to know which links to maintain and what they can infer from them.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A Mermaid ERD or equivalent diagram shows cardinality and optionality for topic membership, reusable knowledge and capabilities, scheduled teaching, outcomes and assessment. It distinguishes a problem plan from its scheduled position.
- [ ] #2 A relation table names each link, its meaning, authoritative record or field and derived inverse. It distinguishes proposed links from existing data and explains how to handle existing operation topic fields and plan notes.
- [ ] #3 The model distinguishes introducing, practising, assuming and checking material, including guidance level where applicable. Neither membership nor a reading link implies coverage.
- [ ] #4 A worked example shows partial coverage across weeks and an activity drawing on several topics. The glossary and authoring guides agree on when a topic guide adds value and what belongs elsewhere.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
