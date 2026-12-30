---
id: TASK-324.15
title: Build an offline student explorer with Svelte and TypeScript
status: To Do
assignee: []
created_date: '2026-12-30T21:52:13Z'
labels:
  - students
  - student-views
  - explorer
dependencies:
  - TASK-324.14
references:
  - design/helpers/explorer/App.svelte
  - design/helpers/explorer/search.ts
  - design/helpers/explorer/build.mjs
  - design/views/README.md
  - TASK-304.12
documentation:
  - doc-29
parent_task_id: TASK-324
type: feature
ordinal: 197000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students who start with a skill, a tool or a topic need to follow it across weeks and return to their search. The existing Svelte instructor explorer offers reusable tooling for a separate student experience.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The existing Svelte and TypeScript toolchain produces a deterministic self-contained students/views/explorer.html with week, topic, skill and tool entry points. The instructor build and interface remain available.
- [ ] #2 Search by title or ordinary words, filter by week or activity, clear filters, recover from no matches and return to previous results with the query intact. A named volume search reaches Week 3 and a skill search reaches relevant practice.
- [ ] #3 Search, filtering and internal navigation work from a downloaded file with the network disabled, keyboard only and at a narrow viewport. No server, login, external assets or runtime fetches are required.
- [ ] #4 Students can find the FAQ, Markdown alternatives and public resources and tell which external links need connectivity or a matching checkout. The built HTML passes payload and offline interaction checks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
