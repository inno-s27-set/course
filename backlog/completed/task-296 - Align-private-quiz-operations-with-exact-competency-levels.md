---
id: TASK-296
title: Align private quiz operations with exact competency levels
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T22:28:30Z'
updated_date: '2026-12-30T08:49:00Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-293
references:
  - assessment/quizzes
  - assessment/operations.md
  - design/checks.md
  - design/helpers/course_coverage.py
  - TASK-192
  - TASK-221
documentation:
  - doc-23
  - doc-14
modified_files:
  - assessment
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/topic-coverage.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/operation-checks.ncl
  - design/helpers/plans.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_quizzes.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_tools.py
  - design/helpers/render/weekly_intent.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/test_quiz_questions.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tools.py
  - design/operations.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-06/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/plan/PLAN-11/README.md
  - design/plans/review.md
ordinal: 173000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A quiz that supplies observations can test interpretation without testing the procedure that produced them. Broad competency references in private quiz solutions leave the intended performance unclear and can overstate what a student demonstrates.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every private quiz operation omits tools. Competency references in prerequisites and assessment targets resolve to exact levels supported by the prompt, allowed help and expected response. Retain valid concept and principle assessments.
- [x] #2 Supplied traces, rows and command output confer no collection or execution credit. Each replaced broad reference has a justified mapping or an explicit review gap. No automatic Basic assignment or unsupported individual attainment claim is introduced.
- [x] #3 Private quiz validation and representative public-safe tests cover tool-free interpretation, exact target aggregation and a check counted once across solution steps. Existing scoring, eligibility and timing are preserved.
- [x] #4 Course reports and the pinned assessment revision agree. Public outputs reveal no private questions, keys or solutions. Record preparation and individual evidence gaps for TASK-192 and TASK-221 at the appropriate visibility.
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
1. Review each private prompt, response and help against indicator evidence and wiki knowledge. Keep mapping decisions and gaps private.
2. Migrate operations and validate quiz references, sampling and check aggregation with synthetic tests.
3. Regenerate and check reports, review privacy, pin the assessment commit and record preparation and evidence follow-ups.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reviewed each printed response against the indicator evidence. Kept the source competency for eligibility only. Derived targets from exact levels and knowledge, with an explicit private review-gap for unsupported mappings. Assessment 8151d81 retains the scoring and timing of all nine quizzes. TASK-192 and TASK-221 now point to the private rationale and outstanding reviews. Public reports omit sampling prose because scope can repeat a prompt.

Verified unchanged question order, prompts, expected responses, help and source metadata against a08246a. A scan of 173 public pages found no matches for 164 distinct private strings. All 495 tests passed across grouped runs and reruns, including the updated readiness expectation. All 11 plans, 16 renderer checks, wiki build check, lab and fixture guides and staged whitespace passed. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Pinned assessment 8151d81. Of 45 proposed samples, 15 use exact tool-free levels, 18 assess knowledge and 12 record private review gaps. Reports preserve quiz timing and count distinct targets without granting execution or individual attainment. TASK-192 and TASK-221 retain the preparation and evidence reviews.
<!-- SECTION:FINAL_SUMMARY:END -->
