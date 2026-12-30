---
id: TASK-304.2
title: Make curriculum intent and knowledge expectations easy to find
status: To Do
assignee: []
created_date: '2026-12-30T12:49:04Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies: []
references:
  - design/curriculum/overview.md
  - design/curriculum/weeks.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/knowledge.ncl
  - design/curriculum/expectations.md
  - design/model.md
  - design/helpers/tests/test_knowledge.py
documentation:
  - doc-25
  - doc-10
  - doc-12
  - doc-24
parent_task_id: TASK-304
type: docs
ordinal: 183000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Teaching rationale, proposed outcomes and an older weekly narrative are mixed together. An instructor should be able to tell what SET intends to teach independently of which activities happen to be scheduled. Preserve unique design decisions while consolidating the curriculum.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 design/curriculum/README.md and overview.md explain the scope, teaching principles and sources of decisions. They lead to expectations, knowledge, practice examples, Software Project evidence, pilot notes and historical reviews with their status intact.
- [ ] #2 Generated design/curriculum/knowledge.md links canonical terms to the independent recognize, recall, explain and apply decisions from knowledge.ncl. Proposed, adopted, pending or omitted and excluded decisions are distinguishable where supported.
- [ ] #3 The curriculum separates intended proficiency from grading rules and scheduled opportunities. Changing a fixture activity leaves its authored expectations intact, and changing a knowledge decision updates the generated page and its drift check.
- [ ] #4 Account for unique rationale, open decisions, Lab 0 and Week 7 guidance and timing assumptions in scope.md, scope-intro.template.md and weeks.md. Record the destination of material that belongs with delivery, schedules or workload before those pages are retired.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
