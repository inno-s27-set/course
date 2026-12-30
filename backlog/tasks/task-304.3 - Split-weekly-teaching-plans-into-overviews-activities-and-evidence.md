---
id: TASK-304.3
title: Split weekly teaching plans into overviews, activities and evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:06Z'
updated_date: '2026-12-30T13:34:53Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.1
references:
  - design/plans/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-11/README.md
  - design/helpers/render/render_scope.py
  - design/helpers/render/weekly_intent.py
  - design/helpers/render/render_briefs.py
  - design/helpers/tests/plans/test_views.py
documentation:
  - doc-25
  - doc-13
  - doc-15
  - doc-18
  - doc-24
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/competencies/cmp/recover-service.md
  - design/competencies/cmp/recover-service.ncl
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/reviews/knowledge-pilot.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/curriculum/week-7.md
  - design/curriculum/weeks.md
  - design/delivery/evaluate-evidence.md
  - design/delivery/trace-vote.md
  - design/delivery/verify-release.md
  - design/handoff.md
  - design/helpers/README.md
  - design/helpers/render/progression.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_views.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_tools.py
  - design/model.md
  - design/plans/README.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-01/activities.md
  - design/plans/plan/PLAN-01/evidence.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-02/activities.md
  - design/plans/plan/PLAN-02/evidence.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/activities.md
  - design/plans/plan/PLAN-03/evidence.md
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/activities.md
  - design/plans/plan/PLAN-04/evidence.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-05/activities.md
  - design/plans/plan/PLAN-05/evidence.md
  - design/plans/plan/PLAN-06/README.md
  - design/plans/plan/PLAN-06/activities.md
  - design/plans/plan/PLAN-06/evidence.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/activities.md
  - design/plans/plan/PLAN-07/evidence.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-08/activities.md
  - design/plans/plan/PLAN-08/evidence.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-09/activities.md
  - design/plans/plan/PLAN-09/evidence.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/plan/PLAN-10/activities.md
  - design/plans/plan/PLAN-10/evidence.md
  - design/plans/plan/PLAN-11/README.md
  - design/plans/plan/PLAN-11/activities.md
  - design/plans/plan/PLAN-11/evidence.md
  - design/plans/review.md
parent_task_id: TASK-304
type: enhancement
ordinal: 184000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The detailed teaching links and operations in a weekly README obscure what staff should prepare and do in class. Keep the PLAN-NN directories and existing implementation briefs. An instructor should be able to move from a short overview to the schedule or evidence for one activity without reading the whole audit.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/plans/README.md remains a compact register for Weeks 1–11. Each PLAN-NN/README.md shows the problem, entry needs, outcomes, session budgets, key checks and links to plan.ncl, materials, brief.md, activities.md and evidence.md.
- [x] #2 Generated activities.md shows the ordered lecture, lab or defense, timing, instructor demonstrations, student decisions, support, observations and checkpoints. The implementation brief retains setup, fixtures, exercise requirements and verification responsibilities.
- [x] #3 Generated evidence.md retains weekly intent, scoped assumptions, expected versus scheduled outcomes, preparation, teaching links, operations, levels, tools and assessment evidence with links to their sources. Do not copy private TA procedures or assessment keys.
- [x] #4 Tests cover a detailed week, a partial plan, Week 1 setup and the Week 11 defense. Check navigation and migrated section links in both directions, with a working route for existing callers during the transition. Counts, budgets and check identities reconcile across all weeks.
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
1. Split the existing weekly renderer into linked overview, activities and evidence pages using shared plan data. Preserve briefs and exclude private checkpoint methods.
2. Update source links and docs, keeping legacy section routes.
3. Regenerate reports and verify navigation, timings, identities and privacy across all weeks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept weekly directories and implementation briefs stable. Linked 45 timed activities to their operations and 18 lab checks to their evidence. Legacy overview anchors route readers to the moved sections. Partial schedules retain known budgets and flag missing steps. Checkpoint prompts are public, while methods, hints and keys stay private.

Verified 5,281 local links and source references, git diff HEAD --check and drift checks for scope, prerequisites, tools, briefs, readiness, competency records, registry and competencies. Full pytest run passed 544 tests and 734 subtests with one stale overview assertion. Corrected that assertion and reran it with all five weekly view tests, all six passed. Did not repeat the full suite after the fix.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Split all eleven weekly plans into preparation overviews, ordered activities and curriculum evidence. Updated incoming links, source guidance and generated reports. Verified budgets, check identities, navigation, privacy and renderer drift. Unspecified activities remain explicitly marked as drafts.
<!-- SECTION:FINAL_SUMMARY:END -->
