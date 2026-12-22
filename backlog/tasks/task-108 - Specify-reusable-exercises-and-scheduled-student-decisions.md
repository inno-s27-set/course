---
id: TASK-108
title: Specify reusable exercises and scheduled student decisions
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:35:51Z'
updated_date: '2026-12-22T07:35:48Z'
labels:
  - curriculum
dependencies: []
references:
  - design/exercises/README.md
documentation:
  - doc-3
modified_files:
  - design/README.md
  - design/exercises/README.md
  - design/exercises/ex/EX-001.md
  - design/exercises/ex/EX-006.md
  - design/glossary.md
  - design/helpers/relationships.md
  - design/model.md
  - design/operations/README.md
ordinal: 69000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Exercise authors and instructors need a consistent boundary between reusable requirements and decisions supplied in a particular session. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The model, glossary, relationship reference and author guidance agree on source ownership and activity granularity.
- [x] #2 EX-006 and EX-001 demonstrate starting situation, goal, decisions, observable result, prerequisites, operations, capabilities, constraints and changed cases.
- [x] #3 The examples distinguish supplying a command from supplying the choice of evidence.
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
1. Align the model, glossary, relationship reference and author guidance on reusable decisions and activity boundaries.
2. Apply the template to EX-001 and EX-006 and compare each link with the operation and capability catalogues and weekly sources.
3. Review reuse and support examples, resolve links and run the design renderers, drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept diagnosis and repair under one goal. The weekly plan controls prompts and supplied choices so an exercise link alone cannot imply independent practice. Reviewed OP-010/015 and CAP-001 through CAP-005 against Week 3, and OP-005/001 and CAP-001/015 against the two-poll case. Changing the query client or the voter fixture preserves the goal. Both records match the nine guide sections. Verified 224 local links including 79 anchors, all three renderers and drift checks, 46 tests and scoped git diff --check. No generated changes. Repository-wide diff check flags unrelated pre-existing whitespace at syllabus.md line 208. No design checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Aligned the model, glossary, relationship reference and author guides on activity boundaries and reusable exercise requirements. EX-001 and EX-006 now show observable results and changed cases. The scheduling examples separate command help from choosing evidence. All design tests and link checks passed. Weekly validation remains with TASK-109 and the exercises still await build rehearsal.
<!-- SECTION:FINAL_SUMMARY:END -->
