---
id: TASK-246
title: Keep weekly teaching evidence with the activities and checks that own it
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T13:35:20Z'
updated_date: '2026-12-27T14:32:01Z'
labels:
  - curriculum
dependencies:
  - TASK-245
documentation:
  - doc-13
modified_files:
  - assessment
  - design/assessment/quiz.ncl
  - design/contracts.ncl
  - design/curriculum/reviews/README.md
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-01/plan.ncl
  - design/plans/plan/PLAN-02/plan.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-05/plan.ncl
  - design/plans/plan/PLAN-06/plan.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/plan/PLAN-08/plan.ncl
  - design/plans/plan/PLAN-09/plan.ncl
  - design/plans/plan/PLAN-10/plan.ncl
  - design/plans/plan/PLAN-11/plan.ncl
  - design/plans/review.md
  - design/plans/session.ncl
  - labs
  - lectures
  - design/assessment/exam.ncl
  - design/curriculum/swp-evidence.ncl
  - design/helpers/tests/test_weekly_evidence.py
ordinal: 156000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Coverage and revision need the same weekly inputs. Drafts and reading assignments can carry evidence beyond the scheduled occurrences already exported by Nickel.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each weekly plan exposes the relevant lecture, lab, exercise, reading and check evidence through its references across all eleven weeks.
- [x] #2 Unique local annotations retain source, role, performance, guidance, timing and support where known. Existing schedule facts are derived once.
- [x] #3 Tests cover distinct actions for one item, incomplete drafts, invalid references and the separation of planned and authored evidence.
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
1. Extend teaching and reading contracts and place the inventoried actions and local demands on their lecture, lab, exercise, quiz, check and assessment owners.
2. Traverse plan references using the existing schedule and point resolver, refining the four repeated actions explicitly. Keep the existing report loader for TASK-248.
3. Compare all eleven weeks against the inventory, test draft, reference, reading and stream behavior and run validation and drift checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Stored actions and local demands with their owners in labs c1fadb9, lectures dc87f0b and assessment 0c3118b. Weekly plans import exam and Software Project evidence. weekly_events follows the quiz ID and uses the existing schedule and position resolver. An explicit refinement must resolve to one scheduled link in the same stream. Matching on item and time alone would merge distinct prompts. The legacy report loader stays in place for TASK-248.

Checked all 321 local entries against the eleven source reviews, including 96 unresolved uses. All 95 cited files exist. Normalized quiz question locators to one-based check numbers and derived exercise identity for five Week 7 checkpoints. No plan assigns a reading yet, so a fixture exercises passage and completion handling.

Verified all eleven plans, wiki, all renderer drift checks, ten lab README sets and the public fixture. Regenerated the readiness input fingerprints and tool line links. Updated the slide sequence and lab hint tests to account for nested evidence. Final uv run pytest -q passed 262 tests and 337 subtests. Git whitespace checks passed. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All eleven plans now expose teaching evidence through their owners. The comparison accounts for 321 annotations, four of which refine scheduled actions, leaving 443 planned and 151 authored events. Tests cover incomplete drafts, multiple performances, invalid references, readings and stream separation. Published coverage and revision still use the previous loader pending TASK-248. Private submodule commits are local.
<!-- SECTION:FINAL_SUMMARY:END -->
