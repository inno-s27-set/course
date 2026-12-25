---
id: TASK-179
title: Reuse outcome and teaching records across Nickel plans, labs and lectures
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T20:37:07Z'
updated_date: '2026-12-24T20:45:16Z'
labels: []
dependencies: []
references:
  - design/plans/plan/PLAN-07/outcomes.ncl
  - design/helpers/plans.py
  - labs/lab-04/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-07/lab/exercises/exercise-03/exercise.ncl
documentation:
  - design/helpers/README.md
  - doc-8
modified_files:
  - design/plans/teaching.ncl
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/problems.py
  - design/helpers/test_plans.py
  - design/helpers/test_problems.py
  - design/helpers/test_exercises.py
  - design/plans/review.md
  - design/curriculum/competencies.html
  - design/curriculum/tools.md
  - labs
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/brief.md
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/brief.md
type: enhancement
ordinal: 107000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-161 established plan-owned outcomes. Activities reference qualified IDs, but instructors still copy action and criterion text into exercise goals and evidence. Weekly plans also repeat details maintained in teaching materials. These copies can drift when instructors revise a lesson. Instructors author plans with the pinned private labs checkout available. Students read generated materials independently.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each detailed plan’s outcomes.ncl is the single source of truth. Plans, lectures and exercises can access full outcomes by stable key while exported references retain their qualified IDs.
- [x] #2 Week 4 exercises 2 and 3 reuse outcome actions and criteria in instructor goals. Week 7 exercises 2–4 reuse all five matching criteria in instructor evidence. Rendered wording is preserved.
- [x] #3 Plans 03, 04 and 07 reuse equivalent lab, exercise and lecture data for materials, support, instructions and software needs wherever duplicated. Weekly context, assessment choices, tested tools and distinct evidence prompts remain explicit.
- [x] #4 Authoring guidance states which record owns each shared field and demonstrates reuse with the pinned labs checkout. Plan imports do not require a fallback for absent private labs.
- [x] #5 Tests show a single criterion edit reaches its consumers and invalid references fail validation. All 11 plans validate and affected generated reports and student pages pass drift checks without exposing instructor content.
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
1. Index the existing ordered outcome definitions by key in Nickel, keeping registry IDs and plan order intact.
2. Reuse the seven instructor texts and compose weekly fields from the pinned teaching records per doc-8.
3. Add propagation and validation coverage, update author guidance, regenerate and verify reports and student pages.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept ordered outcomes and qualified registry links intact. teaching.ncl indexes full records by key or activity ID without importing an assembled plan. The pinned instructor checkout replaces the temporary schedule stub. Public lecture validation remains available. Labs commit 7e3d34b changes five exercises. Their complete Nickel exports matched the originals byte for byte. The updated course pin is staged locally.

All 129 design tests passed, including the three new propagation and lookup tests. Used /usr/bin/python3 for PyYAML after the default interpreter lacked it. Validated 11 plans and checked wiki, nine generated reports/registries, ten lab sets and the public fixture. No design checks skipped. Scoped whitespace checks passed. An unrelated existing trailing space remains in syllabus.md.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reused seven instructor texts and shared teaching records for Plans 03, 04 and 07. Preserved qualified activity links, assessment choices and student pages. Updated instructor guidance and generated reports. All plan, test and drift checks passed. The private labs commit 7e3d34b is local and must be published before other checkouts can fetch the updated pin.
<!-- SECTION:FINAL_SUMMARY:END -->
