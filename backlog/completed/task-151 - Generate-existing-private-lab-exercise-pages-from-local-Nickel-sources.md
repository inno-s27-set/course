---
id: TASK-151
title: Generate existing private lab exercise pages from local Nickel sources
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T23:32:23Z'
updated_date: '2026-12-22T23:40:32Z'
labels: []
dependencies: []
ordinal: 108000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
All ten private lab checkouts have exercise pages. Preserve the implemented pilot and distinguish pending work from runnable instructions while weekly reviews still need course-only data.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All existing private exercise pages regenerate and pass drift checks.
- [x] #2 Lab 07 retains the original instructions and local mapping, and unfinished lab pages remain explicit about their status.
- [x] #3 Document and verify regeneration and course-only checks.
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
Use the existing lab contract for the pilot. Give unfinished labs local draft prompts based on weekly tasks, without inventing assessed outcomes or runtime files. Verify every page, the public fixture and course reviews.

Instructors have private checkouts. Move the ten lab schedules and scheduled exercise data into the private repositories, preserve report IDs and compare evaluated records with HEAD. Keep the public renderer fixture independently testable.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The course plans now import lab/plan.ncl. The three Lab 07 exercises own the runnable instructions, activities, outcomes and capabilities. Labs 03 and 04 keep the multi-page investigation data together. Draft groups share the original task budgets and cannot be staged for release. Private lab inputs now affect readiness revisions. All ten plans and five scheduled catalog records evaluated identically to HEAD.

All 99 design tests passed. All 30 private pages and the public fixture passed drift checks. Verified local exercise links, unchanged Lab 07 Markdown, student-only staging of the pilot pages and linked documentation, six report checks and scoped git diff --check. No live application rehearsal or publication. Changes remain in the course and lab working trees.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved lab schedules and instructions into the ten instructor checkouts and generated 30 pages. The pilot is unchanged and the other 27 pages are previews. Instructor generation requires the private checkouts. Students read the generated files. Course reports retain their existing catalog IDs.
<!-- SECTION:FINAL_SUMMARY:END -->
