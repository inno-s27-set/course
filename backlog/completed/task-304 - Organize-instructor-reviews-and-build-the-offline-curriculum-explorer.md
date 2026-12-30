---
id: TASK-304
title: Organize instructor reviews and build the offline curriculum explorer
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:48:21Z'
updated_date: '2026-12-30T21:08:40Z'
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
  - design/curriculum/reviews/instructor-views.md
documentation:
  - doc-25
modified_files:
  - >-
    backlog/docs/doc-25 -
    Instructor-views-and-the-offline-curriculum-explorer.md
type: feature
ordinal: 181000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors currently have to reconcile long weekly pages, course-wide tables and an interactive competency catalogue to answer a single teaching question. Give them concise Markdown for routine decisions and a searchable Svelte and TypeScript snapshot for tracing evidence. Keep the eleven weekly entry points and the existing sources of course policy, teaching intent and student guidance.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The curriculum, weekly plans and course-wide views answer the distinct questions in doc-25. Instructors can start from design/README.md and reach the relevant findings and teaching materials for all eleven weeks.
- [x] #2 The generated Markdown and single-file offline explorer agree on the evidence, preserve unknowns and reviewed gaps, and connect findings to the underlying sources without publishing private assessment material.
- [x] #3 The migration accounts for all existing reports and unique teaching guidance. Reproducible builds, cross-repository links, evidence comparisons, offline use and publication checks are verified before the old outputs are retired.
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
1. Confirm all 18 completed subtasks and review the migration inventory against doc-25.
2. Repair stale tracking links and verify the current pinned reports, publication boundary, reproducible export and offline explorer.
3. Record evidence and limitations against the parent criteria.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
All 18 subtasks are Done in completed history. Repaired doc-25 links, added the final compatibility-page retirement and verified all 20 relative destinations. Each of the eleven weekly entries links to activities, evidence, the brief and plan source. The migration inventory preserves authored guidance and explains the revised Week 5 citation. Markdown and the offline file use one evidence model. Sparse events keep unknown coverage distinct from reviewed absences without embedding every empty combination. Linked source documents require a matching checkout.

Current pinned checkout at 7c8ad75 passed all eight report drift checks, 601 Python tests and 734 subtests including publication sentinels, evidence parity and both pinned consumers. All 653 entity sources and fragments resolved. Python hash seeds 1 and 2 produced identical exports covering 422 events, 63 checks and 363 demand paths. Generated types and HTML matched the checkout. Svelte reported zero warnings or errors and all four offline Chromium tests passed, including keyboard history and script escaping. No selected checks skipped. The pre-retirement comparison is recorded in the migration review.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Verified all 18 completed subtasks and restored the tracking links in doc-25. The eleven weekly plans, instructor reviews and offline explorer agree on the pinned evidence. Report drift, publication, reproducibility, navigation and offline checks passed. The snapshot works offline, while opening linked documents requires the matching checkout. Preparation, proficiency and sequence judgments remain with TASK-192, TASK-221 and TASK-126.
<!-- SECTION:FINAL_SUMMARY:END -->
