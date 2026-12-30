---
id: TASK-304
title: Organize instructor reviews and build the offline curriculum explorer
status: To Do
assignee: []
created_date: '2026-12-30T12:48:21Z'
updated_date: '2026-12-30T18:57:34Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies: []
references:
  - design/README.md
  - design/AGENTS.md
  - design/plans/README.md
  - design/helpers/README.md
  - design/helpers/export_explorer.py
  - TASK-126
  - TASK-192
  - TASK-221
  - design/helpers/competency_model.py
documentation:
  - doc-25
type: feature
ordinal: 181000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors currently have to reconcile long weekly pages, course-wide tables and an interactive competency catalogue to answer a single teaching question. Give them concise Markdown for routine decisions and a searchable Svelte and TypeScript snapshot for tracing evidence. Keep the eleven weekly entry points and the existing sources of course policy, teaching intent and student guidance.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The curriculum, weekly plans and course-wide views answer the distinct questions in doc-25. Instructors can start from design/README.md and reach the relevant findings and teaching materials for all eleven weeks.
- [ ] #2 The generated Markdown and single-file offline explorer agree on the evidence, preserve unknowns and reviewed gaps, and connect findings to the underlying sources without publishing private assessment material.
- [ ] #3 The migration accounts for all existing reports and unique teaching guidance. Reproducible builds, cross-repository links, evidence comparisons, offline use and publication checks are verified before the old outputs are retired.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
