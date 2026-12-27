---
id: TASK-242
title: Compare authored expectations with planned knowledge and competency coverage
status: To Do
assignee: []
created_date: '2026-12-27T10:21:30Z'
labels:
  - curriculum
dependencies:
  - TASK-241
references:
  - design/helpers/render/progression.py
  - design/helpers/render/render_scope.py
  - design/helpers/course_coverage.py
  - design/curriculum/progression.md
  - design/revision.md
documentation:
  - doc-12
  - doc-9
  - doc-10
ordinal: 165000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to see both an intended outcome that lost its practice and an exercise that demands more than they intended. The current weekly outcome view groups only indicator practice. A single maximum level would hide differences such as predicting from a supplied rule while unaided recall remains untested.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The review includes expected targets with no mapped use and mapped items with undecided or excluded expectations. It reuses competency indicator expectations and links each occurrence to its source, week, role, performance and available support.
- [ ] #2 Weekly summaries include knowledge practised by students. Requirements, introductions and checks remain independently visible and cannot generate practice credit.
- [ ] #3 Advisory findings distinguish missing matches, additional practice, assessment beyond expectations, unmet preparation and unresolved evidence. Different performances can produce both a missing match and an additional demand.
- [ ] #4 Regression cases cover removing practice, adding a harder check, applying a supplied rule without recall, partial checks and incomplete mappings. No report silently changes a target, infers attainment or changes grading.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
