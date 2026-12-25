---
id: TASK-177
title: Define engineering problems in their teaching context
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T19:41:54Z'
updated_date: '2026-12-24T19:48:32Z'
labels: []
dependencies: []
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/contracts.ncl
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/glossary.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/relationships.md
  - design/helpers/render_competencies.py
  - design/helpers/render_scope.py
  - design/helpers/test_exercises.py
  - design/helpers/test_plans.py
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/model.md
  - design/plans/README.md
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/review.md
  - design/problems/README.md
  - design/problems/prob/PROB-001.md
  - design/problems/prob/PROB-002.md
  - design/problems/prob/PROB-003.md
  - lectures/lecture-03/session.ncl
  - lectures/lecture-04/session.ncl
  - lectures/lecture-07/build.ncl
  - lectures/lecture-07/instructor.pdf
  - lectures/lecture-07/main.typ
  - lectures/lecture-07/session.ncl
  - design/helpers/problems.py
  - design/helpers/test_problems.py
  - design/plans/session.ncl
ordinal: 105000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A separate catalogue detaches observations from the questions they motivate and requires manual link maintenance. Authors still need to find problems throughout the course.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A shared Nickel contract tags and validates local problem records.
- [x] #2 Discover nested problems across teaching sources including unscheduled exercises.
- [x] #3 Move useful cases to teaching sources and retire catalogue IDs and dependencies.
- [x] #4 Update guidance, generated views and tests.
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
Add the agreed tagged contract and recursive discovery over evaluated teaching sources. Move storage and tally cases into lecture activities and networking into its session. Separate the weekly question, remove catalogue links, regenerate and test.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved the three cases into the storage demonstration, networking session and tally prediction. Adapted the last case to the actual lecture voters and split. Removed reverse exercise lists and split the weekly question from the validated problem. Discovery groups identical exported values while preserving every location. The labs working tree is ahead by one TODO file, so generated reviews and tests use an isolated copy at the pinned labs commit.

124 tests passed across 13 suites. Wiki, plan validation and all nine design renderer checks passed with the pinned labs. Discovery returned three cases at six evaluated locations. The lecture 7 build succeeded, instructor labels have no old IDs and projected text was unchanged. Scoped git diff --check passed. No changes to pre-existing submodule revisions or syllabus edits.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Local tagged Nickel problems replace the catalogue. Weekly reviews show the cases in context and problems.py finds them across teaching entry points, including unscheduled exercises. Validation passed. Standalone files outside these entry points can be supplied explicitly. Private exercises require a labs checkout.
<!-- SECTION:FINAL_SUMMARY:END -->
