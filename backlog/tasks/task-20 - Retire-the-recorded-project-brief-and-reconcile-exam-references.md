---
id: TASK-20
title: Retire the recorded project brief and reconcile exam references
status: To Do
assignee: []
created_date: '2026-12-20T08:31:38Z'
labels: []
dependencies:
  - TASK-18
  - TASK-19
references:
  - design/assessment/final.md
  - design/AGENTS.md
type: docs
ordinal: 20000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The earlier brief still supplies links and grading assumptions across course guides and generated reviews. Retiring it safely requires preserving the decision history and distinguishing provisional exam rules.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Remove final.md after preserving useful guidance and rationale. Historical references retain context and resolve to stable sources.
- [ ] #2 Current guides, instructions and evidence mappings no longer present recording requirements or old thresholds as exam policy.
- [ ] #3 Check incoming links, regenerate affected outputs from source and pass renderer drift checks and competency tests.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
