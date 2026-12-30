---
id: TASK-299
title: Keep knowledge actions with their operation relationships
status: To Do
assignee: []
created_date: '2026-12-30T09:56:10Z'
labels:
  - design
  - curriculum
dependencies: []
references:
  - design/contracts.ncl
  - design/curriculum/knowledge-index.ncl
  - design/helpers/plans.py
  - design/helpers/course_coverage.py
  - design/helpers/render/progression.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/test_knowledge.py
documentation:
  - doc-24
ordinal: 176000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An operation currently names each concept or principle in a relationship and describes its actions in a separate list keyed only by item. That loses the distinction between recalling a rule as a prerequisite and practising its application in the same step. Authors and both evidence collectors need to preserve that distinction while the pinned teaching and quiz sources migrate.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Nickel and Python support doc-24 for staff and student operations, checkpoints and quizzes. Introductions take a knowledge list. Requires, practises and assesses group registered concepts and principles under recognize, recall, explain or apply alongside exact levels.
- [ ] #2 Tests accept multiple actions on one item, including required recall with practised or assessed application. They reject duplicate canonical pairs within or across relationships, invalid action names, invalid references, repeated exact levels and conflicting old and new declarations.
- [ ] #3 The Nickel index and Python reviews agree on the actions for each operation, relationship and item. A prerequisite earns no practice or check credit, exposure earns no student action, and one check with multiple actions or solution steps counts once.
- [ ] #4 Existing pinned sources remain readable during migration. Tests cover equivalent old and new examples, actor restrictions, supporting steps, private quiz review gaps, guidance, timing, changed cases and level-derived tools. No unclassified use gains an inferred action.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
