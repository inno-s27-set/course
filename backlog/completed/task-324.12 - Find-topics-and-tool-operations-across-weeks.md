---
id: TASK-324.12
title: Find topics and tool operations across weeks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:59Z'
updated_date: '2026-12-30T22:41:11Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.10
references:
  - wiki/README.md
  - design/views/tools.md
  - design/helpers/render/render_tools.py
  - design/views/progression.md
  - TASK-165
documentation:
  - doc-29
modified_files:
  - design/helpers/render/student_lookup.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/plans/test_student_lookup.py
  - design/helpers/README.md
  - students/views/README.md
  - students/views/topics.md
  - students/views/tools.md
parent_task_id: TASK-324
type: feature
ordinal: 194000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students may remember the term named volume or the tool Docker without knowing the week or an internal identifier. They need to recover the explanation and find a concrete opportunity to practise.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/views/topics.md connects familiar topic and term names to wiki explanations, relevant weeks, revision and practice. Membership or a reference link alone does not imply instruction or assessment.
- [x] #2 students/views/tools.md identifies concrete actions, distinguishes setup and demonstration from student use and reuse, and links to available public procedures and weekly practice.
- [x] #3 Both views are generated from canonical records and return to the weekly guide. Tests cover a named volume lookup, a reused tool, a demonstration without student practice and a missing public destination.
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
1. Join wiki topics and terms to scheduled introductions and attempts. 2. Group tool operations by actor and week, linking public references and setup. 3. Generate both pages and check lookup, reuse, demonstration and missing links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Use wiki membership for navigation only. Scheduled teaching and attempts supply weekly links. Only a prior week of student practice establishes reuse. Checks stay private. Procedure headings are curated and unavailable destinations display text.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added topic and tool guides, handbook links and renderer instructions. Both lookup tests passed, including named volume, Docker reuse, demonstration alone and missing destinations. Regenerated scope, checked both formatted pages against fresh output and resolved all 352 links. Targeted checks only. Incomplete plans may omit opportunities.
<!-- SECTION:FINAL_SUMMARY:END -->
