---
id: TASK-304.11
title: Export a typed public dataset for the curriculum explorer
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:50:33Z'
updated_date: '2026-12-30T18:17:59Z'
labels:
  - design
  - curriculum
  - instructor-views
  - explorer
dependencies:
  - TASK-304.1
references:
  - design/helpers/render/render_competencies.py
  - design/helpers/course_coverage.py
  - design/helpers/render/render_revision.py
  - design/helpers/tests/test_revision_release.py
  - design/curriculum/competencies.ncl
  - design/AGENTS.md
documentation:
  - doc-25
  - doc-9
  - doc-23
  - doc-24
modified_files:
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/course_evidence.py
  - design/helpers/explorer/__init__.py
  - design/helpers/explorer/contract.py
  - design/helpers/explorer/dataset.ts
  - design/helpers/export_explorer.py
  - design/helpers/tests/test_explorer_export.py
parent_task_id: TASK-304
type: feature
ordinal: 192000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A downloaded HTML file exposes every embedded record, even when a filter hides it. The browser needs a compact, versioned representation of publishable curriculum evidence that stays consistent with Python analyses and the TypeScript interface.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A documented, versioned export contract covers canonical entities, memberships, relationships, chronological events, exact performances, guidance, review scope, derived findings and safe source links. Stable IDs preserve multiple occurrences without expanding every unknown item-week combination.
- [x] #2 The build validates the actual JSON and generates TypeScript types from the same contract. Tests detect incompatible types, duplicate IDs and unexpected broken references, while explicitly unresolved evidence remains representable.
- [x] #3 Export only approved fields. Fixtures with private quiz prompts, keys, TA notes, student data, credentials and absolute checkout paths leave no private values in the dataset. Sharing an entity between private and public inputs does not leak private fields.
- [x] #4 Tests compare the export with the shared analysis, including multi-topic items, missing versus reviewed roles and repeated targets. Repeated builds from identical inputs give the same export.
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
1. Project public catalogue, schedule and demand evidence from CourseEvidence, retaining repeated operations and explicit review scope.
2. Generate TypeScript declarations and validate serialized JSON using a single versioned contract with reference checks.
3. Verify determinism, analysis parity, private-field exclusion and failure modes, then document the build.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
A closed TypedDict contract drives both TypeScript and validation of the actual serialized payload without adding a build dependency. The SQLite view exposes insertion order so identical-looking occurrences retain their own demand references. Only public catalogue and scheduling fields are selected. Generic quiz titles and operation ordinals avoid copying private solutions. Sparse weekly mappings and reviewed item lists preserve unknown coverage. The optional standalone JSON is temporary to avoid maintaining a second snapshot beside the future HTML.

All 15 export tests passed. The 542,976-byte exports under PYTHONHASHSEED 12 and 91 were identical. Strict TypeScript compilation of the real JSON assigned to Dataset passed with an available local compiler, as did --check for the generated types and standalone JSON. The parent agent handles the repository suite. No browser task is included.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Exported 630 entities, 422 chronological events and 363 demand paths under public contract v1. Added generated TypeScript interfaces, validation, documentation and regression tests for repeated targets, review scope, privacy, deterministic builds and malformed references. All 15 export tests and drift checks passed. The explorer UI and offline bundling remain separate tasks.
<!-- SECTION:FINAL_SUMMARY:END -->
