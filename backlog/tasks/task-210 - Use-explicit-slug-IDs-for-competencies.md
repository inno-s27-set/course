---
id: TASK-210
title: Use explicit slug IDs for competencies
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T07:24:35Z'
updated_date: '2026-12-26T07:37:42Z'
labels: []
dependencies: []
modified_files:
  - design/AGENTS.md
  - design/competencies/README.md
  - design/competencies/cmp/CMP-001.md
  - design/competencies/cmp/CMP-001.ncl
  - design/competencies/cmp/CMP-002.md
  - design/competencies/cmp/CMP-002.ncl
  - design/competencies/cmp/CMP-003.md
  - design/competencies/cmp/CMP-003.ncl
  - design/competencies/cmp/CMP-004.md
  - design/competencies/cmp/CMP-004.ncl
  - design/competencies/cmp/CMP-005.md
  - design/competencies/cmp/CMP-005.ncl
  - design/competencies/cmp/CMP-006.md
  - design/competencies/cmp/CMP-006.ncl
  - design/competencies/cmp/CMP-007.md
  - design/competencies/cmp/CMP-007.ncl
  - design/competencies/cmp/CMP-008.md
  - design/competencies/cmp/CMP-008.ncl
  - design/competencies/cmp/CMP-009.md
  - design/competencies/cmp/CMP-009.ncl
  - design/competencies/cmp/CMP-010.md
  - design/competencies/cmp/CMP-010.ncl
  - design/competencies/cmp/CMP-011.md
  - design/competencies/cmp/CMP-011.ncl
  - design/competencies/cmp/CMP-012.md
  - design/competencies/cmp/CMP-012.ncl
  - design/competencies/cmp/CMP-013.md
  - design/competencies/cmp/CMP-013.ncl
  - design/competencies/cmp/CMP-014.md
  - design/competencies/cmp/CMP-014.ncl
  - design/competencies/cmp/CMP-015.md
  - design/competencies/cmp/CMP-015.ncl
  - design/competencies/cmp/CMP-016.md
  - design/competencies/cmp/CMP-016.ncl
  - design/competencies/cmp/CMP-017.md
  - design/competencies/cmp/CMP-017.ncl
  - design/competencies/cmp/CMP-018.md
  - design/competencies/cmp/CMP-018.ncl
  - design/competencies/cmp/CMP-019.md
  - design/competencies/cmp/CMP-019.ncl
  - design/competencies/cmp/CMP-020.md
  - design/competencies/cmp/CMP-020.ncl
  - design/competencies/competency.ncl
  - design/constraints/con/CON-004.md
  - design/contracts.ncl
  - design/course-decisions/cdr/CDR-003.md
  - design/course-decisions/cdr/CDR-005.md
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/prerequisites.md
  - design/curriculum/reviews/PLAN-02.ncl
  - design/curriculum/reviews/PLAN-05.ncl
  - design/curriculum/reviews/PLAN-06.ncl
  - design/curriculum/reviews/PLAN-07.ncl
  - design/curriculum/reviews/PLAN-08.ncl
  - design/curriculum/reviews/PLAN-09.ncl
  - design/curriculum/reviews/PLAN-10.ncl
  - design/curriculum/reviews/PLAN-11.ncl
  - design/curriculum/topic-coverage.md
  - design/curriculum/topic-outcomes.md
  - design/curriculum/week-7.md
  - design/helpers/README.md
  - design/helpers/catalog_records.py
  - design/helpers/plans.py
  - design/helpers/render_competencies.py
  - design/helpers/render_competency_records.py
  - design/helpers/render_coverage.py
  - design/helpers/render_readiness.py
  - design/helpers/render_registry.py
  - design/helpers/render_revision.py
  - design/helpers/render_scope.py
  - design/helpers/review.template.html
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_competency_records.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_prerequisites.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_registry.py
  - design/model.md
  - design/plans/architecture.md
  - design/plans/backend.md
  - design/plans/database.md
  - design/plans/integration.md
  - design/plans/observability.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/quality.md
  - design/plans/review.md
  - design/plans/security.md
  - design/plans/testing.md
  - design/registry.ncl
  - design/revision.md
  - design/threshold-of-success/tos/TOS-001.md
  - design/competencies/cmp/communicate_evidence.md
  - design/competencies/cmp/communicate_evidence.ncl
  - design/competencies/cmp/determine_requirement.md
  - design/competencies/cmp/determine_requirement.ncl
  - design/competencies/cmp/diagnose_discrepancy.md
  - design/competencies/cmp/diagnose_discrepancy.ncl
  - design/competencies/cmp/evaluate_check.md
  - design/competencies/cmp/evaluate_check.ncl
  - design/competencies/cmp/evaluate_repairs.md
  - design/competencies/cmp/evaluate_repairs.ncl
  - design/competencies/cmp/explain_transformation.md
  - design/competencies/cmp/explain_transformation.ncl
  - design/competencies/cmp/inspect_stored_state.md
  - design/competencies/cmp/inspect_stored_state.ncl
  - design/competencies/cmp/interpret_ci_run.md
  - design/competencies/cmp/interpret_ci_run.ncl
  - design/competencies/cmp/judge_compliance.md
  - design/competencies/cmp/judge_compliance.ncl
  - design/competencies/cmp/localize_reachability_failure.md
  - design/competencies/cmp/localize_reachability_failure.ncl
  - design/competencies/cmp/locate_code.md
  - design/competencies/cmp/locate_code.ncl
  - design/competencies/cmp/prepare_change.md
  - design/competencies/cmp/prepare_change.ncl
  - design/competencies/cmp/prevent_credential_disclosure.md
  - design/competencies/cmp/prevent_credential_disclosure.ncl
  - design/competencies/cmp/reconcile_metric.md
  - design/competencies/cmp/reconcile_metric.ncl
  - design/competencies/cmp/recover_service.md
  - design/competencies/cmp/recover_service.ncl
  - design/competencies/cmp/reproduce_discrepancy.md
  - design/competencies/cmp/reproduce_discrepancy.ncl
  - design/competencies/cmp/run_known_revision.md
  - design/competencies/cmp/run_known_revision.ncl
  - design/competencies/cmp/trace_behavior.md
  - design/competencies/cmp/trace_behavior.ncl
  - design/competencies/cmp/verify_access_rule.md
  - design/competencies/cmp/verify_access_rule.ncl
  - design/competencies/cmp/verify_deployment.md
  - design/competencies/cmp/verify_deployment.ncl
  - assessment/grading.md
  - assessment/quizzes/quiz/QUIZ-02.md
  - assessment/quizzes/quiz/QUIZ-03.md
  - assessment/quizzes/quiz/QUIZ-04.md
  - assessment/quizzes/quiz/QUIZ-05.md
  - assessment/quizzes/quiz/QUIZ-06.md
  - assessment/quizzes/quiz/QUIZ-07.md
  - assessment/quizzes/quiz/QUIZ-08.md
  - assessment/quizzes/quiz/QUIZ-09.md
  - assessment/quizzes/quiz/QUIZ-10.md
ordinal: 159000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Numeric references require readers to look up each competency while reviewing plans.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All 20 records declare a matching CMP slug ID and key with matching filenames
- [x] #2 Generators and references use the new IDs and reject mismatches and duplicates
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
Use explicit IDs and keys in the existing records, validate their agreement with filenames, migrate references and generated views, and verify with tests and drift checks.

Review slug migration, test mismatched competency links and duplicate index rows, fix validation, then run the suite and generated view checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept IDs and keys explicit to match wiki authoring. The loader checks both fields against each other and the filename. Existing keys preserve registry bindings. The catalog now sorts alphabetically. Updated the separate assessment checkout locally. Verified all 40 migrated sources and pages against their previous contents after normalizing IDs and links. Checked 559 Markdown links, 144 HTML references and all generator drift checks. Fixed the coverage renderer to locate records independently of its output directory.

Review reproduced duplicate index rows, incorrect index labels and mismatched local CMP links passing validation. Registry and HTML generation now reuse the page and table drift check. HTML reads validated source fields directly. Verified 504 Markdown links and 20 HTML cards. Full run passed 167 tests and 139 subtests. After adding support and a test for titled links with fragments, the focused run passed 35 tests and 10 subtests. Wiki, 11 plans, renderer, quiz, lab and whitespace checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated all 20 competencies to CMP:<key> IDs and matching filenames. Registry and HTML checks now reject stale pages and index rows, and record generation rejects mismatched link IDs. Tests, generated output and link checks passed. Assessment changes remain local to the separate submodule checkout.
<!-- SECTION:FINAL_SUMMARY:END -->
