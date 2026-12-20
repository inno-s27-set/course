---
id: TASK-19
title: Adapt recorded project grading guidance to the individual exam
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T08:30:45Z'
updated_date: '2026-12-20T08:56:37Z'
labels: []
dependencies: []
references:
  - design/assessment/exam.md
  - >-
    https://github.com/inno-s27-set/course/blob/a4737b215210eae62c58049b11966ddf07735115/design/assessment/final.md
modified_files:
  - design/README.md
  - design/assessment/exam.md
  - design/assessment/grading.md
type: docs
ordinal: 19000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The earlier brief contains calibration examples and prompting rules that TAs still need. Supplied patches can reveal a cause without evidence of investigation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A linked grading guide distinguishes investigation, explanation, patch comparison, verification and live debugger evidence without double counting.
- [x] #2 A Lecture Polls example, changed-case questions and neutral versus diagnostic prompts illustrate consistent TA judgments.
- [x] #3 Pilot checks cover marking time and consistency. Scoring, minimums and targeted reassessment remain proposals pending validation.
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
1. Link a pilot grading guide from the exam and design index. Separate submitted evidence from individual live performance.
2. Adapt the calibration example to a public Lecture Polls practice case with competing repairs, changed cases and prompting guidance.
3. Specify marking and consistency checks, verify links and run documentation and design checks. Leave retirement of the old brief to TASK-20.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The guide credits distinct conclusions from shared evidence. A patch can suggest a cause, so the practice case separates a hypothesis from a matched trace and uses a reversed switch to expose a misleading repair. Prompt guidance identifies help without importing old score caps. ESLint, local links and anchors, computed practice tallies, git diff --check for design, both renderer drift checks and all six competency tests passed. No generated inputs changed. Human timing and agreement trials remain pending.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Linked a pilot TA guide from the exam and design index. It separates submitted and live judgments, illustrates calibration with Lecture Polls and specifies timing and independent marking checks. Documentation and design checks passed. Scoring, minimums and targeted reassessment await validation. TASK-20 covers retiring the earlier brief.
<!-- SECTION:FINAL_SUMMARY:END -->
