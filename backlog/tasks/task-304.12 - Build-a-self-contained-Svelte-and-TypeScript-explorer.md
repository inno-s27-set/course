---
id: TASK-304.12
title: Build a self-contained Svelte and TypeScript explorer
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:50:35Z'
updated_date: '2026-12-30T18:27:18Z'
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
modified_files:
  - design/helpers/explorer/App.svelte
  - design/helpers/explorer/build.mjs
  - design/helpers/explorer/build.test.mjs
  - design/helpers/explorer/fixture.json
  - design/helpers/explorer/main.ts
  - design/helpers/explorer/package-lock.json
  - design/helpers/explorer/package.json
  - design/helpers/explorer/tsconfig.json
  - design/helpers/README.md
  - design/views/explorer.html
  - flake.nix
  - nix/modules/course-format.nix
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
- [x] #1 Course tooling pins the Svelte and TypeScript build dependencies for design/helpers/explorer/ and supports a documented build and type check in the existing development environment. The frontend builds with a public fixture independently of private lab package installations.
- [x] #2 A build from a supplied dataset produces one design/views/explorer.html containing the compiled interface, styles, assets and safely embedded data. No sibling bundles, source maps, external fonts, runtime fetches, database or server are needed.
- [x] #3 A browser test opens the artifact over file:// with networking disabled and renders the fixture. Text containing markup, quotes and a closing script tag stays inert and round-trips intact. Invalid or incompatible data yields an understandable error.
- [x] #4 Rebuilding with identical inputs is deterministic. The documented drift check rejects a stale artifact and the repository formatting workflow preserves the executable page.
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
1. Pin local npm dependencies in the existing Node environment and bundle the Svelte interface with escaped public JSON.
2. Add a public fixture, type check and offline browser tests for safety, errors, determinism and drift.
3. Exclude the generated page from formatting and verify the documented build with the course export.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
A package-local npm lockfile keeps the frontend independent of lab installations. The build reuses Python contract validation, escapes less-than signs in JSON and bundles Svelte styles with JavaScript. Formatting skips byte-checked generated files. npm ci, npm run check, npm test and the real export passed. Chromium loaded the fixture offline with hostile text inert, no extra requests, and usable errors for damaged snapshots. Tests verified repeat builds and rejection of stale output. After nix fmt, nix develop ran the real drift check successfully and offline Chromium rendered 11 weeks, 630 items and 422 events. No task checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the documented single-file Svelte build and a checked public course snapshot. Clean installation, type checking, offline browser tests, formatting and drift verification passed. The initial catalogue is ready for search and navigation in TASK-304.13.
<!-- SECTION:FINAL_SUMMARY:END -->
