---
id: TASK-304.17
title: Retire superseded reports and update the authoring workflow
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:51:08Z'
updated_date: '2026-12-30T19:03:48Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.16
references:
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/render
  - design/helpers/explorer
  - design/curriculum/reviews/instructor-views.md
  - design/README.md
  - lectures/lecture-07/README.md
  - assessment/practical-checks.md
  - TASK-126
  - TASK-192
  - TASK-221
documentation:
  - doc-25
modified_files:
  - >-
    backlog/tasks/task-126 -
    Review-progression-and-software-scope-after-all-eleven-plans-are-detailed.md
  - >-
    backlog/tasks/task-192 -
    Verify-preparation-evidence-through-assessment-demands-across-weeks.md
  - >-
    backlog/tasks/task-221 -
    Map-SET-proficiency-expectations-to-practice-and-individual-assessment-evidence.md
  - >-
    backlog/tasks/task-304 -
    Organize-instructor-reviews-and-build-the-offline-curriculum-explorer.md
  - design/AGENTS.md
  - design/README.md
  - design/assessment/assessment.md
  - design/checks.md
  - design/constraints/con/course-workload.md
  - design/constraints/con/course-workload.ncl
  - design/course-decisions/cdr/evaluate-lecture-polls.md
  - design/course-decisions/cdr/evaluate-lecture-polls.ncl
  - design/coverage.md
  - design/curriculum/README.md
  - design/curriculum/competencies.html
  - design/curriculum/knowledge.md
  - design/curriculum/overview.md
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/reviews/README.md
  - design/curriculum/reviews/findings.md
  - design/curriculum/reviews/instructor-views.md
  - design/curriculum/reviews/inventory.md
  - design/curriculum/reviews/knowledge-pilot.md
  - design/curriculum/scenarios.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/curriculum/swp-evidence.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/curriculum/week-7.md
  - design/curriculum/weeks.md
  - design/delivery/lab-lifecycle.md
  - design/delivery/reference.md
  - design/delivery/rehearsal.md
  - design/delivery/trace-vote.md
  - design/handoff.md
  - design/helpers/README.md
  - design/helpers/compare_evidence.py
  - design/helpers/exercise_trace.py
  - design/helpers/explorer/search.test.mjs
  - design/helpers/export_explorer.py
  - design/helpers/render/evidence_text.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_preparation.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/render/render_quizzes.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/render/render_workload.py
  - design/helpers/render/weekly_intent.py
  - design/helpers/review.template.html
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_validation.py
  - design/helpers/tests/plans/test_views.py
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_explorer_export.py
  - design/helpers/tests/test_instructor_index.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_operation_levels.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/test_preparation.py
  - design/helpers/tests/test_prerequisites.py
  - design/helpers/tests/test_progression.py
  - design/helpers/tests/test_public_views.py
  - design/helpers/tests/test_quiz_questions.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tools.py
  - design/helpers/tests/test_workload_view.py
  - design/model.md
  - design/operations.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-01/evidence.md
  - design/plans/plan/PLAN-01/setup.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-02/evidence.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/evidence.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/evidence.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-05/evidence.md
  - design/plans/plan/PLAN-05/plan.ncl
  - design/plans/plan/PLAN-06/README.md
  - design/plans/plan/PLAN-06/evidence.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/evidence.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-08/evidence.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-09/evidence.md
  - design/plans/plan/PLAN-10/evidence.md
  - design/plans/plan/PLAN-11/evidence.md
  - design/plans/review.md
  - design/threshold-of-success/tos/cohort-attainment.md
  - design/threshold-of-success/tos/cohort-attainment.ncl
  - design/views/preparation.md
  - design/views/readiness.md
  - design/views/schedule.md
  - design/views/tools.md
  - design/views/workload.md
parent_task_id: TASK-304
type: chore
ordinal: 198000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Old reports and hard-coded links will drift if two sets of outputs remain active. Finish the migration after the evidence comparison, preserving unique material and resolving references from the course, private consumers and open Backlog reviews.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Resolve outstanding comparison findings before retiring design/coverage.md, plans/review.md and the superseded scope, weeks, prerequisites, progression, tools, topic-coverage and competencies HTML pages under design/curriculum/. Preserve unique guidance, historical context and each useful lookup at the destinations in doc-25.
- [x] #2 Update incoming and outgoing links and fragments at their sources, including generated templates, Nickel records, root and design guides, Week 7 lecture and private assessment references. Where a pinned consumer cannot move together, preserve a working route and document its remaining owner.
- [x] #3 design/AGENTS.md and design/helpers/README.md describe the new views directory, edit locations, current commands, dependencies, safe export and drift checks. Retire obsolete output paths, templates and tests once their useful coverage is preserved. Refresh stale references on open reviews through the Backlog CLI.
- [x] #4 Regenerated outputs and tests pass from the documented checkout. Confirm no unintended stale destinations, and verify that policy, student revision, private source boundaries, existing weekly plan URLs and the standalone explorer still work.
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
1. Move authored guidance and linked minutes to the destinations in the verified inventory. Preserve routes for the two pinned consumers.
2. Remove superseded render paths and port tests. Update sources, guides and open reviews.
3. Regenerate, check drift, scan links and run full Python, TypeScript and offline browser checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved setup, scenarios, timing and two-repair guidance into authored pages. Retained only two small compatibility pages because the lecture and assessment pins belong to separate repositories. Replaced old output writers with shared exercise tracing, evidence formatting and the existing catalogue model. Updated active review routes and preserved historical comparison references.

The full run passed 595 tests and 734 subtests. A focused run passed 17 tests including two new route and citation checks added after full collection. Scheduled inputs, the wiki, all documented renderer and lab drift checks, the export and HTML byte comparison passed. Svelte reported no diagnostics and all four offline Chromium tests passed. The link scan resolved 1,341 distinct destinations plus 653 explorer sources. All evidence fingerprints match the historical comparison when restoring the moved Week 5 citation in memory. The schedule retains 940 linked minutes. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired duplicate reports and writers after migrating authored guidance, timing and source links. Updated the authoring commands and active review references. Verified Python, offline Chromium, drift, publication and navigation checks. Two small compatibility pages remain until the lecture and assessment owners update their pinned references.
<!-- SECTION:FINAL_SUMMARY:END -->
