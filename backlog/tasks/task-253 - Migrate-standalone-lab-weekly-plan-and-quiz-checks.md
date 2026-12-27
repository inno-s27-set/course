---
id: TASK-253
title: Migrate standalone lab, weekly plan and quiz checks
status: To Do
assignee: []
created_date: '2026-12-27T16:47:54Z'
updated_date: '2026-12-27T16:53:45Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-250
  - TASK-251
references:
  - design/assessment/quiz.ncl
documentation:
  - doc-14
ordinal: 163000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Standalone submissions, scheduled assessments and individual quiz questions have distinct owners. Apply the shared contract without losing grading or sampling information.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All standalone lab and plan checks and quiz question sources use the shared operation model. Lab 07 grading and PLAN-07 quiz links, week, timing, level and sampling remain traceable.
- [ ] #2 Migrate actual checks and references in exam, project, lecture and weekly sources. Discard teaching-evidence without transferring any contents. Preserve independently specified grading and scheduling rules.
- [ ] #3 Tests and regenerated views distinguish scheduled quizzes from question-level evidence, preserve actual grading criteria and account for missing or unresolved mappings.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
