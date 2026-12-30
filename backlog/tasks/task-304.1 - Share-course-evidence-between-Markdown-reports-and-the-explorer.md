---
id: TASK-304.1
title: Share course evidence between Markdown reports and the explorer
status: To Do
assignee: []
created_date: '2026-12-30T12:49:03Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies: []
references:
  - design/helpers/plans.py
  - design/helpers/course_coverage.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests
  - TASK-165
documentation:
  - doc-25
  - doc-9
  - doc-18
  - doc-23
  - doc-24
parent_task_id: TASK-304
type: enhancement
ordinal: 182000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Separate renderers currently assemble overlapping schedules, teaching links and competency data. Reuse the existing Python analyses and in-memory SQLite model so a change in one authoritative source reaches every consumer with the same meaning. Preserve the different rules for preparation, broad teaching coverage and exact performance.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A shared build-time model exposes all eleven plans, canonical catalogue identities, topic membership, expectations, timed events, operations, checks, source locations and relationships from the pinned inputs. It requires no persistent database or second authored mapping.
- [ ] #2 Queries retain actor, order, decision scope, role, knowledge action or exact level, guidance, review state, assumptions and provenance. They preserve the difference between planned and authored evidence, a reviewed absence and missing information.
- [ ] #3 A fixture change to one scheduled source reaches both report and export consumers. Regression cases cover shared items, multiple targets on one check, untimed activities and unresolved records without duplicating checks or minutes.
- [ ] #4 Record a reproducible comparison with the current report inputs for later migration checks. The comparison captures counts, evidence identities and relevant findings without committing private records.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
