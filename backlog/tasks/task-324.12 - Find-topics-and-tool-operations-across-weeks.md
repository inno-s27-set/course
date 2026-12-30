---
id: TASK-324.12
title: Find topics and tool operations across weeks
status: To Do
assignee: []
created_date: '2026-12-30T21:51:59Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.10
references:
  - wiki/README.md
  - design/views/tools.md
  - design/helpers/render/render_tools.py
  - design/views/progression.md
  - TASK-165
documentation:
  - doc-29
parent_task_id: TASK-324
type: feature
ordinal: 194000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students may remember the term named volume or the tool Docker without knowing the week or an internal identifier. They need to recover the explanation and find a concrete opportunity to practise.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 students/views/topics.md connects familiar topic and term names to wiki explanations, relevant weeks, revision and practice. Membership or a reference link alone does not imply instruction or assessment.
- [ ] #2 students/views/tools.md identifies concrete actions, distinguishes setup and demonstration from student use and reuse, and links to available public procedures and weekly practice.
- [ ] #3 Both views are generated from canonical records and return to the weekly guide. Tests cover a named volume lookup, a reused tool, a demonstration without student practice and a missing public destination.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
