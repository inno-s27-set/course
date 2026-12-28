---
id: TASK-271
title: Support explicit competency relationships on course operations
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T11:28:16Z'
updated_date: '2026-12-28T11:49:52Z'
labels: []
dependencies: []
references:
  - design/contracts.ncl
  - design/helpers/plans.py
  - design/curriculum/knowledge-index.ncl
documentation:
  - doc-19
modified_files:
  - design/AGENTS.md
  - design/contracts.ncl
  - design/curriculum/knowledge-index.ncl
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/weekly_intent.py
  - design/helpers/tests/test_operation_relationships.py
ordinal: 166000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors currently need the operation role and context to interpret competencies. Make the relationship visible while existing lecture, lab and assessment sources still load. Keep knowledge actions, tool classifications and activity dependencies separate.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Activities use LearningOperation and checks use AssessmentOperation. The parent selects the contract without a separate kind field. Guidance remains independent of the relationship.
- [x] #2 Nickel and Python reject conflicting references to the same level, mixed legacy and new target syntax, and relationships invalid for the operation context. Different levels of one indicator can coexist.
- [x] #3 Equivalent legacy and explicit examples produce the same prerequisite, teaching, practice and assessment evidence, including assume and introduce roles.
- [x] #4 Every operation in the new syntax explicitly declares requires. An empty list means no prerequisites. Nickel and Python reject omission. Author guidance distinguishes this from activity ordering.
- [x] #5 LearningOperation records must have a nonempty introduces or practises list, or both for distinct targets. AssessmentOperation records must have a nonempty assesses list. Tests reject missing, empty-only and wrong-context targets.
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
1. Add context-specific Nickel contracts and matching Python validation with compatibility for existing operation shapes.
2. Route explicit relationships through coverage, the knowledge index and report consumers. Document authoring and legacy ambiguity.
3. Test rejection and evidence parity, validate pinned plans and check generated reports.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The parent selects learning or assessment fields. Strict contracts and Python allow_legacy=False reject incomplete new records. Default loaders retain ambiguous legacy forms because Lecture 7 already uses introduces without requires and some steps carry only prerequisites, knowledge or tools. TASK-272 can remove that compatibility after migration. Exact level IDs are compared after registry resolution. Check prerequisites are recorded separately from assessed levels. Knowledge actions, tool classification and ordering remain separate.

Validated 11 weekly plans. All 401 existing tests and 523 subtests passed. The separate relationship suite passed 34 tests covering strict validation, parent selection, evidence parity and regrouping. Wiki validation, all design renderers and drift checks, and lab README checks passed with no generated changes. No relevant checks skipped. git diff --check -- design passed. Unrelated pre-existing whitespace in backlog/TODO.md was left untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added explicit learning prerequisites, introductions, practice and assessment targets to Nickel and Python with matching evidence in the knowledge index and reports. Documented authoring rules and verified strict and legacy paths against pinned plans, 401 existing tests, 34 new tests and report checks. TASK-272 owns source migration and removal of legacy input.
<!-- SECTION:FINAL_SUMMARY:END -->
