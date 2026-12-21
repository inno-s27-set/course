---
id: TASK-76
title: Record each SET constraint origin in frontmatter
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T06:55:36Z'
updated_date: '2026-12-21T06:56:53Z'
labels: []
dependencies: []
ordinal: 37000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Mixed records prevent readers from identifying the origin of an individual limit from its metadata.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each active constraint has one origin in frontmatter only.
- [x] #2 Split statements remain indexed and citations resolve to the relevant premises.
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
Keep existing IDs for entry skills, AI prohibition and staffing. Split tool learning, feasibility without AI and defense capacity into new records. Check metadata, index and citations.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept original IDs for cited premises and assigned CON-017 through CON-019 to independent requirements. Retired CON-015 documents a deployment choice and has no origin. Wrapped sentences in EX-001 for lint.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All 18 active records declare origin once. Checked 19 index entries and 119 links. Markdown lint and design diff checks passed. Unrelated syllabus whitespace remains.
<!-- SECTION:FINAL_SUMMARY:END -->
