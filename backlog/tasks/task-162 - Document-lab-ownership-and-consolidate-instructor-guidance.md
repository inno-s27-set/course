---
id: TASK-162
title: Document lab ownership and consolidate instructor guidance
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T11:26:38Z'
updated_date: '2026-12-24T11:28:04Z'
labels: []
dependencies: []
modified_files:
  - README.md
  - design/AGENTS.md
  - design/README.md
  - design/course-decisions/cdr/CDR-001.md
  - design/course-decisions/cdr/CDR-002.md
  - design/course-decisions/cdr/CDR-009.md
  - design/course-decisions/cdr/CDR-010.md
  - design/curriculum/overview.md
  - design/curriculum/week-7.md
  - design/delivery/lab-lifecycle.md
  - design/helpers/README.md
  - design/model.md
  - design/pain-points/README.md
  - design/risks/risk/RISK-004.md
  - labs.md
  - design/labs/README.md
  - design/labs/lifecycle.md
ordinal: 90000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students start in a published fork. Instructors need one place to find who maintains its guidance and how to prepare an independent release.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The design labs index defines ownership including rendering tests and points to instructor lifecycle procedures.
- [x] #2 CDR-010 explains independent student guidance and selective duplication, and design agent instructions link to the ownership rules.
- [x] #3 Root labs.md is retired, existing procedures remain accessible and updated links resolve.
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
1. Move authoring guidance to design/labs/README.md and instructor procedures to design/labs/lifecycle.md, preserving VM guidance in delivery. 2. Update ownership, rationale, navigation and agent instructions. 3. Check links, anchors and lab tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The lab guide owns the rules. CDR-010 explains why each fork keeps its own guidance despite drift risk. VM operations stay at the existing delivery path for weekly plan links. Nine lab tests, public fixture drift check, 81 local links and anchors, and scoped diff checks passed. Existing syllabus whitespace is unrelated. No private sources or generated outputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Consolidated instructor authoring and lifecycle procedures under design/labs, retired root labs.md and updated navigation and agent instructions. Verified lab tests and guide links. This documentation change leaves private lab content unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
