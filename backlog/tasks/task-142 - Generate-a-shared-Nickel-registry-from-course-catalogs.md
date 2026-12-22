---
id: TASK-142
title: Generate a shared Nickel registry from course catalogs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T21:48:48Z'
updated_date: '2026-12-22T22:04:15Z'
labels:
  - curriculum
  - nickel
dependencies: []
references:
  - design/concepts/README.md
  - lectures/lecture-07/lecture.ncl
documentation:
  - doc-6
modified_files:
  - design/helpers/render_registry.py
  - design/helpers/test_registry.py
  - design/registry.ncl
  - design/tools/tool/TOOL-032.md
  - design/tools/tool/TOOL-033.md
  - design/AGENTS.md
  - design/README.md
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
  - design/concepts/concept/CONCEPT-001.md
  - design/concepts/concept/CONCEPT-002.md
  - design/concepts/concept/CONCEPT-003.md
  - design/concepts/concept/CONCEPT-004.md
  - design/concepts/concept/CONCEPT-005.md
  - design/concepts/concept/CONCEPT-006.md
  - design/concepts/concept/CONCEPT-007.md
  - design/concepts/concept/CONCEPT-008.md
  - design/concepts/concept/CONCEPT-009.md
  - design/concepts/concept/CONCEPT-010.md
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/test_briefs.py
  - design/helpers/test_plans.py
  - design/operations/op/OP-001.md
  - design/operations/op/OP-002.md
  - design/operations/op/OP-003.md
  - design/operations/op/OP-004.md
  - design/operations/op/OP-005.md
  - design/operations/op/OP-006.md
  - design/operations/op/OP-007.md
  - design/operations/op/OP-008.md
  - design/operations/op/OP-009.md
  - design/operations/op/OP-010.md
  - design/operations/op/OP-011.md
  - design/operations/op/OP-012.md
  - design/operations/op/OP-013.md
  - design/operations/op/OP-014.md
  - design/operations/op/OP-015.md
  - design/operations/op/OP-016.md
  - design/plans/review.md
  - design/principles/prin/PRIN-001.md
  - design/principles/prin/PRIN-002.md
  - design/principles/prin/PRIN-003.md
  - design/principles/prin/PRIN-004.md
  - design/principles/prin/PRIN-005.md
  - design/tools/README.md
  - design/tools/tool/TOOL-001.md
  - design/tools/tool/TOOL-002.md
  - design/tools/tool/TOOL-003.md
  - design/tools/tool/TOOL-004.md
  - design/tools/tool/TOOL-005.md
  - design/tools/tool/TOOL-006.md
  - design/tools/tool/TOOL-007.md
  - design/tools/tool/TOOL-008.md
  - design/tools/tool/TOOL-009.md
  - design/tools/tool/TOOL-010.md
  - design/tools/tool/TOOL-011.md
  - design/tools/tool/TOOL-012.md
  - design/tools/tool/TOOL-013.md
  - design/tools/tool/TOOL-014.md
  - design/tools/tool/TOOL-015.md
  - design/tools/tool/TOOL-016.md
  - design/tools/tool/TOOL-017.md
  - design/tools/tool/TOOL-018.md
  - design/tools/tool/TOOL-019.md
  - design/tools/tool/TOOL-020.md
  - design/tools/tool/TOOL-021.md
  - design/tools/tool/TOOL-022.md
  - design/tools/tool/TOOL-023.md
  - design/tools/tool/TOOL-024.md
  - design/tools/tool/TOOL-025.md
  - design/tools/tool/TOOL-026.md
  - design/tools/tool/TOOL-027.md
  - design/tools/tool/TOOL-028.md
  - design/tools/tool/TOOL-029.md
  - design/tools/tool/TOOL-030.md
  - design/tools/tool/TOOL-031.md
  - lectures/lecture-07/lecture.ncl
ordinal: 99000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors need readable references across independent labs and lectures while reports and links depend on stable numeric IDs. Instructors already check out lab repositories under the course.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Course catalogs supply stable symbolic keys for concepts, principles, operations, tools and competencies. Renaming a display title preserves the key and numeric ID.
- [x] #2 The generated course registry exports canonical IDs such as CONCEPT-009 through readable Nickel bindings. Duplicate keys within a namespace, dangling IDs and stale output fail validation.
- [x] #3 A lecture and a nested lab fixture resolve the same binding via relative imports in the course checkout. Document regeneration and instructor checkout requirements without a reverse submodule or separate release.
- [x] #4 The TOOL catalog and registry include stack components alongside directly operated tools. Update the catalog inclusion rule and classify FastAPI as a framework, PostgreSQL as a DBMS and psql as a CLI.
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
1. Give the five catalogs explicit stable keys in record metadata and add classified stack components.
2. Generate design/registry.ncl with validation and a drift check.
3. Use relative imports in Lecture 7 and a nested lab fixture, document the workflow and verify exports, negative cases and design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Explicit front matter keys avoid deriving identity from mutable titles. Record filenames and headings supply canonical IDs, with catalog index reconciliation to catch missing records. The generated file travels with the course revision. Relative imports require the pinned checkout layout, reproduced in temporary test fixtures. Tool kind stays in the catalog so stack and operation references share one ID.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated 84 bindings across five catalogs, migrated Lecture 7 coverage, classified psql, FastAPI and PostgreSQL, refreshed reviews and documented regeneration and checkout. All seven renderer drift checks and 83 design tests passed, including title stability, duplicates, missing records, stale output and nested lab imports. Lecture 7 JSON matched byte for byte. git diff --check passed for design and lecture changes. No design checks skipped. The lab import is a fixture. Lab-owned specs remain in TASK-143.
<!-- SECTION:FINAL_SUMMARY:END -->
