---
id: TASK-3
title: Document design editing and validation in design/AGENTS.md
status: To Do
assignee: []
created_date: '2026-12-17T11:35:16Z'
labels: []
dependencies:
  - TASK-2
references:
  - AGENTS.md
  - design/README.md
type: docs
ordinal: 3000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course design combines authored documents, shared schedule data and generated reviews. Agents need local guidance to avoid overwriting generated work or leaving linked outcomes and assessments inconsistent.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 design/AGENTS.md explains where new material belongs in the reorganized tree and links to relevant guides without duplicating repository-wide rules.
- [ ] #2 The instructions identify editable sources and generated outputs, explain shared IDs and prerequisites, and specify which outputs to commit with input changes.
- [ ] #3 Documented commands for regeneration, drift checks and competency tests work from the repository root. Guidance covers checking links after moves.
<!-- AC:END -->
