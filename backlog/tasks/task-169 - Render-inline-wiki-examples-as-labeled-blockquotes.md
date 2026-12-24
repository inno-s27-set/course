---
id: TASK-169
title: Render inline wiki examples as labeled blockquotes
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T16:33:25Z'
updated_date: '2026-12-24T16:44:59Z'
labels:
  - wiki
dependencies: []
references:
  - wiki/build.py
documentation:
  - doc-7
modified_files:
  - wiki/CONTRIBUTING.md
  - wiki/access.md
  - wiki/access.ncl
  - wiki/architecture.md
  - wiki/architecture.ncl
  - wiki/build.py
  - wiki/containers/storage.md
  - wiki/containers/storage.ncl
  - wiki/contracts.ncl
  - wiki/database.md
  - wiki/database.ncl
  - wiki/devshell.md
  - wiki/devshell.ncl
  - wiki/infrastructure.md
  - wiki/infrastructure.ncl
  - wiki/networking.md
  - wiki/networking.ncl
  - wiki/python.md
  - wiki/python.ncl
  - wiki/shell.md
  - wiki/shell.ncl
  - wiki/ssh.md
  - wiki/ssh.ncl
  - wiki/test_build.py
  - wiki/testing.md
  - wiki/testing.ncl
ordinal: 97000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need to distinguish general rules from illustrative cases in existing and future wiki sections.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Sections support ordered examples with a body and optional context. Plain and contextual labels match doc-7.
- [x] #2 All paragraphs of each example render inside the quote. Surrounding prose stays outside and inline examples receive no IDs.
- [x] #3 Existing inline illustrations use the convention. Tests cover multiline Markdown, multiple examples, unchanged anchors and sections without examples.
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
1. Replace singular term examples with ordered, validated examples on shared section content. Render labels and quote every line, separating following prose even when continue_paragraph is set.
2. Migrate term illustrations and embedded sample output, preserving instructions before and after each example. Update author guidance and regenerate pages.
3. Test multiline Markdown, ordering, context, prose boundaries, anchors and unchanged sections. Run wiki checks and compare registry and heading stability.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated 18 term illustrations and three embedded samples to ordered examples. Optional introduction keeps setup instructions ahead of the quote and section body follows it. Blank quoted lines preserve Markdown paragraphs and fenced output. Inline records have no registry identity. Updated contributor guidance and regenerated 11 articles. All 14 wiki tests, python3 build.py --check and git diff --check -- wiki passed. Compared the pre-task wiki snapshot with generated output and confirmed unchanged headings, HTML anchors and registry bytes. No live GitHub or lab VM checks were run for this formatting change.

Review follow-up preserves leading Markdown fences, lists, indented code, headings and nested quotes by separating the label with a quoted blank line. Ordinary prose still starts beside the label. All 15 wiki tests, generated-file check and whitespace check passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated inline illustrations and preserved surrounding prose. All 15 tests and generation checks passed, including leading Markdown blocks corrected after independent review. Live GitHub and VM checks skipped.
<!-- SECTION:FINAL_SUMMARY:END -->
