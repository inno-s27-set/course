---
id: TASK-324.6
title: Make confirmed assessment and passing rules easy to find
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:06Z'
updated_date: '2026-12-30T22:13:49Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.1
references:
  - design/assessment/assessment.md
  - design/assessment/grading.md
  - design/constraints/con/official-gradebook.md
  - TASK-99
  - TASK-230
documentation:
  - doc-29
modified_files:
  - students/assessment.md
  - students/README.md
  - students/faq.md
  - students/labs.md
  - design/assessment/assessment.md
parent_task_id: TASK-324
type: docs
ordinal: 188000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The assessment document combines agreed rules, proposed weights, pilot minimums, system requirements and TA procedures. A student needs to tell which conditions actually apply before relying on an example.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/assessment.md distinguishes component scores, participation requirements, overall passing conditions, absences, dropped results and reassessment. Each unsettled rule is clearly separated from adopted policy.
- [x] #2 Examples use confirmed rules or visibly identified scenarios. Readers can find official marks, deadline information and the appropriate procedure for missing or pending results without publishing individual data.
- [x] #3 The handbook, relevant FAQ entries and staff guide point to the authoritative statement for each rule. Marking operations, policy deliberations and unresolved institutional decisions stay with staff.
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
1. Cross-check the agreed lab and quiz rules against the grading baseline and attendance guidance.
2. Publish a student guide with private follow-up steps and separate pending policy, then link the handbook, FAQ and staff guidance.
3. Verify scenarios, Markdown and link destinations.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the shared grading table and marking procedures in design. Used component scales for confirmed requirements without treating the pilot weights as final. Checked the full-score lab with a pending demonstration, two missed quizzes (21/40), and private follow-up for an unentered paper. ESLint, Prettier, 106 handbook links, five staff links and scoped whitespace checks passed. Live Moodle and SET services were outside the documentation checks.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added an assessment guide and direct handbook, FAQ, lab and staff links. Checked scoring examples, private follow-up routes, anchors and Markdown. Overall weights, exam minimums, pass mark and formal reassessment await confirmation.
<!-- SECTION:FINAL_SUMMARY:END -->
