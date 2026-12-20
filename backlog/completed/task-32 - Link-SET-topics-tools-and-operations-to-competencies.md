---
id: TASK-32
title: Link SET topics, tools and operations to competencies
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T17:24:50Z'
updated_date: '2026-12-20T17:28:18Z'
labels: []
dependencies: []
modified_files:
  - design/helpers/README.md
  - design/helpers/render_competencies.py
  - design/helpers/render_scope.py
  - design/helpers/review.template.html
  - design/helpers/test_competencies.py
  - design/operations/README.md
  - design/operations/op/OP-001.md
  - design/operations/op/OP-002.md
  - design/operations/op/OP-003.md
  - design/operations/op/OP-004.md
  - design/tools/tool/TOOL-001.md
  - design/tools/tool/TOOL-002.md
  - design/tools/tool/TOOL-003.md
  - design/tools/tool/TOOL-004.md
  - design/topics/README.md
  - design/AGENTS.md
  - design/README.md
  - design/competencies/README.md
  - design/handoff.md
  - design/tools/README.md
  - design/topics/backend.md
  - design/topics/database.md
  - design/topics/observability.md
ordinal: 32000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course authors need to distinguish routine tool use from independent decisions when designing practice.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Indexed records cover SQL execution, Python with uv, debugger use and OpenObserve.
- [x] #2 Records link topics, tools and competencies and explain guided and independent practice.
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
Index the existing topic guides, add numbered tool and operation records, then check cross-links and Markdown.

Move maintenance code to design/helpers and use design/tools for the tool catalogue. Check references and renderer outputs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the existing topic guides as records to preserve their links. Separate student tools from design scripts. Each operation pairs a guided example with a decision tied to a CMP.

Moved renderers, template and tests to design/helpers so design/tools can hold course tools. Verified moved links and anchors, both drift checks and all six tests.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Indexed 11 topic guides, four proposed operations and four tools. Updated maintenance instructions and renderer paths. Links, drift checks and six tests passed. The initial records cover the requested examples.
<!-- SECTION:FINAL_SUMMARY:END -->
