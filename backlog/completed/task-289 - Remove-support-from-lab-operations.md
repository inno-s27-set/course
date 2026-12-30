---
id: TASK-289
title: Remove support from lab operations
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T20:11:54Z'
updated_date: '2026-12-29T20:26:00Z'
labels: []
dependencies: []
ordinal: 166000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab authors duplicate assistance in a generic field alongside audience-specific guidance and troubleshooting.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab sources and documentation omit operation support and both validators reject it.
- [x] #2 Lecture and tool support remain valid and lab pages still render.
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
Narrow both lab validators, migrate exercises and docs, test rejection and regenerate affected reports.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved optional support to lecture steps and removed it from 29 operations across 18 exercises. Lab tables omit the empty column. Guidance, troubleshooting and tool details remain separate. The initial suite ran against a modified submodule. Reran affected tests in a temporary checkout and verified the edited lab tree using a temporary Git pin. No remote or course pin changes.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed generic lab operation support from sources, both validators, docs and reports. All 478 tests passed across runs, including the corrected progression expectation and pinned readiness checks. All 11 weekly plans validated and generated lab pages remained unchanged. Publishing the lab changes and updating the course pin remain outside this local edit.
<!-- SECTION:FINAL_SUMMARY:END -->
