---
id: TASK-136
title: Generate exercise pages from TOML
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T17:00:09Z'
updated_date: '2026-12-22T17:02:55Z'
labels: []
dependencies: []
ordinal: 97000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Keep exercise authoring and plan inputs consistent while preserving existing EX links and proposals.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All EX pages regenerate from TOML and drift is detectable.
- [x] #2 Plans and briefs read exercise sources and existing reviews remain accurate.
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
Extract existing EX data and proposal sections to TOML, render the linked pages, switch review inputs and verify drift and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept stable Markdown paths and moved the eleven earlier proposals into named TOML sections to preserve their text without inventing lab schedules. Verified the three structured records against their previous embedded data. Only readiness hashes changed for weeks 3, 4 and 7.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated 14 exercise pages and the catalogue list from TOML. Plans, briefs and readiness use authored sources. All six drift checks, 75 tests, local exercise link checks and git diff --check for design passed. Proposal scheduling remains separate.
<!-- SECTION:FINAL_SUMMARY:END -->
