---
id: TASK-302
title: Migrate knowledge prerequisites and assessments in private quizzes
status: To Do
assignee: []
created_date: '2026-12-30T09:56:35Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-299
references:
  - assessment/quizzes
  - assessment/operations.md
  - design/assessment/quiz.ncl
  - design/helpers/tests/test_quiz_questions.py
  - design/helpers/course_coverage.py
  - design/operations.md
documentation:
  - doc-24
ordinal: 179000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A quiz solution can rely on one action while its response reveals another. A sampling label or supplied explanation cannot determine what students independently contribute. The private quiz records must preserve those distinctions without disclosing questions or marking material in public reviews.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All private quiz solution operations and relevant fixtures use doc-24 for requires and assesses. The separate knowledge annotation and old concept and principle groups are absent. Each claimed action follows from the prompt, expected response and permitted help.
- [ ] #2 Keep exact levels, knowledge-only questions and justified empty assessments with a private review-gap. No action is inferred from Bloom level or sampling metadata. Eligibility, timing, scoring and question counts remain unchanged.
- [ ] #3 Private validation and public-safe regression tests distinguish prerequisites from assessed actions and count each question once. Compare mappings with the pinned assessment at fb1299e and keep the rationale for individual changes private.
- [ ] #4 The course references the migrated assessment revision. Generated public reviews agree with the private mappings and contain no private prompts, answers, solutions or review-gap prose.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
