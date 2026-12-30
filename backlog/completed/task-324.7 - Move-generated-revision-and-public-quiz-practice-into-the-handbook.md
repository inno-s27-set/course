---
id: TASK-324.7
title: Move generated revision and public quiz practice into the handbook
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:07Z'
updated_date: '2026-12-30T22:17:18Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.1
references:
  - design/helpers/render/render_revision.py
  - design/assessment/assessment.md
  - design/AGENTS.md
  - TASK-191.16
  - students/revision.md
  - students/quizzes.md
documentation:
  - doc-29
modified_files:
  - README.md
  - backlog/docs/doc-29 - Student-handbook-FAQ-and-offline-Svelte-explorer.md
  - design/AGENTS.md
  - design/README.md
  - design/assessment/assessment.md
  - design/checks.md
  - design/curriculum/README.md
  - design/curriculum/reviews/README.md
  - design/curriculum/reviews/findings.md
  - design/curriculum/reviews/instructor-views.md
  - design/curriculum/reviews/inventory.md
  - design/helpers/README.md
  - design/helpers/render/render_revision.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/test_instructor_index.py
  - design/helpers/tests/test_public_views.py
  - design/plans/README.md
  - design/revision.md
  - design/views/README.md
  - students/README.md
  - students/faq.md
  - students/quizzes.md
  - students/revision.md
parent_task_id: TASK-324
type: enhancement
ordinal: 189000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students currently find the revision tables through design and the practice question inside a long assessment document. They need to connect a quiz session to the right week and use the preparation time effectively.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/quizzes.md explains the format and cumulative scope, links to the applicable missed-quiz rules and offers a public example with an explanation after the learner attempts it.
- [x] #2 The revision renderer owns students/revision.md. All eleven weekly anchors, nine quiz scopes, earlier-week links, preparation allowance and no-further-quiz cases are preserved. Prompts add no homework or guarantee of a question.
- [x] #3 Regeneration, drift checks, tests and inbound links including generated consumers follow the new output. A session 4 lookup reaches Week 3 and earlier material without private quiz content or a second maintained revision page.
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
1. Move the public example into the quiz guide and route students to the correct week and missed-quiz policy.
2. Retarget revision generation, links, owners and generated consumers.
3. Verify all scopes, drift, navigation and private material exclusion.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved the only generated revision page, retained a staff link at the old example heading and pinned the historical baseline to its original commit. All weekly content matched after normalizing link paths and table padding. Verified 433 student links, inbound links, both renderer drift checks, ESLint, Prettier and whitespace. After plan index regeneration, 29 focused tests and two subtests passed, including quiz privacy and navigation. The full unrelated suite was not run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published quiz format, cumulative scope and a revealable public example. Regenerated revision and the plan index, updated entry points and tested all eleven weeks, session 4 navigation and private quiz exclusion. No outstanding migration issues.
<!-- SECTION:FINAL_SUMMARY:END -->
