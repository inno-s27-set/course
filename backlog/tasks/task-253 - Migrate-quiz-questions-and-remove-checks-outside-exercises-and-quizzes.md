---
id: TASK-253
title: Migrate quiz questions and remove checks outside exercises and quizzes
status: To Do
assignee: []
created_date: '2026-12-27T16:47:54Z'
updated_date: '2026-12-27T18:35:38Z'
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
Only exercises and quizzes define checks. TASK-252 covers exercise checkpoints. Migrate individual quiz questions to the shared operation model and delete all other check definitions without moving them into exercises or quizzes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each quiz question uses the shared check contract. Preserve quiz links, week, timing, level and sampling, including the PLAN-07 link to QUIZ-07. A scheduled quiz contributes no separate check.
- [ ] #2 Remove check definitions outside exercises and quizzes, including lab submissions, weekly plans, exams, projects and lectures. Remove dangling references and retain valid links to surviving checks. Preserve independently specified grading and scheduling rules, including Lab 07 grading. Discard teaching-evidence without transferring any contents.
- [ ] #3 Tests and regenerated views show only exercise and quiz question checks. Removed checks contribute no coverage. Report missing or unresolved mappings for surviving checks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
