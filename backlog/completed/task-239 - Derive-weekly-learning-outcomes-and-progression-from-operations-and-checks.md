---
id: TASK-239
title: Derive weekly learning outcomes and progression from operations and checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T08:05:38Z'
updated_date: '2026-12-27T08:27:39Z'
labels:
  - curriculum
dependencies: []
references:
  - design/model.md
documentation:
  - doc-10
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.ncl
  - design/curriculum/coverage.ncl
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/glossary.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/check-levels.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/fixtures/operation-levels.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_registry.py
  - design/helpers/render/render_scope.py
  - design/helpers/review.template.html
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_views.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_operation_levels.py
  - design/helpers/tests/test_prerequisites.py
  - design/helpers/tests/test_progression.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_registry.py
  - design/labs/README.md
  - design/labs/lifecycle.md
  - design/model.md
  - design/plans/README.md
  - design/plans/database.md
  - design/plans/integration.md
  - design/plans/observability.md
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/outcomes.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/outcomes.ncl
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/outcomes.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/review.md
  - design/plans/teaching.ncl
  - design/plans/testing.md
  - design/registry.ncl
  - design/revision.md
  - labs
  - lectures
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A check or operation can cover only part of a composite outcome and at a different proficiency. Keeping weekly targets and outcome links in parallel obscures what students actually practise and what a check can reveal.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Competency records alone own proficiency expectations. Detailed plans, labs, lectures and checks work without outcome entities or required weekly targets.
- [x] #2 Direct operation and check references drive weekly learning outcomes, progression and gap reviews, separating planned practice, assessment opportunities and unknowns.
- [x] #3 Preserve contextual teaching and assessment guidance and grading rules. Update author guidance, generated views and regression tests.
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
1. Remove outcome IDs and links from Nickel sources and validators. Move contextual criteria into relevant instructor guidance and map documented decisions directly on operations and checks.
2. Derive weekly performances and course progression against indicator expectations. Keep unknowns and result-only checks distinct and preserve preparation reviews.
3. Migrate fixtures and tests, refresh guidance and generated materials, and validate course and private sources.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Removed the outcome registry and linked levels to actions and prompts in the private sources. Preserved student text and instructor criteria. Reviewed automatic checks explicitly assess no individual levels, while the proposed quiz stays unresolved. The staged pins pass all eleven plan validations.

The weekly pages group student actions by the exact level practised and available support. Introductions, prerequisites and checks stay separate. A guided Basic check may sample an independently practised Intermediate skill. No result implies individual attainment. This avoids duplicating course expectations or assigning every level of a composite outcome to a partial check. Summary weeks and unresolved mappings remain visible as limits on the review.

Updated course guidance, registry, generated reviews, tests, and the private lab and lecture revisions. All 11 plans validated. Wiki, all review renderers, 10 lab README sets and the fixture passed drift checks. Verified 5,014 local links on 23 changed Markdown pages. The browser smoke test was skipped at the user’s request.

Final validation passed all 241 tests and 250 subtests, including the separation of instructor criteria from student pages, reviewed empty checks versus unknown checks, partial coverage, and Markdown rendering. The generated progression page flags four diagnosis indicators with no mapped Intermediate practice or independent check at the proposed minimum in the detailed weeks. Five operation mappings and the proposed Week 7 quiz still lack precise levels.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Course competency records now own proficiency expectations. Weeks 3, 4 and 7 derive learning outcomes from scheduled practice and compare them with separate check evidence. Updated the lab and lecture sources, retained instructor criteria, and left grading unchanged. All tests, plan validation and generated-file checks passed. The review describes opportunities in detailed plans only. Summary weeks and unresolved references cannot establish attainment.
<!-- SECTION:FINAL_SUMMARY:END -->
