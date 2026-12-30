---
id: TASK-304.13
title: Search the curriculum and follow an item through the course
status: To Do
assignee: []
created_date: '2026-12-30T12:50:36Z'
labels:
  - design
  - curriculum
  - instructor-views
  - explorer
dependencies:
  - TASK-304.3
  - TASK-304.11
  - TASK-304.12
references:
  - design/curriculum/topic-coverage.md
  - design/curriculum/competencies.html
  - design/helpers/review.template.html
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_competencies.py
  - design/curriculum/reviews/knowledge-pilot.md
documentation:
  - doc-25
  - doc-10
  - doc-24
parent_task_id: TASK-304
type: feature
ordinal: 194000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The exhaustive topic table repeats hundreds of unknown rows and the existing HTML catalogue filters pre-rendered cards. Instructors need a quick route from a name or ID to its timeline and from a teaching claim to its source, while keeping the useful searches in the current catalogue.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The Svelte interface opens the real published dataset. Search by name or canonical ID across topics, concepts, principles, competencies, indicators, levels, tools, exercises, weeks and checks. Preserve the existing catalogue, weekly problem, pilot, status and evidence lookups.
- [ ] #2 Combine and reset filters for week, topic or kind, teaching role, guidance and review state. Show result counts and empty states. Keyboard navigation, focus and browser history let users open a result and return to the same filtered list.
- [ ] #3 The timeline displays chronological teaching, assumptions, practice and checks with the exact action or level, support and source. Show reviewed gaps and unknowns on request, including weeks with no mapped roles. Shared items remain discoverable under all their topics without double counting.
- [ ] #4 Offline browser tests trace a Week 3 named volume, a Week 4 loopback address and a competency level to their weekly sources, covering guidance, incomplete evidence, filters and restoration of navigation state. Source links identify when a separate checkout is needed.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
