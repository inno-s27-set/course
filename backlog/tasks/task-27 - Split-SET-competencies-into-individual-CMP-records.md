---
id: TASK-27
title: Split SET competencies into individual CMP records
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T16:39:17Z'
updated_date: '2026-12-20T16:40:15Z'
labels: []
dependencies: []
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/constraints.md
  - design/course-decisions/cdr/CDR-002.md
  - design/course-decisions/cdr/CDR-003.md
  - design/course-decisions/cdr/CDR-005.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.md
  - design/design-handoff.md
  - design/tools/review.template.html
  - design/competencies/README.md
  - design/competencies/cmp/CMP-001.md
  - design/competencies/cmp/CMP-002.md
  - design/competencies/cmp/CMP-003.md
  - design/competencies/cmp/CMP-004.md
  - design/competencies/cmp/CMP-005.md
  - design/competencies/cmp/CMP-006.md
ordinal: 27000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need stable, individually reviewable definitions for catalogue mapping.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Six records preserve the targets, dependencies and proposed outcomes.
- [x] #2 Overview, links and generated reviews resolve.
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
1. Follow the constraint index and record layout.
2. Move shared guidance and update all live references.
3. Regenerate the catalogue and verify links, content and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Mirrored the Gym constraint layout with status frontmatter and linked dependency prose to preserve conditional dependencies. Compared all six records with the prior source and verified 55 links. Both drift checks, six tests and design diff checks passed. New Markdown passes with line length disabled to match existing prose. Five unrelated lint findings remain in assessment.md.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved six CMP records and shared guidance to design/competencies, updated incoming references and regenerated HTML. Catalogue mapping remains in TASK-15.
<!-- SECTION:FINAL_SUMMARY:END -->
