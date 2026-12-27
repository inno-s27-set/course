---
id: TASK-254
title: Retire legacy check syntax and verify course-wide migration
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T16:47:57Z'
updated_date: '2026-12-27T19:37:23Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-252
  - TASK-253
references:
  - design/contracts.ncl
documentation:
  - doc-14
modified_files:
  - design/assessment/quiz.ncl
  - design/contracts.ncl
  - design/curriculum/knowledge-index.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/check-levels.ncl
  - design/helpers/fixtures/knowledge-demands.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/fixtures/operation-checks.ncl
  - design/helpers/fixtures/operation-levels.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_briefs.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_check_rendering.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_operation_levels.py
  - design/helpers/tests/test_prerequisites.py
  - design/helpers/tests/test_progression.py
  - design/helpers/tests/test_tools.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/labs/lab.ncl
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-02/brief.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-04/brief.md
  - design/plans/plan/PLAN-05/brief.md
  - design/plans/plan/PLAN-06/brief.md
  - design/plans/plan/PLAN-07/brief.md
  - design/plans/plan/PLAN-08/brief.md
  - design/plans/plan/PLAN-09/brief.md
  - design/plans/plan/PLAN-10/brief.md
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Retire transitional support and verify that all check owners use the same documented contract. Coverage may decrease when teaching-evidence is discarded.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All production sources, examples, fixtures and author guides use doc-14. Negative tests reject obsolete check fields, free-text kinds and ID-keyed knowledge maps in migrated contexts.
- [x] #2 Every check is accounted for by owner and ID. Verify teaching-evidence is absent course-wide and validate outputs against remaining sources. No reconciliation or backfill of discarded annotations is required.
- [x] #3 Full design validation, helper tests, regeneration and applicable Markdown and link checks pass. A second generation produces no changes and the course references the matching labs revision.
- [x] #4 Remove support for defining checks outside exercises and quizzes. Negative tests reject lab-level and weekly plan check definitions while allowing references to exercises and quizzes.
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
1. Audit surviving owners and remove transitional Nickel and Python paths. 2. Update fixtures and guidance and test rejection, identities and references. 3. Regenerate twice, check the pinned labs revision and run validation, tests and Markdown checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Removed transitional check contracts, ID-keyed knowledge maps and standalone lab/plan check assembly. Updated the curriculum index, validators, renderers, fixtures and author guide. Exercise checks inherit capabilities. The nine quiz-week briefs now read software needs from the scheduled questions. Missing indicator mappings remain unresolved.

Audited 54 unique checks against independent source exports, the weekly schedule, operation details, coverage events and competency review. Exercise IDs by owner are LAB-03 EX-02 recovery-demo and EX-04 mount-demo, LAB-04 EX-01 build-demo and EX-03 route-demo, LAB-07 EX-01 baseline-check, EX-02 filter-demo, EX-03 replay-demo and EX-04 repeat-demo and claim. QUIZ-02 through QUIZ-10 each own q1 through q5. No teaching-evidence occurrences were found outside Backlog history. The labs checkout matches the course gitlink at 4489cfa1802e0bdc5b6eb2ee1f37e9beb8e8e532.

All 11 weekly plans validated. Two generation passes yielded identical design output diffs. The latest focused run passed 77 tests covering check contracts, references, rejected owners and operation levels. The full pytest run started before the final test edits. Confirm its results and renderer drift checks, rerun any affected tests, and finish Markdown and link checks before closing.

After the interruption, neither background process remained active. The full pytest log ended at 22% and the drift log ended during prerequisites. Rerun both for definitive results. Nickel formatting also flagged design/assessment/quiz.ncl, design/contracts.ncl, design/curriculum/knowledge-index.ncl, design/helpers/fixtures/knowledge-demands.ncl, design/helpers/fixtures/operation-checks.ncl and design/plans/plan.ncl. Both staged and unstaged git diff --check passed.

Resumed verification after formatting the six flagged Nickel files. All 353 tests and 420 subtests passed. Wiki, 11 weekly plans, all renderer drift checks including quizzes and lab READMEs, changed Nickel formatting, ESLint and Prettier on changed design Markdown, 428 local links including 30 source line references and git diff --check passed. Confirmed the two generation diffs were identical. Repeated the 54-check source audit and recursive search for teaching-evidence outside Backlog with no discrepancies. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed legacy check syntax and restricted definitions to exercise checkpoints and quiz questions. Updated derived coverage, author guidance, fixtures and quiz-week briefs. All 54 surviving checks match their sources, and full validation, tests, regeneration and local link checks passed against the pinned labs revision. Missing indicator mappings remain explicit gaps.
<!-- SECTION:FINAL_SUMMARY:END -->
