---
id: TASK-304.18
title: Retire the two curriculum compatibility pages after updating pinned links
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T19:05:51Z'
updated_date: '2026-12-30T19:10:28Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.17
references:
  - design/curriculum/topic-coverage.md
  - design/curriculum/weeks.md
  - lectures/lecture-07/README.md
  - assessment/practical-checks.md
  - design/curriculum/reviews/instructor-views.md
modified_files:
  - lectures
  - assessment
  - design/AGENTS.md
  - design/curriculum/reviews/instructor-views.md
  - design/curriculum/topic-coverage.md
  - design/curriculum/weeks.md
  - design/helpers/tests/test_instructor_index.py
parent_task_id: TASK-304
type: chore
ordinal: 210000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-304.17 kept two short pages because the pinned Week 7 lecture and practical assessment guide still use three legacy links. Removing the pages before both private repositories and their course pins move would break those routes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 lectures/lecture-07/README.md directs readers to the current topic lookup and the linked teaching minutes rule in design/views/schedule.md#linked-teaching-minutes.
- [x] #2 assessment/practical-checks.md links directly to design/curriculum/week-7.md#verify-the-first-repair and #verify-the-second-repair.
- [x] #3 The course pins both updated private revisions. All three links and their fragments resolve from a fresh checkout at those pins.
- [x] #4 design/curriculum/topic-coverage.md and design/curriculum/weeks.md are removed. No maintained links, generators or tests depend on either path, and link and regeneration checks pass.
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
1. Update the Week 7 lecture and practical checks in their own repositories and verify the direct destinations.
2. Test the new pins in a clean local checkout, replace the compatibility assertions and update the migration review.
3. Remove the two pages, verify links and regeneration, and confirm that both private revisions are available to course readers.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Lecture 26352a4 links directly to the explorer and linked teaching minutes. Assessment 8807be7 links to both pilot checkpoints. Removed the two intermediate pages and switched the navigation test and review to direct links. The original names remain only in the historical heading inventory. Four navigation tests passed in a fresh course clone with the proposed pins and local submodule URLs. All 1,338 distinct link targets resolved in the full instructor checkout.

Pushed the two approved private commits to main. A separate clean course clone fetched both exact pins from GitHub and passed all four navigation tests. The full link scan used the instructor checkout because the minimal clone omits meeting and external references. No full Python suite rerun for this documentation and link change.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed the two compatibility pages after publishing and verifying direct links in both pinned repositories. All 11 plans, eight report drift checks, the public export, standalone HTML, four navigation tests and 1,338 local destinations passed. The course commit stays local.
<!-- SECTION:FINAL_SUMMARY:END -->
