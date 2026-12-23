---
id: TASK-149
title: Add Nickel specifications for SET competencies
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T22:06:19Z'
updated_date: '2026-12-22T22:11:31Z'
labels: []
dependencies: []
modified_files:
  - design/competencies/cmp/CMP-001.ncl
  - design/competencies/cmp/CMP-002.ncl
  - design/competencies/cmp/CMP-003.ncl
  - design/competencies/cmp/CMP-004.ncl
  - design/competencies/cmp/CMP-005.ncl
  - design/competencies/cmp/CMP-006.ncl
  - design/competencies/cmp/CMP-007.ncl
  - design/competencies/cmp/CMP-008.ncl
  - design/competencies/cmp/CMP-009.ncl
  - design/competencies/cmp/CMP-010.ncl
  - design/competencies/cmp/CMP-011.ncl
  - design/competencies/cmp/CMP-012.ncl
  - design/competencies/cmp/CMP-013.ncl
  - design/competencies/cmp/CMP-014.ncl
  - design/competencies/cmp/CMP-015.ncl
  - design/competencies/cmp/CMP-016.ncl
  - design/competencies/cmp/CMP-017.ncl
  - design/competencies/cmp/CMP-018.ncl
  - design/competencies/cmp/CMP-019.ncl
  - design/competencies/cmp/CMP-020.ncl
  - design/competencies/competency.ncl
  - design/helpers/render_competency_records.py
  - design/helpers/test_competency_records.py
  - design/AGENTS.md
  - design/competencies/README.md
  - design/competencies/cmp/CMP-001.md
  - design/competencies/cmp/CMP-002.md
  - design/competencies/cmp/CMP-003.md
  - design/competencies/cmp/CMP-004.md
  - design/competencies/cmp/CMP-005.md
  - design/competencies/cmp/CMP-006.md
  - design/competencies/cmp/CMP-007.md
  - design/competencies/cmp/CMP-008.md
  - design/competencies/cmp/CMP-009.md
  - design/competencies/cmp/CMP-010.md
  - design/competencies/cmp/CMP-011.md
  - design/competencies/cmp/CMP-012.md
  - design/competencies/cmp/CMP-013.md
  - design/competencies/cmp/CMP-014.md
  - design/competencies/cmp/CMP-015.md
  - design/competencies/cmp/CMP-016.md
  - design/competencies/cmp/CMP-017.md
  - design/competencies/cmp/CMP-018.md
  - design/competencies/cmp/CMP-019.md
  - design/competencies/cmp/CMP-020.md
  - design/helpers/README.md
  - design/plans/review.md
ordinal: 106000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Allow course authors to validate and reuse the competency definitions while preserving existing Markdown links and reviews.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All 20 competencies have contract-checked Nickel specs
- [x] #2 Markdown records and index stay synchronized with the specs and existing reviews pass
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
Use the user-confirmed Nickel source and generated Markdown workflow for all 20 records. Render the table and pages, test drift and validate downstream reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Nickel owns each definition and exam summary. Markdown remains the interface for existing readers and renderers. All pages preserved their content apart from source comments. Dependency prose preserves conditional relationships. All eight drift checks and 88 tests passed. Only input hashes changed in the weekly review. Design diff is clean. Unrelated syllabus whitespace was left alone.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 20 CMP records to validated Nickel, generated their Markdown and index, and documented regeneration. All design tests and drift checks passed. Weekly mappings remain in the curriculum TOML.
<!-- SECTION:FINAL_SUMMARY:END -->
