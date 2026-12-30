---
id: TASK-304.10
title: Show first tool exposure, practice and reuse across weeks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:58Z'
updated_date: '2026-12-30T18:10:59Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.1
references:
  - design/curriculum/tools.md
  - design/helpers/render/render_tools.py
  - design/helpers/tests/test_tool_claims.py
  - design/helpers/tests/test_tools.py
  - TASK-192
  - TASK-221
documentation:
  - doc-25
  - doc-23
  - doc-24
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render/render_tools.py
  - design/helpers/tests/test_tools.py
  - design/views/tools.md
parent_task_id: TASK-304
type: enhancement
ordinal: 191000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A tool can be installed for an activity, demonstrated by staff or operated by a student. Counting all three as student practice hides weeks that introduce too many interfaces and overstates what students have done. Keep the existing derivation from exact competency levels.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/views/tools.md shows first recorded exposure, confirmed new interfaces when earlier coverage is complete, reuse, practice and checks by week. Identify concentrated introductions, conditional use and tools with no later mapped use, with links to the underlying operations.
- [x] #2 Derive tool claims from the roles and exact levels in doc-23. Keep setup, staff provisioning, demonstrations, tool-free performance, unknown mappings and student operation distinguishable. Avoid adding a second authored list of tools to operations.
- [x] #3 Tests cover conditional Docker use, the distinction between pgAdmin and psql and interpretation of supplied rows. Reconcile weekly counts and occurrences with the existing tool report and explain any changed classification.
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
1. Reuse the tool renderer’s exact-level claims, role categories and source links for a weekly instructor view. Highlight the largest first exposures and tools lacking recorded reuse.
2. Preserve the existing review during migration, distinguish setup and private or incomplete coverage, and update editing instructions.
3. Reconcile counts and occurrences, exercise partial coverage and pilot cases, and run tool tests and drift checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Render both reports from the same exact-level claims and operation links in one pass. The weekly view highlights the peak of five first records in Week 1 and eight tools without mapped reuse. No current classifications changed. A schedule that omits a whole week now leaves new-interface counts unknown thereafter, like a partially reviewed week. Quiz review gaps are flagged without publishing solutions.

Compared all 11 weekly summaries and 187 source occurrences with the existing matrix. Verified conditional Docker, pgAdmin demonstration, psql practice, tool-free saved rows, missing weeks, links and stale output handling. The tools, tool claims and operation coverage suites passed (38 tests, 3 subtests), as did render_tools.py --check and git diff --check for design. The full suite was outside this focused run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added design/views/tools.md and documented how to regenerate both tool reports. All current weekly counts and occurrences agree. Earlier gaps leave new-interface counts unknown from Week 5 onward. Later use and individual proficiency cannot be inferred from missing records.
<!-- SECTION:FINAL_SUMMARY:END -->
