---
id: TASK-328
title: Keep quiz competency references as records until export
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T14:17:32Z'
updated_date: '2026-12-31T14:54:52Z'
labels:
  - nickel
dependencies:
  - TASK-325
references:
  - design/assessment/quiz.ncl
documentation:
  - doc-30
modified_files:
  - assessment
  - assessment/README.md
  - assessment/quizzes/quiz/QUIZ-02.ncl
  - assessment/quizzes/quiz/QUIZ-03.ncl
  - assessment/quizzes/quiz/QUIZ-04.ncl
  - assessment/quizzes/quiz/QUIZ-05.ncl
  - assessment/quizzes/quiz/QUIZ-06.ncl
  - assessment/quizzes/quiz/QUIZ-07.ncl
  - assessment/quizzes/quiz/QUIZ-08.ncl
  - assessment/quizzes/quiz/QUIZ-09.ncl
  - assessment/quizzes/quiz/QUIZ-10.ncl
  - design/assessment/quiz.ncl
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/fixtures/operation-checks.ncl
  - design/helpers/fixtures/relationship-actions.ncl
  - design/helpers/tests/test_quiz_questions.py
ordinal: 163000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Quiz questions select competency IDs before validation, leaving the contract only a string to check.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All competency references in quizzes 02–10 use registry records and reject unknown or wrong-kind targets.
- [x] #2 Quiz exports retain the existing competency IDs and checks confirm unchanged question order and assessment alignment.
- [x] #3 The quiz authoring guide includes a validated competency reference.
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
1. Validate quiz competency records with the shared registry contract and select IDs at export. Migrate all nine quiz sources and both fixtures.
2. Update the helpers guide and test retained metadata, unknown targets, wrong kinds, and ordered competency exports.
3. Compare all quiz exports with the baseline, verify rendered quiz and assessment alignment, and run targeted tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Use the shared direct-reference contract for competency records. The quiz contract retains canonical metadata and the export helper selects IDs, preserving teaching-week checks. Migrated 45 questions, both fixtures and both authoring guides.

All nine evaluated quiz exports matched the originals, including every question, ordered operation and competency ID. Quiz, assessment and preparation drift checks passed. 114 targeted tests and 388 subtests passed, followed by a successful rerun of the 13 quiz tests with exact per-question order assertions. Nickel formatting, ESLint, Prettier and whitespace checks passed. Unrelated browser and renderer suites were not run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Quizzes 02–10 validate registry records and export the same competency IDs. Tests cover retained metadata, wrong kinds, unknown IDs, legacy strings and question order. All quiz exports and rendered assessment checks match the baseline. No generated content changed.
<!-- SECTION:FINAL_SUMMARY:END -->
