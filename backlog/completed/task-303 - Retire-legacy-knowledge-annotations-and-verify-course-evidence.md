---
id: TASK-303
title: Retire legacy knowledge annotations and verify course evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T09:56:46Z'
updated_date: '2026-12-30T12:20:20Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-300
  - TASK-301
  - TASK-302
references:
  - design/contracts.ncl
  - design/curriculum/knowledge-index.ncl
  - design/helpers/plans.py
  - design/helpers/tests
  - design/operations.md
  - design/model.md
  - design/helpers/README.md
  - design/AGENTS.md
  - design/curriculum/progression.md
documentation:
  - doc-24
modified_files:
  - design/AGENTS.md
  - design/contracts.ncl
  - design/curriculum/knowledge-index.ncl
  - design/curriculum/reviews/knowledge-pilot.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_operation_levels.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/test_prerequisites.py
  - design/helpers/tests/test_progression.py
  - design/helpers/tests/test_quiz_questions.py
  - design/helpers/tests/test_tool_claims.py
  - design/helpers/tests/test_tools.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/helpers/tests/test_weekly_intent.py
  - design/model.md
  - design/operations.md
ordinal: 180000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once the weekly plans and pinned materials use doc-24, retaining two authoring formats would let authors separate a performance from the relationship it belongs to again. Reviewers need to see that the migration preserves the evidence behind each claim and any genuine gaps.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel and Python enforce doc-24 across the course. Legacy operation knowledge annotations, relationship concepts and principles lists, old weekly target forms and migration fallbacks are gone. Regression tests reject obsolete declarations even when empty and retain valid supporting actions and quiz exceptions.
- [x] #2 Author guides, examples and maintained fixtures agree on the final syntax and actor rules. They describe practice as attempting a performance, cover recognition, recall, explanation and application, and distinguish introducing an item from assessing a student response.
- [x] #3 Compare knowledge and level evidence with fb1299e and its pinned materials by source, operation, relationship, item, action and exact level. Explain additions, removals and unresolved claims without publishing private content. Check for lost guidance, changed cases, altered tool claims and duplicate checks or minutes.
- [x] #4 All eleven plans, relevant Nickel and Python tests, pinned lecture, lab and quiz checks, regenerated reports and drift checks pass. Weekly intent, progression, coverage, prerequisites and revision agree on the supported evidence with grading and sampling unchanged.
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
1. Remove compatibility paths and migrate maintained fixtures and guides.
2. Compare resolved schedules and weekly targets against fb1299e with its pins, retaining aggregate evidence only.
3. Regenerate reviews and verify plans, tests and drift.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Closed the Nickel operation records and removed the compatibility readers so even empty legacy fields fail. Kept level-only records, supporting actions and quiz exceptions. Compared resolved sources against fb1299e with each revision's pins. The aggregate review in design/curriculum/reviews/knowledge-pilot.md explains the teaching and quiz differences without exposing private material. All 540 tests passed across split runs and focused reruns after correcting two stale fixtures. All 11 plans, pinned materials, wiki, lab and quiz checks passed. Regenerated all 15 reports and verified no drift. No skipped checks.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Nickel and Python now enforce doc-24 as the sole authoring format. Updated guides, fixtures and regression tests. All 178 exact level references matched across 173 operations. Guidance, tool claims, minutes, question counts, sampling and grading stayed unchanged. The review documents three teaching corrections and one quiz reclassification. The 12 private evidence gaps remain open, as do the preparation and independent performance questions tracked in TASK-192 and TASK-221.
<!-- SECTION:FINAL_SUMMARY:END -->
