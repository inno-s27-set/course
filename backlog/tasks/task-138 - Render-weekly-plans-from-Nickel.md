---
id: TASK-138
title: Render weekly plans from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T17:16:38Z'
updated_date: '2026-12-22T17:19:52Z'
labels: []
dependencies: []
ordinal: 99000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Use the same source format for weekly plans and exercises while preserving the course content.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All eleven plans load from Nickel with equivalent data.
- [x] #2 Renderers, source links, documentation and tests use the new plan files.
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
Convert and compare all 11 records, reuse Nickel export, update source anchors and authoring examples, regenerate and test the design reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused exercise export with a shared plan contract for structural checks. Python retains schedule and cross-record validation. Compared all eleven exports with the original parsed TOML, verified 135 plan links and reviewed regenerated diffs. Nickel sorts record fields, changing some Week 3 and 4 display ordering. All six drift checks, 79 suite tests, an additional invalid-session test and git diff --check passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated eleven plans, updated documentation and open references, and regenerated all affected reviews. Source paths, line anchors and revision hashes changed. Scheduled content is unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
