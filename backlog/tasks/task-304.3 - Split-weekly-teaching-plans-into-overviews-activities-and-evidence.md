---
id: TASK-304.3
title: Split weekly teaching plans into overviews, activities and evidence
status: To Do
assignee: []
created_date: '2026-12-30T12:49:06Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.1
references:
  - design/plans/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-11/README.md
  - design/helpers/render/render_scope.py
  - design/helpers/render/weekly_intent.py
  - design/helpers/render/render_briefs.py
  - design/helpers/tests/plans/test_views.py
documentation:
  - doc-25
  - doc-13
  - doc-15
  - doc-18
  - doc-24
parent_task_id: TASK-304
type: enhancement
ordinal: 184000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The detailed teaching links and operations in a weekly README obscure what staff should prepare and do in class. Keep the PLAN-NN directories and existing implementation briefs. An instructor should be able to move from a short overview to the schedule or evidence for one activity without reading the whole audit.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 design/plans/README.md remains a compact register for Weeks 1–11. Each PLAN-NN/README.md shows the problem, entry needs, outcomes, session budgets, key checks and links to plan.ncl, materials, brief.md, activities.md and evidence.md.
- [ ] #2 Generated activities.md shows the ordered lecture, lab or defense, timing, instructor demonstrations, student decisions, support, observations and checkpoints. The implementation brief retains setup, fixtures, exercise requirements and verification responsibilities.
- [ ] #3 Generated evidence.md retains weekly intent, scoped assumptions, expected versus scheduled outcomes, preparation, teaching links, operations, levels, tools and assessment evidence with links to their sources. Do not copy private TA procedures or assessment keys.
- [ ] #4 Tests cover a detailed week, a partial plan, Week 1 setup and the Week 11 defense. Check navigation and migrated section links in both directions, with a working route for existing callers during the transition. Counts, budgets and check identities reconcile across all weeks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
