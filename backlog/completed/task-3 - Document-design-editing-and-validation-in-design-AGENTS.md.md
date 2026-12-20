---
id: TASK-3
title: Document design editing and validation in design/AGENTS.md
status: Done
assignee:
  - '@codex'
created_date: '2026-12-17T11:35:16Z'
updated_date: '2026-12-17T11:41:21Z'
labels: []
dependencies:
  - TASK-2
references:
  - AGENTS.md
  - design/README.md
modified_files:
  - design/AGENTS.md
type: docs
ordinal: 3000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course design combines authored documents, shared schedule data and generated reviews. Agents need local guidance to avoid overwriting generated work or leaving linked outcomes and assessments inconsistent.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/AGENTS.md explains where new material belongs in the reorganized tree and links to relevant guides without duplicating repository-wide rules.
- [x] #2 The instructions identify editable sources and generated outputs, explain shared IDs and prerequisites, and specify which outputs to commit with input changes.
- [x] #3 Documented commands for regeneration, drift checks and competency tests work from the repository root. Guidance covers checking links after moves.
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Map design directories and source files to their generated reviews.
2. Write local guidance for linked IDs, assessment changes and file moves.
3. Run the documented commands from the repository root and verify links and output diffs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Verified all six guide links including both assessment anchors. Ran all five documented commands from the repository root with Python 3.13.12. Regeneration left all three tracked reviews unchanged.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added design/AGENTS.md to map authored inputs to generated reviews and explain how to keep prerequisites, assessment evidence and links consistent. Both drift checks and all six competency tests passed.
<!-- SECTION:FINAL_SUMMARY:END -->
