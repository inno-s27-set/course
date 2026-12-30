---
id: TASK-324.5
title: Guide students through lab submission, corrections and outages
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:04Z'
updated_date: '2026-12-30T22:10:55Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.4
references:
  - design/assessment/assessment.md
  - design/delivery/collaboration.md
  - design/delivery/lab-lifecycle.md
  - TASK-96
documentation:
  - doc-29
modified_files:
  - students/submissions.md
  - students/README.md
  - students/faq.md
  - students/labs.md
  - design/assessment/assessment.md
parent_task_id: TASK-324
type: docs
ordinal: 187000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A successful local check or a push may leave a student unsure which revision counts. The current submission design mixes the proposed interface, checker internals and student responsibilities.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/submissions.md explains what to hand in, report completeness, review and deployment evidence, and how to confirm the recorded revision and time where supported. It distinguishes ordinary lab attempts from the frozen exam submission.
- [x] #2 A student can follow the applicable guidance after a report edit, a code edit, a failed check or an outage and find the official deadline or help channel. Proposed recovery procedures are clearly separated from available actions.
- [x] #3 The guide links to the owner of each review rule and lab template. Handbook, FAQ and staff procedures use the same guidance without duplicating checker algorithms or sensitive records.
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
1. Map report, review, receipt, retry and frozen exam guidance to the assessment policy.
2. Write a student submission guide and connect the handbook, FAQ, lab routine and staff procedures.
3. Trace correction and outage cases and check links, formatting and whitespace.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Traced report-only and Compose edits against approval and deployment separately, then checked failed prerequisites, queued requests, missing receipts and frozen exam work against policy. Linked to the published lab for its template and to review rules for both roles. Kept proposed recovery and interface features conditional because TASK-96 remains open. Verified 88 handbook links and three new staff links, ESLint, Prettier and scoped whitespace. No generated files changed. Live submission, Moodle and recovery services were not tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the shared submission guide and linked it from the handbook, FAQ, lab routine and staff procedure. Verified navigation, corrections, outage scenarios and formatting. Exam backup and replacement procedures remain under review in TASK-96.
<!-- SECTION:FINAL_SUMMARY:END -->
