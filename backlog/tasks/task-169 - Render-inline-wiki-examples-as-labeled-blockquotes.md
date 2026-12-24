---
id: TASK-169
title: Render inline wiki examples as labeled blockquotes
status: To Do
assignee: []
created_date: '2026-12-24T16:33:25Z'
labels:
  - wiki
dependencies: []
references:
  - wiki/build.py
documentation:
  - doc-7
ordinal: 97000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need to distinguish general rules from illustrative cases in existing and future wiki sections.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Sections support ordered examples with a body and optional context. Plain and contextual labels match doc-7.
- [ ] #2 All paragraphs of each example render inside the quote. Surrounding prose stays outside and inline examples receive no IDs.
- [ ] #3 Existing inline illustrations use the convention. Tests cover multiline Markdown, multiple examples, unchanged anchors and sections without examples.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
