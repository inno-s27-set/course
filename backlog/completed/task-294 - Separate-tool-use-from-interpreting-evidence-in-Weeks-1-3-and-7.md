---
id: TASK-294
title: Separate tool use from interpreting evidence in Weeks 1, 3 and 7
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T22:28:13Z'
updated_date: '2026-12-30T08:17:31Z'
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
modified_files:
  - design/competencies/cmp/inspect-stored-state.md
  - design/competencies/cmp/inspect-stored-state.ncl
  - design/competencies/cmp/recover-service.md
  - design/competencies/cmp/recover-service.ncl
  - design/competencies/cmp/run-known-revision.md
  - design/competencies/cmp/run-known-revision.ncl
  - design/competencies/cmp/trace-behavior.md
  - design/competencies/cmp/trace-behavior.ncl
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/expectations.md
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_progression.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tool_claims.py
  - design/helpers/tests/test_tools.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/operations.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-01/brief.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/plan/PLAN-11/README.md
  - design/plans/review.md
  - design/registry-ids.ncl
  - design/revision.md
  - labs/lab-01/lab/exercises/exercise-01/TA.md
  - labs/lab-01/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-01/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-01/lab/exercises/exercise-03/exercise.ncl
  - labs/lab-03/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-03/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-03/lab/exercises/exercise-03/TA.md
  - labs/lab-03/lab/exercises/exercise-03/exercise.ncl
  - labs/lab-03/lab/exercises/exercise-04/exercise.ncl
  - labs/lab-07/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-07/lab/exercises/exercise-02/TA.md
  - labs/lab-07/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-07/lab/exercises/exercise-03/exercise.ncl
  - labs/lab-07/lab/exercises/exercise-04/exercise.ncl
  - lectures/lecture-01/session.ncl
  - lectures/lecture-03/session.ncl
  - lectures/lecture-07/session.ncl
ordinal: 171000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A supplied shell command, a live query and an explanation of saved results call for different performances. The Week 7 comparison level currently claims a lookup even for saved rows. Use the lectures, lab work and their checks in these weeks to establish how authors can express the differences without a tool list on an operation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Week 1 separates executing a supplied command and recognizing shell errors from reading Docker Client and Server results. The conditional docker version step remains conditional. No diagnosis or universal Docker installation requirement is inferred.
- [x] #2 Week 3 distinguishes operating Docker Compose and inspecting live mounts from reasoning over recorded IDs, timestamps and paths. Week 7 distinguishes pgAdmin and psql procedures from comparing supplied rows. Saved rows yield no query-client credit and pgAdmin gives no psql credit.
- [x] #3 All affected teaching and solution operations in these weeks omit tools and reference competencies only by exact level. New or revised indicators describe distinct performances and evidence across levels. Concept and principle targets, guidance, sources and timing remain accurate.
- [x] #4 The derived report can trace each new claim to its operation, relationship and level. Tests exercise the three cases, including one operation involving two performances, and distinguish tool-free evidence from missing work. Record changes to earlier mappings and any preparation or assessment gaps.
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
1. Compare teaching and solution operations with the instructions and existing level evidence in Weeks 1, 3 and 7.
2. Separate shell and Docker observations, live service procedures and recorded evidence, and each query client and row comparison. Remove legacy selections and unsupported broad targets in these weeks.
3. Trace explicit tool-free levels through the transitional report, test the live mappings, regenerate reviews and record preparation and assessment gaps.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared with course revision d832ed7 and its tools.md.

Week 1. Checkout practises command execution, activation and runtime verification. The conditional docker-version step requires the shell level and practises reading Client and Server output only if available. A lookup error ends the shell attempt. The runtime check is practice only. Git diff review no longer implies Git operation, and the exercise does not elicit both before/after diffs needed for the full patch level. GitHub setup stays in the guide.

Week 3. Direct Compose practice moves to restart-hung-app and run-unavailable-control. The ./poll helper performs database changes. Four live inspections require reading Docker fields, while diagrams, recorded IDs, start times and paths need no client. The recovery sample checks retry and continuity, not Compose or curl. The mount sample can use supplied readings, so live collection remains unverified. The deploy helper does not establish an independent CI-to-build comparison.

Week 7. Filter, join, rerun and grouping demonstrate pgAdmin. The first independent psql adaptation precedes guided psql practice. A repeat practises prepared execution plus comparison using chosen keys. The saved comparison assesses only Basic reasoning. Neither client has individual execution evidence here. Setup, request capture and supplied replays do not by themselves warrant editor, browser or interpreter credit. Fixture and response-label checks leave full startup, reset and write tracing open.

Retained legacy inventories and binding validation outside this migration. No private quiz changes. The tool report traces the new levels by operation, relationship and guidance. Practice checks stay separate from individual samples. New proficiency expectations remain pending for TASK-221 and preparation review belongs to TASK-192.

Validated 11 plans and compared 14 teaching sources against the prior pins for unchanged concepts, principles, timing, guidance and roles plus the conditional step. All 489 tests passed across grouped runs and targeted reruns. All 15 renderer drift checks, wiki build check, ten lab guides and fixture checks passed. No required checks skipped. The three lecture tests caught a legacy summary dependency, now resolved from the pgAdmin level.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Separated shell execution, conditional Docker interpretation, Compose control, live inspection, recorded comparisons and distinct query clients. Updated exact teaching and solution levels, author guidance and generated reviews. Saved evidence earns no query-client credit. All 489 tests passed across grouped runs and reruns. Preparation and proficiency gaps remain with TASK-192 and TASK-221. Legacy inventory support remains for the rest of the migration.
<!-- SECTION:FINAL_SUMMARY:END -->
