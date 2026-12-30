---
id: TASK-300
title: Group weekly knowledge targets by action and use exact levels
status: To Do
assignee: []
created_date: '2026-12-30T09:56:33Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-299
references:
  - design/plans/plan.ncl
  - design/contracts.ncl
  - design/plans/plan
  - design/helpers/tests/test_weekly_intent.py
  - design/helpers/render/render_scope.py
  - design/curriculum/knowledge.ncl
  - design/helpers/README.md
documentation:
  - doc-24
ordinal: 177000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly assumptions and outcomes describe what staff accept on entry and expect at the end of the week. Their current item records and competencies field differ from the operation syntax in doc-24. Authors should be able to compare intent with scheduled practice and checks without deriving expectations from the schedule.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every weekly inputs.assumed and outcomes.expected declaration and its fixtures use knowledge.<action> for concept and principle lists and levels for exact competency levels. The weekly contract rejects the former knowledge array and competencies field.
- [ ] #2 Tests distinguish an omitted category from explicit knowledge = {} or levels = []. The same item can have different actions or appear in both assumptions and outcomes. Duplicate pairs and invalid references fail.
- [ ] #3 Weekly intent and evidence reviews retain each authored expectation, background claim, scope, tool choice and dependency. Removing a scheduled opportunity still exposes a gap without changing intent. Course-wide decisions and high-level competency references keep their own formats.
- [ ] #4 All eleven plans validate, the weekly authoring examples match the new syntax and regenerated reviews show no unexplained change in assumptions, targets or evidence.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
