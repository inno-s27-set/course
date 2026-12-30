---
id: TASK-324.8
title: Separate the student investigation and defense guide from staff procedures
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:09Z'
updated_date: '2026-12-30T22:19:35Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.4
  - TASK-324.6
references:
  - design/assessment/exam.md
  - design/assessment/grading.md
  - design/delivery/independent-work.md
  - TASK-95
  - TASK-96
  - TASK-98
documentation:
  - doc-29
modified_files:
  - students/exam.md
  - students/README.md
  - students/faq.md
  - students/submissions.md
  - students/independent-work.md
  - design/assessment/exam.md
  - design/assessment/assessment.md
  - design/assessment/grading.md
parent_task_id: TASK-324
type: docs
ordinal: 190000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The exam guide changes audience midway through. Students need a usable description of what they submit, what stays frozen and how they explain an independent decision when a case changes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/exam.md explains the individual investigation, report and applied repair, frozen submission and live defense, including the relationship between sessions 10 and 11 and permitted resources.
- [x] #2 Public criteria describe evidence for diagnosis, patch comparison and responding to a changed case. Pilot minimums and unconfirmed procedures cannot be mistaken for binding requirements.
- [x] #3 The handbook and FAQ link directly to student sections. Updated design links retain access to capacity, timings and calibration without exposing private prompts, variants or verdicts in student guidance.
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
1. Cross-check session, independence and submission rules against the exam design and open pilots.
2. Move the public investigation, evidence and defense steps into the handbook and preserve staff anchors for timing and calibration.
3. Exercise student and staff routes, review disclosure boundaries and check Markdown.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved the investigation and changed-case sequence to the handbook. Kept every existing staff heading so pinned links still reach timing, capacity, submission trials and calibration. Checked early pass versus scheduled defense, a missing receipt and two repairs that pass the same check. All 445 student links and 135 local design links resolved, including the private checkout for staff. ESLint, Prettier and scoped whitespace passed. No live exam, recovery or calibration trial was run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published the student exam guide with permitted resources, evidence, frozen submission and live defense steps. Updated handbook, FAQ and staff routes and verified links and formatting. Report format, recovery, minimums and reassessment remain provisional.
<!-- SECTION:FINAL_SUMMARY:END -->
