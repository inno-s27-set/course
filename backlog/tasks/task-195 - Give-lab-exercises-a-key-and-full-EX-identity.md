---
id: TASK-195
title: Give lab exercises a key and full EX identity
status: Done
assignee: []
created_date: '2026-12-25T17:34:55Z'
updated_date: '2026-12-25T17:42:51Z'
labels:
  - curriculum
dependencies: []
references:
  - design/contracts.ncl
  - design/helpers/plans.py
  - design/labs/exercise.ncl
  - design/labs/draft.ncl
modified_files:
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render_lab_readmes.py
  - design/helpers/test_labs.py
  - design/labs/README.md
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/plans/review.md
  - labs
type: enhancement
ordinal: 141000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab exercise records carried only the local EX-NN in id, unlike activities and operations which already carry a local key plus their full ACT@ and OP@ identity in id. Generated reports already qualified exercise references as EX@LAB-NN//EX-NN downstream, so authored records, contracts and helpers disagreed on the stored form. Scope is lab exercises only, including drafts and the course fixture: the lab exercises record field, plan imports by record field, directory names and coverage review points remain the local EX-NN key.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every authored lab exercise has key EX-NN and id EX@LAB-NN//EX-NN (38 exercises in lab-01..10 plus 2 fixture exercises)
- [x] #2 Exercise and draft contracts accept a local EX-NN or full EX@ id with optional key, and validation rejects a key that differs from the id tail or a fully qualified id outside the owning lab exercise record
- [x] #3 Helpers resolve exercises by slug derived from key or id tail, render_lab_readmes derives the directory from the slug, and local record fields and coverage points remain EX-NN keys
- [x] #4 labs.py validates lab-01 through lab-10 and the fixture, plans.py validates 11 weekly plans, all renderer --check passes, helper test suites pass, and render_lab_readmes --check passes for labs and the fixture
- [x] #5 Authoring docs in design/helpers/README.md and design/labs/README.md document key plus full EX identity for lab exercises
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
1. Broaden exercise/draft contracts: optional key EX-NN, id local EX-NN or full EX@LAB-NN//EX-NN; keep lab_exercise_id as the local key pattern for coverage points
2. Add exercise_slug() in plans.py (key, else id tail) and validate key==tail; labs.py rejects slug/exercise mismatch and full EX@ id outside owning record; render_lab_readmes derives directory from slug
3. Migrate 38 labs submodule exercises and 2 fixture exercises to key + EX@LAB-NN//EX-NN; commit in labs submodule
4. Update tests/docs (helpers README, labs README); regenerate readiness review hashes
5. Validate: labs.py labs+fixture, plans.py, all renderer --check, helper suites, render_lab_readmes --check, Nickel/Prettier format; commit course pin + changes
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Scope decisions: lab exercises only including drafts and fixture; activity/operation precedent mirrored (optional key, slug-or-full id) so synthetic records stay valid; lab exercises record field, plan imports, directories and coverage points remain local EX-NN keys; lab_exercise_id stays the local key pattern and new lab_exercise_ref accepts local or full EX@ id. Fixture let key renamed to let concept because the exercise key field shadows it in the recursive record.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 38 authored lab exercises to key + EX@LAB-NN//EX-NN (labs submodule 7e75a66, pinned in the parent commit carrying this task) plus 2 fixture exercises. Added optional key to the shared exercise and draft contracts (lab_exercise_ref accepts local EX-NN or full EX@ id; lab_exercise_id stays the local key pattern for coverage points). Python derives the local slug via exercise_slug() (key, else last // segment), validate_exercise rejects a key differing from the id tail, labs.py rejects a slug mismatch or a fully qualified EX@ id outside the owning record, and render_lab_readmes derives the directory from the slug. Lab record fields, plan imports and coverage points remain local EX-NN keys. Renamed the fixture let key to let concept (shadowed by the new exercise key field). Regenerated design/plans/review.md readiness hashes for weeks 1-10. Validation: labs.py validates lab-01..10 and the fixture; plans.py validates 11 plans; all renderer --check pass; helper suites pass (labs 10, exercises 14, plans 38, course_coverage 12, format_views 1, competency_records 5, registry 10, readiness 7, briefs 5, competencies 15, tools 10, problems 4, prerequisites 8, workload 3) and wiki tests pass; render_lab_readmes --check passes for labs/lab-01..10 and the fixture; Nickel and Prettier formatting pass.
<!-- SECTION:FINAL_SUMMARY:END -->
