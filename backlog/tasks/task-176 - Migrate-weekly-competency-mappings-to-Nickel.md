---
id: TASK-176
title: Migrate weekly competency mappings to Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T19:10:53Z'
updated_date: '2026-12-24T19:11:17Z'
labels:
  - design
dependencies: []
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/curriculum/competencies.toml
  - design/curriculum/competencies.ncl
  - design/helpers/README.md
  - design/helpers/render_competencies.py
  - design/helpers/render_readiness.py
  - design/helpers/test_readiness.py
ordinal: 104000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly mappings repeated competency and pilot outcome IDs in TOML while course plans already used the shared Nickel registry. Using the same bindings lets authors maintain references consistently across both sources.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The Nickel export preserves every value and array order from the TOML mappings.
- [x] #2 Review renderers and author guidance use competencies.ncl and its registry bindings.
- [x] #3 Generated reviews remain unchanged and the design helper suite passes with the pinned labs revision.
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
Convert the mappings, share the Nickel loader across reviews, update guidance and compare the data and generated outputs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Registry bindings resolve to the same IDs, preserving the Python data model. Readiness still reads optional review.toml records separately. The working labs checkout differed from the pin, so validation used a temporary clone at the pinned revision without disturbing local work.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated weekly mappings and evidence gaps to competencies.ncl and updated renderers, guidance and the readiness test. The Nickel export equals the parsed TOML. All 120 helper tests and all generated-output checks passed with labs at 712b808d. Local review builds still require that pin.
<!-- SECTION:FINAL_SUMMARY:END -->
