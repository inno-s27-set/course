---
id: TASK-324.15
title: Build an offline student explorer with Svelte and TypeScript
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:52:13Z'
updated_date: '2026-12-30T22:52:10Z'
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
modified_files:
  - design/helpers/README.md
  - design/helpers/explorer/build.mjs
  - design/helpers/explorer/Student.svelte
  - design/helpers/explorer/studentMain.ts
  - design/helpers/explorer/student.test.mjs
  - students/README.md
  - students/views/README.md
  - students/views/explorer.html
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
- [x] #1 The existing Svelte and TypeScript toolchain produces a deterministic self-contained students/views/explorer.html with week, topic, skill and tool entry points. The instructor build and interface remain available.
- [x] #2 Search by title or ordinary words, filter by week or activity, clear filters, recover from no matches and return to previous results with the query intact. A named volume search reaches Week 3 and a skill search reaches relevant practice.
- [x] #3 Search, filtering and internal navigation work from a downloaded file with the network disabled, keyboard only and at a narrow viewport. No server, login, external assets or runtime fetches are required.
- [x] #4 Students can find the FAQ, Markdown alternatives and public resources and tell which external links need connectivity or a matching checkout. The built HTML passes payload and offline interaction checks.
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
1. Add a student entry point and validate its payload with the existing bundler. 2. Build searchable, linked student views with keyboard navigation and Markdown alternatives. 3. Rebuild and check both snapshots and test the downloaded page offline at phone width.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Share packaging with the instructor page but validate a separate public snapshot before embedding. Keep filters in memory and restore focus to the originating result. Topics match through member activities only. Relative Markdown and wiki links require the matching checkout. Full course tests deferred to the integration task.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the downloadable student explorer and navigation from the handbook. Both fresh exports passed HTML drift checks, Svelte reported zero errors and warnings, and all five browser tests passed. Offline Chromium at 320px covered keyboard navigation, named volume, topic filters, Week 3, skill practice, no matches, damaged snapshots, private field rejection and no network requests. Reloading clears filters.
<!-- SECTION:FINAL_SUMMARY:END -->
