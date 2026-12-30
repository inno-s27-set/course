---
id: TASK-304.12
title: Build a self-contained Svelte and TypeScript explorer
status: To Do
assignee: []
created_date: '2026-12-30T12:50:35Z'
labels:
  - design
  - curriculum
  - instructor-views
  - explorer
dependencies: []
references:
  - flake.nix
  - nix
  - design/helpers/review.template.html
  - design/helpers/render/render_competencies.py
  - design/helpers/format_views.py
  - design/helpers/tests/test_format_views.py
documentation:
  - doc-25
parent_task_id: TASK-304
type: feature
ordinal: 193000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors should be able to download a single HTML file, disconnect and open it directly. The current competency renderer already produces a standalone page. A Svelte and TypeScript interface needs a reproducible course build without depending on a particular private lab checkout for frontend packages.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Course tooling pins the Svelte and TypeScript build dependencies for design/helpers/explorer/ and supports a documented build and type check in the existing development environment. The frontend builds with a public fixture independently of private lab package installations.
- [ ] #2 A build from a supplied dataset produces one design/views/explorer.html containing the compiled interface, styles, assets and safely embedded data. No sibling bundles, source maps, external fonts, runtime fetches, database or server are needed.
- [ ] #3 A browser test opens the artifact over file:// with networking disabled and renders the fixture. Text containing markup, quotes and a closing script tag stays inert and round-trips intact. Invalid or incompatible data yields an understandable error.
- [ ] #4 Rebuilding with identical inputs is deterministic. The documented drift check rejects a stale artifact and the repository formatting workflow preserves the executable page.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
