---
id: TASK-24
title: Design a pilot for individual SET competency minimums
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T09:41:14Z'
updated_date: '2026-12-20T16:23:19Z'
labels: []
dependencies:
  - TASK-22
references:
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/assessment/grading.md
  - design/course-decisions/cdr/CDR-007.md
  - >-
    https://github.com/inno-s27-set/lecture-polls/blob/main/backlog/tasks/task-1%20-%20Document-ISO-25010-quality-requirements-and-checks-for-Lecture-Polls.md
documentation:
  - doc-1
modified_files:
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/assessment/grading.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.toml
  - design/curriculum/overview.md
  - design/curriculum/scope.md
  - design/curriculum/scope.toml
  - design/curriculum/weeks.md
  - design/tools/review.template.html
  - design/tools/test_competencies.py
ordinal: 24000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab results alone cannot demonstrate individual reasoning. Staff need a feasible pass proposal and a way to detect when a correct guess hides a missing skill.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each target maps to lab practice, quiz evidence, submitted work or live observation. The proposal identifies mandatory individual evidence and sampled skills.
- [x] #2 A worked incident, changed condition and TA examples distinguish investigation, evaluation and independence, including hints, missing evidence and a correct guess.
- [x] #3 Proposed minimums and targeted reassessment are clearly provisional pending timing, TA agreement and institutional review.
- [x] #4 The protocol times a 165-minute investigation and 25 defenses in 180 minutes with one TA, including scoring, transitions and a capacity fallback. Students choose tools. Remove the separate debugger task and criterion from the proposed exam and TA guide. Test lab 10 supervision without relying on early volunteers.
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
1. Use doc-1 and the proposed outcomes from course TASK-22 and Lecture Polls TASK-1 to draft a provisional evidence map and three minimums. Reconcile when those inputs settle.
2. Extend the public practice case and TA calibration examples, specify targeted reassessment and time both sessions including supervision and fallback capacity.
3. Remove the separate debugger criterion from the exam, guide and linked reviews, regenerate and verify the examples, schedules, tests and links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Mapped CMP-001–006 to required and sampled evidence. Trial all three judgments separately so a correct guess cannot offset a missing trace, comparison or independent check. Use a qualifying repair in this variant and sample rejection of all candidates elsewhere. Keep debugger practice formative. Lecture Polls TASK-1 is still open, so reconcile scenarios when it settles. The 500 ms threshold and marking times are illustrative.

Replayed four vote histories and the stronger assertion. Checked contiguous 165-minute and six-minute schedules, 25 slots plus reserve and the eight-minute fallback. Reviewed regenerated diffs and checked 451 local links, both renderer drift checks, six competency tests, ESLint and scoped whitespace. Prettier reported existing differences on all five authored Markdown files at HEAD. Formatted changed assessment tables only. No live student, supervision, retrieval or TA agreement trial was run. These require participants and remain prerequisites for adoption.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Designed a provisional three-part exam minimum and targeted reassessment, with a public practice incident, TA calibration cases and timing sheets for both sessions. Removed the separate debugger requirement from the exam and regenerated reviews. Example, capacity, link, drift, test and lint checks passed. Validate with students and TAs, reconcile Lecture Polls requirements and obtain institutional review before adoption.
<!-- SECTION:FINAL_SUMMARY:END -->
