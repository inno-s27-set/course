---
id: TASK-13
title: Separate SET assumptions, constraints and decisions
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T07:57:41Z'
updated_date: '2026-12-20T07:59:42Z'
labels: []
dependencies: []
modified_files:
  - design/README.md
  - design/assumptions.md
  - design/constraints.md
  - design/decisions/README.md
  - design/decisions/CDR-001.md
  - design/decisions/CDR-002.md
  - design/decisions/CDR-003.md
  - design/decisions/CDR-004.md
ordinal: 13000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reviewers need to distinguish uncertain premises from confirmed limits and trace the choices they affect.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Stable assumptions include validation checks and feed linked derived constraints.
- [x] #2 Confirmed staffing stays in CON-009 and course choices live in linked records with existing anchors preserved.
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
Classify premises and limits, move choices to decision records, then check IDs, links and Markdown.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept staffing confirmed and time slots provisional. Retired CON-015 in place to preserve citations. Checked 129 local links, all register IDs, whitespace, ESLint and markdownlint with MD013 excluded for sentence-per-line prose. No generated inputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Separated three uncertain premises from course limits and linked choices to CDRs. All local references passed. Timetable, entry proficiency and exam logistics still need verification.
<!-- SECTION:FINAL_SUMMARY:END -->
