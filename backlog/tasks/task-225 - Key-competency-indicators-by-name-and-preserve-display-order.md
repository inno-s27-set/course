---
id: TASK-225
title: Key competency indicators by name and preserve display order
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T16:05:51Z'
updated_date: '2026-12-26T16:06:12Z'
labels:
  - design
  - competencies
dependencies: []
ordinal: 148000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course authors need stable field names for referencing individual indicators. Nickel exports record fields alphabetically, which can disrupt the sequence used to teach and assess a skill.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All 20 competencies expose indicators as a record with local kebab-case field names and no nested key attribute.
- [x] #2 An optional indicator-order array lists each field exactly once and defaults to alphabetical order.
- [x] #3 The renderer preserves the original indicator sequence on competency pages and in the SET expectations table.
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
Migrate the indicator definitions, validate the order against the complete competency, update the renderer and guide, and check generated views and registry consumers.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Explicit order repeats the field names but lets authors control both generated views. The whole-record contract checks completeness and uniqueness because field-level validation failed when loading multiple competencies in the registry.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 64 indicators across 20 competencies to keyed records and documented optional ordering. Generated pages and expectations match their prior versions. All 222 tests and 201 subtests passed, along with wiki, plan, renderer drift and lab README checks. No checks skipped or follow-ups needed.
<!-- SECTION:FINAL_SUMMARY:END -->
