---
id: TASK-152
title: Link weekly plans to private quiz specifications
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T00:30:30Z'
updated_date: '2026-12-23T00:33:15Z'
labels: []
dependencies: []
ordinal: 109000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need a private place to author quizzes and identify the competency and level each checks.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Plans identify quizzes by administration week
- [x] #2 Private Markdown and Nickel pairs specify checks and levels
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
Use existing private assessment checkout. Render draft quiz coverage from Nickel and validate weekly plan IDs independently.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the private instructor submodule so public plans can reference IDs without importing assessment content. All 30 plan tests, private specification validation and scope, competency, tools, briefs and readiness drift checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Linked weeks 2–10 to nine private quiz specifications. Coverage is provisional. Question papers and marking keys remain separate authoring work.
<!-- SECTION:FINAL_SUMMARY:END -->
