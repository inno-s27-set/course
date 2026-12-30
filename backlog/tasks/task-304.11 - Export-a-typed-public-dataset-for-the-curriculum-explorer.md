---
id: TASK-304.11
title: Export a typed public dataset for the curriculum explorer
status: To Do
assignee: []
created_date: '2026-12-30T12:50:33Z'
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
- [ ] #1 A documented, versioned export contract covers canonical entities, memberships, relationships, chronological events, exact performances, guidance, review scope, derived findings and safe source links. Stable IDs preserve multiple occurrences without expanding every unknown item-week combination.
- [ ] #2 The build validates the actual JSON and generates TypeScript types from the same contract. Tests detect incompatible types, duplicate IDs and unexpected broken references, while explicitly unresolved evidence remains representable.
- [ ] #3 Export only approved fields. Fixtures with private quiz prompts, keys, TA notes, student data, credentials and absolute checkout paths leave no private values in the dataset. Sharing an entity between private and public inputs does not leak private fields.
- [ ] #4 Tests compare the export with the shared analysis, including multi-topic items, missing versus reviewed roles and repeated targets. Repeated builds from identical inputs give the same export.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
