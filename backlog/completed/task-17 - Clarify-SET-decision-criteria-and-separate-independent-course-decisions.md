---
id: TASK-17
title: Clarify SET decision criteria and separate independent course decisions
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T08:23:04Z'
updated_date: '2026-12-20T08:24:39Z'
labels: []
dependencies: []
modified_files:
  - design/course-decisions/README.md
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/constraints.md
  - design/course-decisions/cdr/CDR-001.md
  - design/course-decisions/cdr/CDR-002.md
  - design/course-decisions/cdr/CDR-003.md
  - design/course-decisions/cdr/CDR-004.md
  - design/course-decisions/cdr/CDR-005.md
  - design/course-decisions/cdr/CDR-006.md
  - design/course-decisions/cdr/CDR-007.md
ordinal: 17000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors and students need to distinguish teaching application rationale from exam choices and inherited allocations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The guide explains how to write, review and split CDRs.
- [x] #2 Review the four records and separate independent decisions without changing policy.
- [x] #3 Update and verify affected links.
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
Document review criteria, apply them to the four CDRs, preserve policy and verify cross-references and generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Incident authorship, patch timing and defense have different alternatives and pilot evidence. Kept practice forks with deployment and progression as teaching context. Grading weights remain an inherited reference. Both renderer checks, six competency tests, 216 local link checks and design whitespace checks passed. Repository-wide whitespace check flagged unrelated syllabus.md line 210.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added review criteria, separated three exam decisions, moved provisional grading context to assessment and updated links. Course policy is unchanged. Application suitability and exam logistics still need pilots.
<!-- SECTION:FINAL_SUMMARY:END -->
