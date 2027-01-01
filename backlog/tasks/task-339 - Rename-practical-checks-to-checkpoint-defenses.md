---
id: TASK-339
title: Rename practical checks to checkpoint defenses
status: Done
assignee: []
created_date: '2027-01-01T20:23:00Z'
updated_date: '2027-01-01T20:24:35Z'
labels: []
dependencies: []
modified_files:
  - assessment
  - design/assessment/assessment.md
  - design/course-decisions/README.md
  - design/course-decisions/cdr/allocate-lab-time.md
  - design/course-decisions/cdr/allocate-lab-time.ncl
  - design/course-decisions/cdr/assess-concepts-on-paper.md
  - design/course-decisions/cdr/assess-concepts-on-paper.ncl
  - design/course-decisions/cdr/combine-assessments.md
  - design/course-decisions/cdr/combine-assessments.ncl
  - design/course-decisions/cdr/grade-lab-results.md
  - design/course-decisions/cdr/grade-lab-results.ncl
  - design/course-decisions/cdr/live-defense.md
  - design/course-decisions/cdr/live-defense.ncl
  - design/course-decisions/cdr/require-checkpoint-defenses.md
  - design/course-decisions/cdr/require-checkpoint-defenses.ncl
  - design/curriculum/reviews/instructor-views.md
  - design/delivery/evaluate-evidence.md
  - design/delivery/rehearsal.md
  - design/handoff.md
  - design/helpers/render/render_assessment.py
  - design/helpers/render/render_tools.py
  - design/helpers/render/render_workload.py
  - design/helpers/tests/test_instructor_index.py
  - design/labs/README.md
  - design/pain-points/README.md
  - design/views/assessment.md
  - design/views/tools.md
  - design/views/workload.md
  - students/README.md
  - students/assessment.md
  - students/faq.md
  - students/independent-work.md
  - students/labs.md
ordinal: 174000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students and TAs need a consistent name for the individual demonstration at a lab checkpoint across the handbook, course design and staff guide.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Course materials, generated views and assessment guidance use checkpoint defense without changing grading rules.
- [x] #2 File names, decision keys, heading slugs and references use the new name and resolve correctly.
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
Update course and staff terminology together, rename files and slugs, then verify generated pages and links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Renamed the decision key with its source and generated page so the renderer keeps their paths consistent. Pinned the staff guide at 644de63. Historical records retain their original wording.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Updated the handbook, design sources, generated views and staff guide. Verified 39 heading links, four instructor index tests and the assessment, tools, workload and decision record renderers. Compared both diffs to confirm grading rules are unchanged. The full test suite was skipped for this terminology change.
<!-- SECTION:FINAL_SUMMARY:END -->
