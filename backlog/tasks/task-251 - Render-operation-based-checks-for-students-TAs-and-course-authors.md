---
id: TASK-251
title: Render operation-based checks for students, TAs and course authors
status: To Do
assignee: []
created_date: '2026-12-27T16:47:51Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-249
references:
  - design/helpers/render/render_scope.py
documentation:
  - doc-14
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current renderers read check-level evidence and expect direct software requirements. Authors need acceptance criteria and a sample solution while student materials must keep answers private.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Student output retains question order and multiline prompts without private instructions, hints, criteria or solutions. TA output shows expected outcomes, optional assistance and limitations, and labels the sequence as one valid method.
- [ ] #2 Instructor, competency and review views use operation-derived objectives and consistent format labels. Exercise briefs inherit capabilities without duplicate entries or false gaps, and standalone needs remain visible.
- [ ] #3 Rendering tests cover exercise, lab and plan checks, alternative valid methods and absent optional fields.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
