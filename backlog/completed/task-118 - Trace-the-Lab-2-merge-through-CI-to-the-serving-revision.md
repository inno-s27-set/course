---
id: TASK-118
title: Trace the Lab 2 merge through CI to the serving revision
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:36:51Z'
updated_date: '2026-12-27T22:23:33Z'
labels:
  - curriculum
dependencies:
  - TASK-115
references:
  - design/plans/plan/PLAN-02/plan.ncl
  - labs/lab-02/lab/lab.ncl
documentation:
  - doc-3
  - doc-16
modified_files:
  - design/competencies/cmp/prepare-change.md
  - design/competencies/cmp/prepare-change.ncl
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.ncl
  - design/curriculum/expectations.md
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_revision_release.py
  - design/labs/README.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-02/brief.md
  - design/plans/plan/PLAN-02/plan.ncl
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/review.md
  - design/registry-ids.ncl
  - design/registry.ncl
  - design/revision.md
  - wiki/README.md
  - wiki/integration.md
  - wiki/integration.ncl
  - wiki/registry.ncl
  - labs/lab-02/.github/workflows/tally.yml
  - labs/lab-02/README.md
  - labs/lab-02/check.py
  - labs/lab-02/lab.py
  - labs/lab-02/lab/exercises/exercise-01/README.md
  - labs/lab-02/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-02/lab/exercises/exercise-02/README.md
  - labs/lab-02/lab/exercises/exercise-02/change.patch
  - labs/lab-02/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-02/lab/exercises/exercise-03/README.md
  - labs/lab-02/lab/exercises/exercise-03/exercise.ncl
  - labs/lab-02/lab/exercises/exercise-04/README.md
  - labs/lab-02/lab/exercises/exercise-04/exercise.ncl
  - labs/lab-02/lab/lab.ncl
  - labs/lab-02/polls.py
  - lectures/lecture-02/session.ncl
ordinal: 79000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A merged correction may leave the old code running. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Trace two poll links through the merge, deployment and external response.
- [x] #2 Contrast a stale deployment with the corrected revision using both links.
- [x] #3 Separate repository evidence from running build identity.
- [x] #4 The Week 2 plan, scheduled exercises, instructor brief and generated reviews reconcile time, decisions, tools, support, evidence and software needs with explicit unresolved gaps.
- [x] #5 Worked commands compare the supplied change with CI logs and the live revision without assuming deployment succeeded.
- [x] #6 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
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
1. Supply a standalone Lab 2 baseline, regression, correction, tally workflow and revision-bound HTTP staging process.
2. Detail the four exercises and lecture, align Week 2 outcomes, practice checks and support, and regenerate reviews.
3. Test an isolated release through merge, stale responses, deployment and reset. Run design checks and record hosted rehearsal gaps.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Implemented four guided exercises, a two-commit release recipe, push workflow and HTTP replay. The isolated release test keeps the fault running through a real merge, then verifies the merge and reset. Added three integration concepts and a trace-approval indicator to the existing change competency. All 11 plans validate. Local submodule commits are staged for validation only, with publication and hosted VM rehearsal outstanding.

The process captures the exact Git snapshot at launch so checkout movement cannot change its identity. The tally-only workflow intentionally leaves both URLs unchecked. Tested its shell step with synthetic push metadata and exercised HTTP from a separate process. All 11 plans, wiki, renderer drift and lab README checks passed. Full pytest had 364 passes and one stale event count, updated from 446 to 561 and passed on rerun. Changed files pass whitespace checks. Pre-existing whitespace in backlog/TODO.md was left untouched. No live GitHub accounts or teaching VM were used.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Replaced four Lab 2 drafts with a resettable two-poll investigation and aligned the 90-minute lecture and 180-minute lab. Added revision identity, protected merge, CI outcome and approval evidence. Verified stale responses across a real local merge and both corrected destinations after replacement. Hosted review, VM routing, timing and instructor review remain unverified. The five Week 1 quiz items in QUIZ-02 still lack indicator levels. Private submodule commits remain local.
<!-- SECTION:FINAL_SUMMARY:END -->
