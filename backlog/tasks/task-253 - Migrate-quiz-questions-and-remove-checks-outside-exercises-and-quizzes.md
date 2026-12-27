---
id: TASK-253
title: Migrate quiz questions and remove checks outside exercises and quizzes
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T16:47:54Z'
updated_date: '2026-12-27T19:07:45Z'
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
- [x] #1 Each quiz question uses the shared check contract. Preserve quiz links, week, timing, level and sampling, including the PLAN-07 link to QUIZ-07. A scheduled quiz contributes no separate check.
- [x] #2 Remove check definitions outside exercises and quizzes, including lab submissions, weekly plans, exams, projects and lectures. Remove dangling references and retain valid links to surviving checks. Preserve independently specified grading and scheduling rules, including Lab 07 grading. Discard teaching-evidence without transferring any contents.
- [x] #3 Tests and regenerated views show only exercise and quiz question checks. Removed checks contribute no coverage. Report missing or unresolved mappings for surviving checks.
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
1. Migrate the nine private quiz specifications to keyed shared checks, retaining source weeks, Bloom levels and sampling.
2. Remove non-exercise and non-quiz checks and their mappings, including synthetic review checks. Keep independent grading, scheduling and non-check evidence.
3. Validate question identities, coverage and mapping gaps, regenerate views and run the course checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated all 45 private questions in assessment a167fb0. Compared every source week, competency, Bloom level, prompt and sampling field to the prior export. Preserved broad competencies and reported unresolved indicator levels. Removed the duplicate PLAN-07 quiz and Lab 07 submission records (labs 4489cfa), preserving the grading guide. The HTML review now uses exercise and quiz questions and displays exam criteria separately. Automatic review blocked removal of 13 weekly and 12 exam evidence records. Explicit approval requested to preserve the two practice records and one exam assumption during cleanup. Full suite initially had two failures, both passed in focused reruns (20 and 42 tests).

Removed 13 weekly and 12 exam check annotations and 11 weekly prompts. Nickel export comparison preserved the defense assumption. The two practice records now use practice-evidence. Kept weekly target levels, depth limits, schedules and grading rules, and used session focus for revision in weeks 10 and 11. The preparation report now has 363 planned events and 253 demands. Per-week equality tests and a course audit matched 54 distinct check IDs to 45 quiz questions and nine exercise checks. All 45 unresolved quiz indicator levels remain visible in plans/review.md.

An initial run loaded the old readiness rule before its correction. The final suite passed in five groups with 326 tests and 420 subtests. All 11 plans validated. All 15 design renderer drift checks, private quiz pages, wiki, lab READMEs including the fixture, authored Markdown formatting and git diff checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Only nine exercise checks and 45 quiz questions contribute check evidence. Removed weekly and exam checks while preserving non-check evidence, Lab 07 grading and quiz timing. All 326 tests passed. Exact quiz indicator levels remain unresolved and reported. TASK-254 covers retirement of transitional syntax.
<!-- SECTION:FINAL_SUMMARY:END -->
