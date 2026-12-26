---
id: TASK-228
title: Key plan, lab and exercise checks by local ID in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T16:58:42Z'
updated_date: '2026-12-26T17:50:16Z'
labels: []
dependencies: []
references:
  - design/plans/plan/PLAN-07/plan.ncl
modified_files:
  - design/contracts.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_labs.py
  - design/labs/README.md
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/review.md
  - labs
ordinal: 151000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Checks are referenced by name across assessment and curriculum records. Their definitions currently require searching an array. Quiz blueprint rows in assessment/quizzes lack local IDs and are outside this change.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Plan, lab and exercise checks are fields keyed by the existing local ID within each owner, with no repeated ID in the definition.
- [x] #2 Each explicit order list appears immediately above its corresponding record. Validation rejects duplicate, missing and unknown keys, with tests for each case.
- [x] #3 Regression tests preserve check IDs, checkpoint and outcome links, curriculum mappings and rendered check order.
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
1. Reuse the Nickel ordering helper for named check definitions and derive ordered exports with local IDs. 2. Migrate plan, lab and exercise owners and document the convention. 3. Test invalid orders, links, classifications and rendered order. Commit the labs revision locally, stage its pin and verify generated reviews and the suite.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated 13 checks across 10 owners. The weekly plan already uses check for its summary, so check-by-id provides the same lookup path for all owners. The shared contract derives id from the field name and contracts.ordered enforces a permutation while retaining the existing JSON arrays. Compared all ten JSON exports before and after with sorted object keys and preserved array order. They matched exactly. Labs commit 96bef65 is pinned locally. Regeneration changed one source link and three readiness input revisions.

All 227 tests and 214 subtests passed, including direct access, invalid orders, outcomes, checkpoints, classifications, competency targets and rendered order. Wiki, 11 plans, all renderer checks and ten lab README checks plus fixture passed. No checks skipped. Task diff passes whitespace checks. Unrelated existing backlog/TODO.md whitespace left untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Keyed all 13 checks by local ID, preserved ordered exports and updated authoring guides and generated reviews. All tests and drift checks passed. Quiz blueprints remain unchanged. Publish labs commit 96bef65 before sharing the course pin.
<!-- SECTION:FINAL_SUMMARY:END -->
