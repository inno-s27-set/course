---
id: TASK-137
title: Define and extract structured EX metadata
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T17:05:00Z'
updated_date: '2026-12-22T17:14:39Z'
labels: []
dependencies: []
modified_files:
  - design/exercises/ex/EX-001.ncl
  - design/exercises/ex/EX-002.ncl
  - design/exercises/ex/EX-003.ncl
  - design/exercises/ex/EX-004.ncl
  - design/exercises/ex/EX-005.ncl
  - design/exercises/ex/EX-006.ncl
  - design/exercises/ex/EX-007.ncl
  - design/exercises/ex/EX-008.ncl
  - design/exercises/ex/EX-009.ncl
  - design/exercises/ex/EX-010.ncl
  - design/exercises/ex/EX-011.ncl
  - design/exercises/ex/EX-012.ncl
  - design/exercises/ex/EX-013.ncl
  - design/exercises/ex/EX-014.ncl
  - design/exercises/exercise.ncl
  - design/helpers/exercises.py
  - design/AGENTS.md
  - design/exercises/README.md
  - design/exercises/ex/EX-001.md
  - design/exercises/ex/EX-001.toml
  - design/exercises/ex/EX-002.md
  - design/exercises/ex/EX-002.toml
  - design/exercises/ex/EX-003.md
  - design/exercises/ex/EX-003.toml
  - design/exercises/ex/EX-004.md
  - design/exercises/ex/EX-004.toml
  - design/exercises/ex/EX-005.md
  - design/exercises/ex/EX-005.toml
  - design/exercises/ex/EX-006.md
  - design/exercises/ex/EX-006.toml
  - design/exercises/ex/EX-007.md
  - design/exercises/ex/EX-007.toml
  - design/exercises/ex/EX-008.md
  - design/exercises/ex/EX-008.toml
  - design/exercises/ex/EX-009.md
  - design/exercises/ex/EX-009.toml
  - design/exercises/ex/EX-010.md
  - design/exercises/ex/EX-010.toml
  - design/exercises/ex/EX-011.md
  - design/exercises/ex/EX-011.toml
  - design/exercises/ex/EX-012.md
  - design/exercises/ex/EX-012.toml
  - design/exercises/ex/EX-013.md
  - design/exercises/ex/EX-013.toml
  - design/exercises/ex/EX-014.md
  - design/exercises/ex/EX-014.toml
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render_exercises.py
  - design/helpers/render_readiness.py
  - design/helpers/test_briefs.py
  - design/helpers/test_exercises.py
  - design/helpers/test_readiness.py
  - design/plans/plan/PLAN-007/brief.md
  - design/plans/review.md
  - flake.nix
ordinal: 98000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course reviews need reliable concept, operation, activity and competency data across exercise proposals and lab records.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 EX sources conform to a documented machine-readable schema
- [x] #2 A tested extraction command preserves activity and competency relationships and distinguishes prerequisites from practice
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
Replace EX TOML and JSON Schema with Nickel records and shared contracts. Load validated JSON in the existing Python helpers, preserve metadata and rendered pages, and test invalid sources and extraction.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Nickel 1.16.0 validates all 14 sources through a shared contract. Ordered section arrays preserve proposal reading order across sorted JSON export. Capability lists now render alphabetically. Python checks catalogue links, local prerequisites and lab paths. The migration comparison matched all records after trimming final prose newlines. All six renderer checks passed, as did 78 helper tests and the updated 11-test exercise suite including CLI and proposal checks. Tested with installed Nickel and Python with PyYAML, without rebuilding the Nix shell.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated all EX sources to Nickel and documented JSON extraction with explicit teaching roles and activity competency links. External outcomes remain identified for resolution by weekly plans. All renderer checks and helper tests passed.
<!-- SECTION:FINAL_SUMMARY:END -->
