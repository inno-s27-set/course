---
id: TASK-333
title: Expose entity-type on teaching and assessment definitions
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T15:54:21Z'
updated_date: '2026-12-31T16:06:33Z'
labels:
  - nickel
dependencies: []
references:
  - design/contracts.ncl
documentation:
  - doc-31
  - doc-30
modified_files:
  - design/contracts.ncl
  - design/assessment/quiz.ncl
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/helpers/plans.py
  - design/helpers/tests/test_teaching_entities.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/plans/test_lectures.py
  - design/model.md
ordinal: 168000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab schedules assign identities after authoring, and local lecture IDs give little indication of the record type. Consumers need a consistent discriminator across both stages and across the two kinds of assessment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab, exercise (including draft), lecture, slide, lab and lecture activity, operation, quiz and check contracts supply the doc-31 types wherever these definitions are independently identified.
- [x] #2 Tests cover omitted and conflicting tags, local and scheduled IDs, and quiz and checkpoint checks retaining their existing kind.
- [x] #3 Representative full exports differ only by entity-type. Property groups and embedded problems remain untagged, and student and instructor views retain their existing content.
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
1. Capture representative full exports for plans, scheduled and standalone exercises, drafts and quizzes.
2. Add singleton defaults to the defining contracts and document the mapping.
3. Test tag defaults, conflicts, local and scheduled identity and assessment kinds. Compare exports and validate generated views.

Align the lecture sequence test with the new Slide field while keeping all expected teaching data fixed.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Put singleton enum defaults on shared operation, check and lecture contracts so every authoring and scheduling path inherits the same type. Keep assessment kind and ID derivation independent. Python operation validators accept the new field and reject conflicting values while retaining support for untagged inputs.

Compared eight full JSON exports before and after for PLAN-01, PLAN-06, PLAN-07, QUIZ-02, the local and scheduled lab-07 fixture, relationship-actions and a standalone Lab 6 draft. The exports were identical after removing 196 entity-type fields across all nine types. All 11 plans validated.

201 focused teaching entity, operation relationship and check tests passed. Wiki, record, registry and scope drift checks passed, including generated student and instructor views. The coordinator is running remaining repository-wide checks before commit.

The full suite identified ten lecture slide snapshot mismatches. Added the expected Slide tag when reading the sequence fixture, keeping all existing expected fields unchanged. Reran test_lectures.py with all 12 tests and 46 subtests passing. Both explorer exports remained byte-identical and browser, Svelte and build checks passed.

The coordinator reproduced the Week 1 readiness input revision drift on the original HEAD and excluded that unrelated change. Remaining renderer and lab checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added and documented contract-supplied entity types for teaching and assessment definitions. Local and scheduled records share their type, checks preserve their method, and embedded groups remain untagged. Representative exports changed only by the new field. All focused checks passed with no outstanding implementation work.
<!-- SECTION:FINAL_SUMMARY:END -->
