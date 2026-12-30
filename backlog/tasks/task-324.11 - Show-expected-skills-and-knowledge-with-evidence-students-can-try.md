---
id: TASK-324.11
title: Show expected skills and knowledge with evidence students can try
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:57Z'
updated_date: '2026-12-30T22:33:00Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.10
references:
  - design/curriculum/expectations.md
  - design/curriculum/knowledge.md
  - design/views/progression.md
  - design/competencies/README.md
  - TASK-221
documentation:
  - doc-29
modified_files:
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/render/render_scope.py
  - design/helpers/render/student_learning.py
  - design/helpers/tests/plans/test_student_learning.py
  - students/views/README.md
  - students/views/skills.md
  - students/views/knowledge.md
parent_task_id: TASK-324
type: feature
ordinal: 193000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course expectations currently use indicator levels and curriculum review categories. Students need to distinguish recognizing a term from applying it and following a demonstration from making a decision themselves.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/views/skills.md gives observable actions, evidence of success, guided and independent practice where recorded and links to weeks or public examples. A demonstration alone never counts as student practice.
- [x] #2 students/views/knowledge.md distinguishes recognize, recall, explain and apply in plain language with direct links to wiki definitions and relevant learning opportunities.
- [x] #3 Learning targets, confirmed assessment criteria, pending judgments and gaps stay distinct. Generated output and tests cover a proposed minimum, differing actions for the same concept, missing practice and a return route to the week.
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
1. Use the scope renderer’s shared competency, knowledge and scheduled event records to show actions and evidence.
2. Link practice by exact level or knowledge action and week, with explicit labels for pending decisions, proposals and missing practice.
3. Add route and evidence tests, regenerate both pages and check drift, links and Markdown.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the scope renderer and exact scheduled actions. Guided and independent practice link back to the matching week. Demonstrations and checks never establish practice. When no level or practice is recorded, a basic example offers a starting point without setting a threshold. Verified Week 7 diagnosis, Week 3 named volume, missing practice, a simulated agreed goal and private quiz exclusion. Seven focused tests, scope regeneration and drift, 764 local links, ESLint, Prettier and scoped whitespace passed. Full suite handled separately by the coordinator.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated student guides covering 92 skill actions and 25 wiki terms, linked from the student views index. Verified exact practice, publication boundaries and navigation. The four proposed minimums and proposed knowledge goals remain unconfirmed. Missing records may reflect partial plans.
<!-- SECTION:FINAL_SUMMARY:END -->
