---
id: TASK-301
title: Migrate lecture, lab and checkpoint knowledge targets
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T09:56:34Z'
updated_date: '2026-12-30T11:55:18Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-299
references:
  - lectures
  - labs
  - design/helpers/fixtures/lab-07
  - design/curriculum/progression.md
  - design/curriculum/reviews/knowledge-pilot.md
  - design/operations.md
  - TASK-192
  - TASK-221
documentation:
  - doc-24
modified_files:
  - design/coverage.md
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/reviews/knowledge-pilot.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/fixtures/knowledge-demands.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/fixtures/operation-checks.ncl
  - design/helpers/fixtures/operation-levels.ncl
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/test_check_rendering.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_operation_levels.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/test_progression.py
  - design/helpers/tests/test_quiz_questions.py
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/review.md
  - design/revision.md
  - labs
  - lectures
ordinal: 178000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lecture demonstrations, student attempts and checkpoint responses make different claims about the same material. At fb1299e three operation links have no classified knowledge action. The actual prompts and supplied help determine which claims the course can keep when the separate annotation disappears.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All lecture and lab operations, checkpoint solution steps and maintained teaching fixtures use doc-24. Each introduction lists items as exposure. Each knowledge prerequisite, practice target and assessment target names its supported action. Operation-level knowledge annotations and separate relationship concepts and principles lists are gone.
- [x] #2 Review the loopback claim in Lab 4 explain-destinations and the composite-key claims in Lab 7 join-accounts and group-filtered-choices against instructions and help. Record the evidence for each retained, revised or removed claim and preserve unresolved questions for review without defaulting to apply.
- [x] #3 Lab 3 mount-demo keeps the prediction and explanation as distinct performances in one check. Week 7 distinguishes guided composite-key application and explanation, tally prediction, assumed application in diagnosis and the explanation sampled at the checkpoint.
- [x] #4 Lecture and lab revisions pinned by the course agree with the migrated sources, fixtures, generated pages and reviews. Compare evidence with fb1299e by operation and relationship. Preserve student instructions, order, minutes, assistance, exact levels, derived tools and checkpoint sampling.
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
1. Compare the pinned sources with fb1299e and inspect prompts, help and fixture uses.
2. Move actions into relationships, document evidence judgments and verify operation equivalence.
3. Commit the two local teaching revisions, refresh reviews and run drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared normalized exports at the fb1299e teaching pins with labs 6353c89 and lectures 75a3e31. All 101 lab and 27 lecture operations retained their identities, ordering, minutes, guidance, exact levels, derived tools and checkpoint structure. The only scheduled target changes are guided loopback explanation and removal of two unsupported key prerequisites. See design/curriculum/reviews/knowledge-pilot.md for the prompts and open support questions. The seven Lab 7 fixture operations add recognition for marking events and application for sketching or matching current choices. All 11 plans and ten lab page sets plus the fixture validated.

All eight schedule renderers regenerated and passed --check. The full suite passed 526 tests and 724 subtests with seven stale assertions during migration. The focused rerun passed 268 tests including the updated parameter case, six unchanged failure IDs passed --lf, and all 18 operation coverage tests passed after the last cleanup. No affected checks skipped. Unrelated catalogue renderers were outside the change.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated lectures, labs, checkpoint solutions and teaching fixtures to doc-24. Refreshed reviews and verified operation-level differences against fb1299e. The mount prediction and explanation still share one check. Week 7 practice, requirements and sampling remain separate. Review unaided choices under TASK-192 and TASK-221. Local submodule commits need publication before other checkouts can fetch the pins.
<!-- SECTION:FINAL_SUMMARY:END -->
