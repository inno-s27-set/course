---
id: TASK-324.14
title: Export a typed public dataset for the student explorer
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:52:02Z'
updated_date: '2026-12-30T22:47:26Z'
labels:
  - students
  - student-views
  - explorer
dependencies:
  - TASK-324.11
  - TASK-324.12
references:
  - design/helpers/export_explorer.py
  - design/helpers/explorer/contract.py
  - design/helpers/explorer/dataset.ts
  - design/helpers/tests
  - TASK-304.11
documentation:
  - doc-29
modified_files:
  - design/helpers/README.md
  - design/helpers/explorer/contract.py
  - design/helpers/explorer/student.py
  - design/helpers/explorer/studentDataset.ts
  - design/helpers/export_explorer.py
  - design/helpers/render/student_lookup.py
  - design/helpers/tests/test_student_export.py
parent_task_id: TASK-324
type: enhancement
ordinal: 196000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The existing instructor snapshot includes curriculum review details and source links. Student searches need the same course facts as the Markdown views with a smaller, explicitly reviewed set of fields and public destinations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A versioned student export with checked TypeScript types reuses existing evidence and identities for weeks, topics, terms, skills, tools, practice, revision and public resources. Changing a shared record updates the corresponding Markdown and export consistently.
- [x] #2 Export validation covers stable identifiers, resolvable relationships, partial records, safe destinations and deterministic regeneration. Browser code does not recalculate teaching, assessment or preparation judgments.
- [x] #3 Tests inject private quiz and TA text, personal data and private links and confirm their absence from the exported payload. Existing instructor export checks still pass.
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
1. Share weekly, topic, skill and tool facts with the Markdown renderers. 2. Add a closed student schema and export mode with link and relationship validation. 3. Check reproducibility, privacy, partial plans, shared edits, TypeScript and instructor compatibility.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The exporter selects student fields directly from course evidence. Filtering the instructor payload could leak review fields. Both Markdown and JSON now use the same topic and tool classifications. Empty resources remain unavailable. The snapshot stays an intermediate artifact like the instructor export.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added --student, a closed version 1 schema and generated TypeScript covering 11 weeks, 202 items and 169 activities. All 32 focused export and lookup tests passed, including instructor compatibility, private canaries, invalid relationships, changed and partial plans. Regeneration matched the snapshot and interfaces. Svelte check passed with zero warnings. Full repository checks deferred to integration. Content authors must still review prose intended for publication.
<!-- SECTION:FINAL_SUMMARY:END -->
