---
id: TASK-302
title: Migrate knowledge prerequisites and assessments in private quizzes
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T09:56:35Z'
updated_date: '2026-12-30T12:03:51Z'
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
modified_files:
  - assessment
  - design/operations.md
  - design/helpers/tests/test_quiz_questions.py
  - design/coverage.md
  - design/curriculum/progression.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/review.md
ordinal: 179000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A quiz solution can rely on one action while its response reveals another. A sampling label or supplied explanation cannot determine what students independently contribute. The private quiz records must preserve those distinctions without disclosing questions or marking material in public reviews.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All private quiz solution operations and relevant fixtures use doc-24 for requires and assesses. The separate knowledge annotation and old concept and principle groups are absent. Each claimed action follows from the prompt, expected response and permitted help.
- [x] #2 Keep exact levels, knowledge-only questions and justified empty assessments with a private review-gap. No action is inferred from Bloom level or sampling metadata. Eligibility, timing, scoring and question counts remain unchanged.
- [x] #3 Private validation and public-safe regression tests distinguish prerequisites from assessed actions and count each question once. Compare mappings with the pinned assessment at fb1299e and keep the rationale for individual changes private.
- [x] #4 The course references the migrated assessment revision. Generated public reviews agree with the private mappings and contain no private prompts, answers, solutions or review-gap prose.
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
1. Compare private operations with the assessment pinned at fb1299e and review prompts and help.
2. Migrate relationships, private guidance and synthetic tests.
3. Verify mappings and privacy, pin the private commit and check generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared all 45 exported solution operations against 8151d81 from fb1299e. One assessed action changed after reviewing permitted help. The rationale stays in the private checkout. Preserved all item sets, exact levels, sampling, eligibility and 12 review gaps. Synthetic repeated evidence verifies separate prerequisite and assessed actions without exposing private material.

Validated 11 plans, private quiz output and eight public renderer drift checks. Checked 192 private fields against 39 public pages. Four focused test modules passed 119 tests and 4 subtests. Full helper suite deferred to TASK-303.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated nine private quizzes and regenerated staff keys and public reviews. Pinned af15d95. The comparison, privacy scan, focused tests and drift checks passed. TASK-303 owns compatibility removal.
<!-- SECTION:FINAL_SUMMARY:END -->
