---
id: TASK-304.13
title: Search the curriculum and follow an item through the course
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:50:36Z'
updated_date: '2026-12-30T18:33:32Z'
labels:
  - design
  - curriculum
  - instructor-views
  - explorer
dependencies:
  - TASK-304.3
  - TASK-304.11
  - TASK-304.12
references:
  - design/curriculum/topic-coverage.md
  - design/curriculum/competencies.html
  - design/helpers/review.template.html
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_competencies.py
  - design/curriculum/reviews/knowledge-pilot.md
documentation:
  - doc-25
  - doc-10
  - doc-24
modified_files:
  - design/helpers/README.md
  - design/helpers/explorer/App.svelte
  - design/helpers/explorer/contract.py
  - design/helpers/explorer/dataset.ts
  - design/helpers/explorer/fixture.json
  - design/helpers/explorer/main.ts
  - design/helpers/explorer/search.ts
  - design/helpers/explorer/search.test.mjs
  - design/helpers/export_explorer.py
  - design/helpers/tests/test_explorer_export.py
  - design/views/explorer.html
parent_task_id: TASK-304
type: feature
ordinal: 194000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The exhaustive topic table repeats hundreds of unknown rows and the existing HTML catalogue filters pre-rendered cards. Instructors need a quick route from a name or ID to its timeline and from a teaching claim to its source, while keeping the useful searches in the current catalogue.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The Svelte interface opens the real published dataset. Search by name or canonical ID across topics, concepts, principles, competencies, indicators, levels, tools, exercises, weeks and checks. Preserve the existing catalogue, weekly problem, pilot, status and evidence lookups.
- [x] #2 Combine and reset filters for week, topic or kind, teaching role, guidance and review state. Show result counts and empty states. Keyboard navigation, focus and browser history let users open a result and return to the same filtered list.
- [x] #3 The timeline displays chronological teaching, assumptions, practice and checks with the exact action or level, support and source. Show reviewed gaps and unknowns on request, including weeks with no mapped roles. Shared items remain discoverable under all their topics without double counting.
- [x] #4 Offline browser tests trace a Week 3 named volume, a Week 4 loopback address and a competency level to their weekly sources, covering guidance, incomplete evidence, filters and restoration of navigation state. Source links identify when a separate checkout is needed.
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
1. Extend the validated public export with course-owned catalogue descriptions, weekly problems, agreement and evidence context, without exporting assessment bodies.
2. Build searchable, filterable Svelte records and linked timelines with history, scoped gaps, source labels and keyboard focus.
3. Exercise the published offline page and public fixture, verify export safety, type checking and drift, then regenerate.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Contract v2 carries catalogue text, 22 additional timed tasks and competency progression from the shared model. Check bodies remain excluded. Each canonical entity has one search row. The interface filters the original event stream and uses the weekly reviewed list for missing roles. URL fragments retain filters without a server. A synthetic reviewed week exercises gaps because the current plans have no reviewed items.

16 export tests, Svelte type checking (zero warnings), both offline Chromium tests and JSON, TypeScript and HTML drift checks passed. Browser coverage includes keyboard return focus, shared topics, pilot status and evidence filters, Week 3 storage, Week 4 loopback and an exact Week 1 level. Targeted formatting and git diff --check -- design passed. Full course suite deferred to TASK-304.16.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published 652 searchable records and 422 events across 11 weeks. Filters, history, related records and source-linked timelines work offline. External Markdown links require the course checkout. The tested export retains weekly problems and public competency reviews while excluding private check bodies. Prerequisite traversal follows in TASK-304.14.
<!-- SECTION:FINAL_SUMMARY:END -->
