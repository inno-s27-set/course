---
id: TASK-85
title: Move weekly software variant metadata to YAML frontmatter
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T11:11:34Z'
updated_date: '2026-12-21T11:12:29Z'
labels: []
dependencies: []
ordinal: 46000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Scope and implementation states are embedded in prose while the generator reads prerequisites from fenced TOML.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All weekly records and guidance use YAML for scope, assumptions, constraints and implementation status.
- [x] #2 Scope generation reads YAML and preserves generated reviews with regression tests.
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
Migrate existing statuses, linked constraints and prerequisites. Parse YAML with PyYAML, document setup and validate generated reviews and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Used PyYAML safe_load and added PyYAML to the course shell. Preserved the difference between unknown availability and no runnable build. Only explicit constraint links became metadata. Capability evidence stays in prose.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 11 variants and documented YAML fields. All 39 tests and three renderer drift checks passed with unchanged generated output. The Nix shell scope check passed. Scoped whitespace checks passed. An unrelated existing syllabus whitespace issue remains.
<!-- SECTION:FINAL_SUMMARY:END -->
