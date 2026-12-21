---
id: TASK-77
title: Document how to prepare, version and publish Lecture Polls lab variants
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T08:04:59Z'
updated_date: '2026-12-21T08:08:46Z'
labels: []
dependencies: []
references:
  - design/course-decisions/README.md
  - design/delivery/lab-lifecycle.md
  - design/course-decisions/cdr/CDR-002.md
modified_files:
  - design/course-decisions/README.md
  - design/course-decisions/cdr/CDR-009.md
  - design/delivery/lab-lifecycle.md
ordinal: 38000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors want to prepare labs before the semester while students fork a separate repository per lab. The course needs a reproducible way to share working code without carrying deliberate faults into other labs or exposing instructor history.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A course decision record explains the proposed private lab-base repository, working main branch and independent lab branches, comparing them with snapshots alone and sequential lab branches.
- [x] #2 The lab lifecycle guide explains how lab requirements determine the baseline, how variants add, change or omit behavior, and when a reusable tag helps without requiring product milestones.
- [x] #3 The guide covers selective shared fixes, exporting a single initial commit per student repository, exceptions for Git exercises, recording source and release revisions, and corrections for existing forks.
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
1. Restore and index CDR-009.
2. Complete the instructor workflow in the lab lifecycle guide.
3. Verify local links, whitespace and coverage of all three criteria.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
CDR-009 compares independent branches with snapshots and sequential branches. Separate variants isolate deliberate faults at the cost of selective retesting. The lifecycle guide covers requirements, tags, exports, provenance and fork corrections. Reviewed all three criteria and checked 28 local links including anchors and whitespace across the edited documents. No generated inputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Documented shared development and independent student releases. All 28 local links and whitespace checks passed. The release trial remains future operational work and was not run for this documentation task.
<!-- SECTION:FINAL_SUMMARY:END -->
