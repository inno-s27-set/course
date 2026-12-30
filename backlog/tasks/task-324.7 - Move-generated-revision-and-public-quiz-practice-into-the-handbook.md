---
id: TASK-324.7
title: Move generated revision and public quiz practice into the handbook
status: To Do
assignee: []
created_date: '2026-12-30T21:51:07Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.1
references:
  - design/revision.md
  - design/helpers/render/render_revision.py
  - design/assessment/assessment.md
  - design/AGENTS.md
  - TASK-191.16
documentation:
  - doc-29
parent_task_id: TASK-324
type: enhancement
ordinal: 189000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students currently find the revision tables through design and the practice question inside a long assessment document. They need to connect a quiz session to the right week and use the preparation time effectively.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 students/quizzes.md explains the format and cumulative scope, links to the applicable missed-quiz rules and offers a public example with an explanation after the learner attempts it.
- [ ] #2 The revision renderer owns students/revision.md. All eleven weekly anchors, nine quiz scopes, earlier-week links, preparation allowance and no-further-quiz cases are preserved. Prompts add no homework or guarantee of a question.
- [ ] #3 Regeneration, drift checks, tests and inbound links including generated consumers follow the new output. A session 4 lookup reaches Week 3 and earlier material without private quiz content or a second maintained revision page.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
