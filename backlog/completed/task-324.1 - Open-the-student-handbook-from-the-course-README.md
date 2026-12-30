---
id: TASK-324.1
title: Open the student handbook from the course README
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:50:58Z'
updated_date: '2026-12-30T22:03:35Z'
labels:
  - students
  - student-views
dependencies: []
references:
  - README.md
  - syllabus.md
  - design/README.md
  - wiki/README.md
documentation:
  - doc-29
modified_files:
  - README.md
  - design/helpers/README.md
  - students/README.md
  - students/course.md
parent_task_id: TASK-324
type: docs
ordinal: 183000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current front page starts with teaching preparation. A newcomer needs to know what SET helps them do in Software Project, where to find current materials and how to get help before accessing any private resources.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The root README offers distinct student and instructor routes. students/README.md leads to getting started, weekly work, help, submission and assessment using available destinations.
- [x] #2 students/course.md uses one concrete engineering decision to explain the course, its connection to Software Project and the status of the teaching application.
- [x] #3 Students can distinguish Moodle materials and official dates, published lab instructions, wiki reference and course guidance. Navigation works without private submodules, broken placeholders or JavaScript.
- [x] #4 The author guide explains who owns student instructions, policy, generated views and links when moving material out of design.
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
1. Separate student and instructor navigation and connect handbook questions to existing public guidance.
2. Illustrate a deployment decision and document ownership in the editing guide.
3. Verify routes, fragments and public availability without private checkouts.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Linked to public guidance already available for the five handbook routes so the landing page works before the dedicated guides ship. The deployment example identifies Lecture Polls as under evaluation. The editing guide assigns ownership and explains link migration. Verified all 21 new link targets and fragments against course files without submodules, reviewed the Markdown routes, and passed ESLint, Prettier and scoped whitespace checks. No generated files changed. Live Moodle and private checkouts were outside this check.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added student and instructor navigation, a five-route handbook, a worked storage decision for Software Project and maintenance guidance. All new links and formatting checks passed. Dedicated guides can replace interim policy links as they ship.
<!-- SECTION:FINAL_SUMMARY:END -->
