---
id: TASK-324.9
title: Give students changed cases for independent practice
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:54Z'
updated_date: '2026-12-30T22:21:23Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.1
references:
  - design/curriculum/competency-practice.md
  - design/assessment/grading.md
  - wiki/examples/README.md
  - wiki/examples/data-loss-after-redeployment.md
documentation:
  - doc-29
modified_files:
  - students/practice.md
  - students/README.md
  - students/course.md
  - students/faq.md
  - students/exam.md
parent_task_id: TASK-324
type: docs
ordinal: 191000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Completing a guided lab leaves students wondering whether they can make the same decision independently. Public examples can help them test their reasoning before they see a worked answer.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/practice.md offers a storage or recovery case and a changed repair or defense case with observable goals, a prediction before inspection, a check to choose and an explanation the learner can reveal afterwards.
- [x] #2 Each case links to relevant public references and describes what a convincing observation establishes and what remains uncertain. Practice is clearly distinguished from graded tasks and extra required work.
- [x] #3 Students can reach the examples from the handbook and related learning material. Reviewed examples exclude private solutions, unreleased assessment prompts and staff-only walkthroughs.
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
1. Adapt public storage and shipping examples into changed cases with predictions, checks and hidden explanations.
2. Link the handbook, course introduction, FAQ and defense guide.
3. Check outcomes, disclosure order, public destinations, links and Markdown.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Changed the database filename while holding the volume fixed and added a coupon to the public shipping example so learners must reconsider earlier explanations. Both cases use optional paper exercises with evidence hidden until after predictions. Reviewed public destinations and disclosure order, reproduced read-only SQLite lookups and checked four cart outcomes. All 458 student links, ESLint, Prettier and scoped whitespace checks passed. No live deployment or checkout was needed for fictional scenarios.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added two independent practice cases and direct handbook, course, FAQ and defense links. Verified the example outcomes, public links, disclosure structure and Markdown locally. These optional exercises do not assess performance in a live defense.
<!-- SECTION:FINAL_SUMMARY:END -->
