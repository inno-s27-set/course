---
id: TASK-18
title: Explain why SET uses a supervised investigation
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T08:30:39Z'
updated_date: '2026-12-20T08:32:54Z'
labels: []
dependencies: []
references:
  - design/assessment/exam.md
modified_files:
  - design/course-decisions/cdr/CDR-008.md
  - design/assessment/exam.md
  - design/course-decisions/README.md
type: docs
ordinal: 18000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current exam replaces a recorded take-home project, but existing decisions leave the reasons for the time limit and submission format implicit.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A linked CDR compares recorded and written take-home work with supervised written work under a common live defense and explains the tradeoffs.
- [x] #2 The record identifies limits of supervision and observable pilot findings that would change the choice.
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
Document the agreed comparison in CDR-008, link the exam and index, then verify links and pilot criteria.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared three formats with the same incident and defense. A common time budget favors supervision but reduces recovery time. Live evidence remains necessary. Verified 27 links and anchors, reviewed pilot triggers and checked whitespace. No generated inputs changed, so renderer tests were skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Linked CDR-008 from the exam and index. The rationale and reconsideration criteria are documented. Timing and report quality still need a pilot. TASK-19 and TASK-20 cover migration.
<!-- SECTION:FINAL_SUMMARY:END -->
