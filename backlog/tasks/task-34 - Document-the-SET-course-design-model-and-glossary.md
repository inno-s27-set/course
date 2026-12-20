---
id: TASK-34
title: Document the SET course design model and glossary
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T17:38:50Z'
updated_date: '2026-12-20T17:40:37Z'
labels: []
dependencies: []
references:
  - design/README.md
  - design/operations/README.md
  - design/competencies/README.md
modified_files:
  - design/README.md
  - design/model.md
  - design/glossary.md
type: docs
ordinal: 34000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Contributors currently have to piece together the relationships between tools, operations and competencies from separate catalogues. They need a common reference for deciding what to record and what student performance demonstrates. Course vocabulary also includes terms that can grow independently of the model.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/model.md diagrams how topics, tools, operations and competencies relate to one another and to problems, outcomes, activities, checks, evidence and criteria. It distinguishes documented relationships from proposed ones.
- [x] #2 A changed-vote example shows how replacing a tool can preserve an operation and how guided execution differs from evidence of independent judgment.
- [x] #3 design/glossary.md gives concise alphabetical definitions for model terms and includes at least one term outside the model, such as SWP.
- [x] #4 The glossary links relevant entries to model sections, the model links back to definitions, and contributors can tell when to extend only the glossary and where to find catalogue rules.
- [x] #5 design/README.md links to both documents and all new local links and heading anchors resolve.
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
1. Trace catalogue links and Week 7 pilot relationships.
2. Write the model, worked example and glossary, then link them from the design index.
3. Validate local links, headings, formatting and task criteria.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept definitions alphabetical and separate from relationships so terms such as SWP can stand alone. Dashed arrows distinguish proposed OP and CMP mappings from documented pilot links. Reviewed the vote example against OP-001 and CMP-012. Verified 46 local links including anchors and 13 ordered terms. ESLint, Prettier and scoped diff checks passed. Repository-wide diff check flagged pre-existing whitespace in syllabus.md:210. No generated inputs changed. Mermaid rendering was not tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added a linked course model and glossary to the design index. The changed-vote example illustrates what evidence supports independent judgment. Local links, glossary ordering and Markdown checks passed. Proposed mappings remain conceptual.
<!-- SECTION:FINAL_SUMMARY:END -->
