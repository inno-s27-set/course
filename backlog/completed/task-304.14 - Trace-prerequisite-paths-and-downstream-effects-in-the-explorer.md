---
id: TASK-304.14
title: Trace prerequisite paths and downstream effects in the explorer
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:50:38Z'
updated_date: '2026-12-30T18:39:17Z'
labels:
  - design
  - curriculum
  - instructor-views
  - explorer
dependencies:
  - TASK-304.8
  - TASK-304.13
references:
  - design/curriculum/prerequisites.ncl
  - design/helpers/course_coverage.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_prerequisites.py
  - design/assessment/competency-evidence.md
  - design/model.md
documentation:
  - doc-25
  - doc-9
  - doc-24
modified_files:
  - design/helpers/README.md
  - design/helpers/explorer/App.svelte
  - design/helpers/explorer/Paths.svelte
  - design/helpers/explorer/contract.py
  - design/helpers/explorer/dataset.ts
  - design/helpers/explorer/fixture.json
  - design/helpers/explorer/main.ts
  - design/helpers/explorer/paths.test.mjs
  - design/helpers/explorer/search.ts
  - design/helpers/export_explorer.py
  - design/helpers/tests/test_explorer_export.py
  - design/views/explorer.html
parent_task_id: TASK-304
type: feature
ordinal: 195000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A teacher considering moving or removing an activity needs to see later uses. A reviewer starting from an assessment needs the reverse path to earlier opportunities. Use the same cited relationships and judgments as the Markdown reports so the browser does not invent preparation or readiness claims.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 From an exercise, check or performance, an instructor can follow direct and indirect requirements back to earlier matching events, later teaching and relevant entry assumptions. Show source, timing, supplied help, guidance and the reason each step counts or remains unresolved.
- [x] #2 From an activity or learning item, an instructor can inspect later dependent operations, exercises and checks, including other mapped opportunities. Separate explicit sequencing links from learning requirements and label possible effects of a move as candidates for review.
- [x] #3 Assessment detail shows publishable target, level, sampling, individual or group evidence and limitations consistent with assessment.md. Unreviewed paths, cycles and unavailable evidence are visible and traversal always terminates.
- [x] #4 Offline tests cover a check with more than one target, an indirect prerequisite, a cycle, uncertain ordering and an alternative earlier opportunity. Match findings to the Markdown views and confirm both directions of navigation.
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
1. Export shared preparation judgments, exercise entry findings, background assumptions and public assessment classifications with typed references.
2. Add linked backward and forward detail views, keeping explicit sequence and review candidates distinct.
3. Check against Markdown and run export, type, offline navigation, cycle and drift tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Version 3 carries the same bounded demand paths, earlier matches, assessment classifications and exercise boundary judgments used in Markdown. The browser reverses those links to suggest downstream reviews. Explicit sequence links and background claims stay separate from preparation. The published course contains no cycle, so the browser test builds a synthetic cycle through the validated contract.

Passed 51 Python tests and 2 subtests for export, preparation, assessment, coverage and prerequisites. All three offline Chromium tests passed, including a three-target check, indirect citation, earlier alternatives, uncertain order, a cycle and return navigation. Svelte reported zero errors and warnings. Snapshot/type and HTML drift checks, formatting and design whitespace checks passed. The full course suite belongs to TASK-304.16.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added offline preparation and downstream navigation, assessment evidence limits and links to shared review findings. Verified browser behavior and parity with Markdown under the pinned inputs. Unknown evidence remains open for instructor review.
<!-- SECTION:FINAL_SUMMARY:END -->
