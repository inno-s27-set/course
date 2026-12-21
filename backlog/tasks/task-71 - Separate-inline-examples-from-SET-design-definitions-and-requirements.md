---
id: TASK-71
title: Separate inline examples from SET design definitions and requirements
status: To Do
assignee: []
created_date: '2026-12-21T05:59:48Z'
labels: []
dependencies: []
references:
  - design/AGENTS.md
  - design/model.md
  - design/glossary.md
type: docs
ordinal: 32000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Readers encounter “submission” in the design model without knowing whether it means an attempt in Debugging Gym or work handed in for grading. Similar shifts into vote counting, storage and staffing examples blur where general guidance resumes. Apply the convention in design/AGENTS.md to existing prose. The migration to Lecture Polls belongs to TASK-16.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 In design/model.md and design/glossary.md, definitions and general explanations stand alone, with illustrative scenarios clearly marked from beginning to end.
- [ ] #2 Examples that rely on application or pilot vocabulary identify the context and explain unfamiliar terms such as “submission” on first use.
- [ ] #3 In design/competencies/README.md and design/assessment/{assessment,grading,exam}.md, illustrative cases and calculations are visibly separate from competency expectations, grading rules and staffing requirements.
- [ ] #4 Existing worked examples remain easy to find without redundant labels, links and anchors resolve, and course requirements are unchanged.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
