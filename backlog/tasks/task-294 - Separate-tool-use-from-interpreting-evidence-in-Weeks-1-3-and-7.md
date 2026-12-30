---
id: TASK-294
title: Separate tool use from interpreting evidence in Weeks 1, 3 and 7
status: To Do
assignee: []
created_date: '2026-12-29T22:28:13Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-293
references:
  - labs/lab-01/lab/exercises/exercise-01/README.md
  - labs/lab-03
  - labs/lab-07/lab/exercises/exercise-02/exercise.ncl
  - lectures/lecture-07/session.ncl
  - design/helpers/tests/test_tool_claims.py
  - design/curriculum/tools.md
documentation:
  - doc-23
ordinal: 171000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A supplied shell command, a live query and an explanation of saved results call for different performances. The Week 7 comparison level currently claims a lookup even for saved rows. Use the lectures, lab work and their checks in these weeks to establish how authors can express the differences without a tool list on an operation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Week 1 separates executing a supplied command and recognizing shell errors from reading Docker Client and Server results. The conditional docker version step remains conditional. No diagnosis or universal Docker installation requirement is inferred.
- [ ] #2 Week 3 distinguishes operating Docker Compose and inspecting live mounts from reasoning over recorded IDs, timestamps and paths. Week 7 distinguishes pgAdmin and psql procedures from comparing supplied rows. Saved rows yield no query-client credit and pgAdmin gives no psql credit.
- [ ] #3 All affected teaching and solution operations in these weeks omit tools and reference competencies only by exact level. New or revised indicators describe distinct performances and evidence across levels. Concept and principle targets, guidance, sources and timing remain accurate.
- [ ] #4 The derived report can trace each new claim to its operation, relationship and level. Tests exercise the three cases, including one operation involving two performances, and distinguish tool-free evidence from missing work. Record changes to earlier mappings and any preparation or assessment gaps.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
