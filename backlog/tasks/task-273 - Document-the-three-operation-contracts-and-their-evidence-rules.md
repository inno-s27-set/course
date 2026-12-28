---
id: TASK-273
title: Document the three operation contracts and their evidence rules
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T12:46:55Z'
updated_date: '2026-12-28T12:57:16Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/helpers/README.md
  - lectures/lecture-03/session.ncl
documentation:
  - doc-19
modified_files:
  - design/operations.md
  - design/README.md
  - design/model.md
  - design/helpers/README.md
ordinal: 168000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current activity contract treats instructor explanations and student actions alike. Authors need to distinguish exposure, practice, assessment and steps taken solely to complete a task before migrating course sources.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A field reference linked from the design index and model covers Demonstration, LearningOperation and AssessmentOperation, including required, optional and forbidden fields, permitted references, empty lists and coverage effects.
- [x] #2 Worked examples distinguish Lecture 3 trace-writes from an active student prediction, Lab 7 locate-handler from intended practice, and an instructor demonstration from a student demonstration for judgment.
- [x] #3 Resolve and record how knowledge actions, whole competencies, tools, quiz sampling and incidental solution steps are represented without inventing exact-level evidence. Identify genuine catalogue gaps for review.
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
1. Compare DOC-19 with the transitional contracts, Lecture 3, Lab 7 and all 45 quiz solutions.
2. Write and link an authoring reference with field rules, evidence boundaries, worked examples and catalogue review findings. Distinguish current validation from the migration target.
3. Check links, examples, quiz counts and diff. Leave validators and source migration to TASK-274 and TASK-272.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The matrix and worked examples in design/operations.md keep knowledge actions attached to the actor and tool classification independent. Whole competencies support broad sampling without implied proficiency. Incidental solution work stays within judged steps. Reviewed 45 printed selections and identified storage prediction and debugger frame selection for catalogue review if separately targeted. Lab 7 lacks the explanation for Basic smoke-check practice. No new levels or private source changes.

Checked incoming and outgoing links and anchors, whitespace, and all four Nickel excerpts by exporting against the registry. Verified nine quizzes with five selections each and sampling counts of 3 recognize, 40 apply and 2 explain. Scoped git diff --check passed. Unrelated pre-existing whitespace in backlog/TODO.md remains. Skipped renderers and full tests because only authored documentation changed. New contract validation belongs to TASK-274.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Linked the three operation contracts from the design index, model and transitional guide. Documented evidence rules and worked examples for Lecture 3, Lab 7 and assessed demonstrations. Verified registry references, links and quiz inventory. Validators and source migration remain in TASK-274 and TASK-272.
<!-- SECTION:FINAL_SUMMARY:END -->
