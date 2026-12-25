---
id: TASK-191
title: Audit concept introduction and preparation before direct and indirect use
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:01:06Z'
updated_date: '2026-12-25T10:13:12Z'
labels:
  - curriculum
dependencies: []
references:
  - design/model.md
documentation:
  - doc-9
ordinal: 119000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to see which demands precede teaching, including implicit requirements that existing exercise reviews cannot show. Students need a reliable guide to previously covered material.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All eleven weeks have source-linked reviews distinguishing planned coverage, authored evidence and unknowns
- [x] #2 design/coverage.md reports introduction order and preparation separately across the full catalogue and contextual uses
- [x] #3 Weekly revision tables, reproducibility checks and follow-up records for confirmed gaps are available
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
Follow doc-9 in subtask order. Review evidence and checks and commit each completed subtask individually. Verify the combined reports and follow-ups before closing the audit.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
All 18 subtasks verified. Separate introduction from performance preparation to preserve uncertainty under doc-9. All 12 focused tests and both report checks passed. Earlier broad suite had three baseline failures in teaching records, nested lab and wiki reading bindings.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reviewed eleven weeks and generated design/coverage.md and design/revision.md. Of 587 paths, 586 lack at least one judgement. No gap confirmed. See design/curriculum/reviews/findings.md, TASK-126 and evidence follow-up TASK-192.
<!-- SECTION:FINAL_SUMMARY:END -->
