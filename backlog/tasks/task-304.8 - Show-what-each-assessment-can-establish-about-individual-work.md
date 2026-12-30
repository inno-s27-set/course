---
id: TASK-304.8
title: Show what each assessment can establish about individual work
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:56Z'
updated_date: '2026-12-30T18:03:21Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.6
  - TASK-304.7
references:
  - design/assessment/assessment.md
  - design/assessment/competency-evidence.md
  - design/assessment/exam.md
  - design/assessment/grading.md
  - design/curriculum/competencies.ncl
  - design/helpers/tests/test_operation_checks.py
  - TASK-192
  - TASK-221
  - TASK-230
documentation:
  - doc-25
  - doc-9
  - doc-10
  - doc-24
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render/render_assessment.py
  - design/helpers/tests/test_assessment_view.py
  - design/views/assessment.md
parent_task_id: TASK-304
type: feature
ordinal: 189000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors reviewing a quiz, checkpoint or exam need to know what students must decide and whether comparable practice came first. A group result, a sampled demonstration and a decision made without help support different judgments. Keep these findings separate from grading policy and the private assessment bank.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/views/assessment.md connects publishable quiz, exercise, practical check and exam evidence to the exact target, prior preparation, supplied help and sampling or eligibility conditions. Link to the relevant weekly evidence and assessment policy.
- [x] #2 Readers can identify demands beyond expectations, missing prior practice, objectives without a mapped check, and evidence limited to a group, a sample or guided work. Distinguish optional practice, unknown coverage and mandatory individual evidence.
- [x] #3 Tests cover several operations contributing to one check, an unmatched action, a sampled check and the Week 10–11 investigation and defense. Findings agree with preparation and progression and do not change grading, eligibility or targets.
- [x] #4 Public outputs omit private questions, answers, restricted criteria and identifying student data. The review remains useful when an assessment mapping is incomplete.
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
1. Group publishable assessment targets by check from shared demand paths and compare them to exact expectations and earlier practice.
2. Link weekly evidence, policy and the exam pilot, separating sampling, participation and individual work.
3. Test rollups, incomplete mappings, privacy, preparation and progression agreement, then regenerate and check the review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Use the shared preparation rollups for one judgment per target and the progression rules for missing checks. Compare exact prior practice separately because a matching action alone does not establish decision scope or support. Only expose validated IDs and classifications from assessment inputs. Exercise samples follow the pilot classifications. A quiz source competency establishes eligibility alone. Keep exam intent separate from exact scheduled checks.

93 tests passed across test_assessment_view, test_operation_checks, test_preparation and test_progression_view. The assessment renderer --check and git diff --check on design passed. The privacy test replaced private free text and student fields without changing the output. Full suite and unrelated renderers skipped for this view-only change.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the weekly assessment review and regeneration instructions. All 63 scheduled checks are represented, including 12 with no exact assessment target mapped. The exam pilot and practical checks retain their existing eligibility and grading rules. Exact defense levels remain open. All 93 focused tests and the assessment drift check passed.
<!-- SECTION:FINAL_SUMMARY:END -->
