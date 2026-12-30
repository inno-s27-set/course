---
id: TASK-304.15
title: Route instructors from course questions to the right findings
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:51:05Z'
updated_date: '2026-12-30T18:42:53Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.4
  - TASK-304.5
  - TASK-304.8
  - TASK-304.9
  - TASK-304.10
  - TASK-304.14
references:
  - README.md
  - design/README.md
  - design/plans/README.md
  - design/checks.md
  - design/model.md
  - design/revision.md
documentation:
  - doc-25
modified_files:
  - README.md
  - design/README.md
  - design/curriculum/README.md
  - design/views/README.md
  - design/helpers/tests/test_instructor_index.py
  - design/helpers/render/render_scope.py
  - design/plans/README.md
parent_task_id: TASK-304
type: docs
ordinal: 196000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The design index currently presents many similarly named reports. Someone preparing a session or reviewing a change should be able to identify the important findings and open the right week or review from Markdown, even if they never download the explorer.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/views/README.md opens with current actionable findings, grouped by confirmed gaps, questions for review and incomplete evidence. Each summary cites its scope, reason and next place to inspect. Counts reconcile with the detailed reports and linked findings are not counted as distinct problems twice.
- [x] #2 Each course-wide report in doc-25 has a clear question and a working Markdown route. The index explains how to download and open the offline explorer, how to follow external source links and which questions require human judgment.
- [x] #3 README.md, design/README.md and the curriculum and plan indexes distinguish educational intent, weekly delivery, cross-course review, assessment policy and student revision. Maintain direct paths to the editing guide and validation questions.
- [x] #4 Verify navigation on a Markdown reader without JavaScript for preparing Week 3, reviewing a Week 4 check, finding unresolved readiness and checking staff capacity. An incomplete week still has a useful route.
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
1. Reconcile selected findings with preparation, assessment, workload and readiness, separating missing records from confirmed gaps.
2. Add the instructor question index and link it from course, design, intent and generated weekly navigation.
3. Check report counts and walk Markdown routes without JavaScript, including an incomplete week, then verify regeneration.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Curated a short list of decisions with links to the generated reports. A regression test reconciles the published figures and entry points so changes require an editorial review. Exercises, demand paths, check samples and weeks have different units and no combined total.

Nine instructor-index and weekly-view tests passed. Regenerated render_scope.py outputs and its --check passed. Rendered GitHub-flavored Markdown with Pandoc in offline Chromium with JavaScript disabled. Verified all 27 index destinations and fragments and inspected Week 3 storage, Week 4 loopback, Week 5 partial plans, readiness and TA capacity. git diff --check passed for design and README.md. Full course validation belongs to TASK-304.16.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added an instructor findings index and routed all four entry points to intent, delivery, reviews, policy, revision and author guidance. Verified figures, generated navigation and offline Markdown routes. Revisit the editorial priorities when evidence changes. Legacy destinations remain available for the planned parity audit.
<!-- SECTION:FINAL_SUMMARY:END -->
