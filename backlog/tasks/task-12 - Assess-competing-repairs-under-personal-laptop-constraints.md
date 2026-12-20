---
id: TASK-12
title: Assess competing repairs under personal laptop constraints
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T07:38:01Z'
updated_date: '2026-12-20T07:39:11Z'
labels: []
dependencies: []
modified_files:
  - design/constraints.md
  - design/assessment/exam.md
  - design/decisions/CDR-002.md
  - design/decisions/CDR-003.md
  - design/decisions/README.md
  - private/exam.md
ordinal: 12000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Sharing and undisclosed agent use can go undetected. Delayed patch release cannot establish independent diagnosis.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Course constraints cover sharing and undisclosed agent use during laptop work
- [x] #2 Exam, competency records and pilot use visible candidates, one submission and a live comparison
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
Record the laptop assumption alongside CON-013. Align the exam, decisions and staff pilot. Check links and search for obsolete release steps.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
CON-016 assumes complete sharing and undetected agent use even under supervision. Visible patches can suggest the cause. Assess an oral prediction and a demonstrated check instead of inferring unaided discovery from receipt times.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Aligned the exam and pilot around one submission and competing repairs. Local links and anchors, targeted whitespace checks and review for obsolete release steps passed. No generated inputs changed. Full diff check flagged existing syllabus whitespace. Timing and scoring still need a pilot.
<!-- SECTION:FINAL_SUMMARY:END -->
