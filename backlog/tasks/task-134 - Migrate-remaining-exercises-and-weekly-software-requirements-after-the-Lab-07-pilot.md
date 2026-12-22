---
id: TASK-134
title: >-
  Migrate remaining exercises and weekly software requirements after the Lab 07
  pilot
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T16:29:41Z'
updated_date: '2026-12-22T17:30:44Z'
labels:
  - curriculum
dependencies:
  - TASK-131
references:
  - design/exercises/README.md
  - design/software-variants/README.md
  - design/plans/plan/PLAN-003/plan.ncl
  - design/plans/plan/PLAN-004/plan.ncl
documentation:
  - doc-5
modified_files:
  - >-
    backlog/docs/doc-3 -
    From-competency-progression-to-exercise-requirements-and-instructor-briefs.md
  - >-
    backlog/docs/doc-3 -
    From-competency-progression-to-weekly-software-builds.md
  - >-
    backlog/tasks/task-117 -
    Detail-Week-1-environment-setup-and-Python-tally-and-its-software-brief.md
  - >-
    backlog/tasks/task-118 -
    Detail-Week-2-merge-and-staging-verification-and-its-software-brief.md
  - >-
    backlog/tasks/task-119 -
    Detail-Week-4-staging-reachability-and-its-software-brief.md
  - >-
    backlog/tasks/task-120 -
    Detail-Week-5-poll-ownership-and-its-software-brief.md
  - >-
    backlog/tasks/task-121 -
    Detail-Week-6-handler-debugging-and-its-software-brief.md
  - >-
    backlog/tasks/task-122 -
    Detail-Week-8-regression-test-adequacy-and-its-software-brief.md
  - >-
    backlog/tasks/task-123 -
    Detail-Week-9-latency-investigation-and-its-software-brief.md
  - >-
    backlog/tasks/task-124 -
    Detail-Week-10-supervised-fault-investigation-and-its-software-brief.md
  - >-
    backlog/tasks/task-125 -
    Detail-Week-11-frozen-submission-defense-and-its-software-brief.md
  - >-
    backlog/tasks/task-126 -
    Review-progression-and-software-scope-after-all-eleven-plans-are-detailed.md
  - design/curriculum/competencies.html
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/exercises/ex/EX-001.md
  - design/exercises/ex/EX-001.ncl
  - design/exercises/ex/EX-002.md
  - design/exercises/ex/EX-002.ncl
  - design/exercises/ex/EX-003.md
  - design/exercises/ex/EX-003.ncl
  - design/exercises/ex/EX-004.md
  - design/exercises/ex/EX-004.ncl
  - design/exercises/ex/EX-005.md
  - design/exercises/ex/EX-005.ncl
  - design/exercises/ex/EX-007.md
  - design/exercises/ex/EX-007.ncl
  - design/exercises/ex/EX-008.md
  - design/exercises/ex/EX-008.ncl
  - design/exercises/ex/EX-009.md
  - design/exercises/ex/EX-009.ncl
  - design/exercises/ex/EX-010.md
  - design/exercises/ex/EX-010.ncl
  - design/exercises/ex/EX-011.md
  - design/exercises/ex/EX-011.ncl
  - design/exercises/ex/EX-012.md
  - design/exercises/ex/EX-012.ncl
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render_scope.py
  - design/helpers/test_briefs.py
  - design/helpers/test_competencies.py
  - design/helpers/test_exercises.py
  - design/helpers/test_plans.py
  - design/helpers/test_readiness.py
  - design/plans/README.md
  - design/plans/plan/PLAN-001/README.md
  - design/plans/plan/PLAN-001/brief.md
  - design/plans/plan/PLAN-001/plan.ncl
  - design/plans/plan/PLAN-002/README.md
  - design/plans/plan/PLAN-002/brief.md
  - design/plans/plan/PLAN-002/plan.ncl
  - design/plans/plan/PLAN-003/README.md
  - design/plans/plan/PLAN-003/brief.md
  - design/plans/plan/PLAN-003/plan.ncl
  - design/plans/plan/PLAN-004/README.md
  - design/plans/plan/PLAN-004/brief.md
  - design/plans/plan/PLAN-004/plan.ncl
  - design/plans/plan/PLAN-005/README.md
  - design/plans/plan/PLAN-005/brief.md
  - design/plans/plan/PLAN-005/plan.ncl
  - design/plans/plan/PLAN-006/README.md
  - design/plans/plan/PLAN-006/brief.md
  - design/plans/plan/PLAN-006/plan.ncl
  - design/plans/plan/PLAN-008/README.md
  - design/plans/plan/PLAN-008/brief.md
  - design/plans/plan/PLAN-008/plan.ncl
  - design/plans/plan/PLAN-009/README.md
  - design/plans/plan/PLAN-009/brief.md
  - design/plans/plan/PLAN-009/plan.ncl
  - design/plans/plan/PLAN-010/README.md
  - design/plans/plan/PLAN-010/brief.md
  - design/plans/plan/PLAN-010/plan.ncl
  - design/plans/plan/PLAN-011/README.md
  - design/plans/plan/PLAN-011/brief.md
  - design/plans/plan/PLAN-011/plan.ncl
  - design/plans/review.md
  - design/problems/prob/PROB-003.md
  - design/software-variants/README.md
  - design/software-variants/briefs/SV-001.md
  - design/software-variants/briefs/SV-002.md
  - design/software-variants/briefs/SV-003.md
  - design/software-variants/briefs/SV-004.md
  - design/software-variants/briefs/SV-005.md
  - design/software-variants/briefs/SV-006.md
  - design/software-variants/briefs/SV-008.md
  - design/software-variants/briefs/SV-009.md
  - design/software-variants/briefs/SV-010.md
  - design/software-variants/briefs/SV-011.md
ordinal: 95000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weeks 3 and 4 already schedule exercises. Other EX proposals and weekly variants contain requirements that could be lost if only scheduled exercises were migrated. Preserve existing design work without inventing runnable labs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Weeks 3 and 4 schedule their EX records with local activities. Each remaining proposal has an explicit disposition, retaining meaningful links to problems, operations and competencies.
- [x] #2 All remaining weekly software requirements are accounted for in exercise-local requirements, lab implementation references, lecture or assessment material, shared setup guidance or documented retirements. Preserve meaningful fixtures, acceptance checks, constraints and unresolved gaps.
- [x] #3 All eleven plans and generated reviews work without weekly variant records or shared capability IDs. Compare timing, coverage and readiness before and after migration and explain changes.
- [x] #4 Update the guidance in doc-3 and outstanding TASK-117 through TASK-126 criteria that still request weekly variants, preserving their teaching and review goals.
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
1. Capture current plan timing, coverage and readiness.
2. Move scheduled practice into draft EX-001 and EX-002, retain proposal links and place other software needs beside their teaching or assessment use.
3. Update author guidance and outstanding task criteria. Regenerate and compare reviews, test without catalogs and record limitations.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared resolved plans before and after migration. All eleven session and investigation budgets, outcomes, competency targets, check evidence and checkpoint positions match. Week 3 retains 15 + 35 + 50 minutes and Week 4 retains 35 + 35 + 30, each with 80 routine minutes. Teaching roles match except for the Week 4 container inspection prerequisite moved from the old software assumptions to EX-002/probe. It follows guided Week 3 practice and exposes a missing tool choice without adding practice. Week 3 alone changes summary readiness from complete implementation specification to gaps because the scheduled EX is a draft. Build, instructor review and rehearsal statuses are unchanged.

Retained standalone recovery and build checks, moved the other activities and their outcomes to draft EX records and kept eight outline requirements verbatim. The proposal table preserves possible teaching links without granting credit. All 78 tests and six drift checks passed. Regeneration and drift checks in a copy without either catalog matched, apart from the expected unverified Week 7 status without the Git pin. Local Markdown links and anchors passed. Scoped git diff --check passed. The full diff has pre-existing whitespace in syllabus.md line 208. No live rehearsal was attempted.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All eleven plans generate local briefs. EX-001 and EX-002 retain timing and evidence as drafts. Nine proposals have explicit dispositions. Updated doc-3 and TASK-117 through TASK-126. Verified all reviews without the catalogs, six drift checks and 78 tests. Week 3 now reports the missing implementation. Week 4 still needs tool selections. Catalog and reader retirement remains TASK-135.
<!-- SECTION:FINAL_SUMMARY:END -->
