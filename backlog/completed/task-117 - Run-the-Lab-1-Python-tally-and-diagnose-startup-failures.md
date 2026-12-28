---
id: TASK-117
title: Run the Lab 1 Python tally and diagnose startup failures
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:36:50Z'
updated_date: '2026-12-27T21:55:56Z'
labels:
  - curriculum
dependencies:
  - TASK-115
references:
  - design/plans/plan/PLAN-01/plan.ncl
  - labs/lab-01/lab/lab.ncl
documentation:
  - doc-3
  - doc-16
modified_files:
  - design/competencies/cmp/run-known-revision.md
  - design/competencies/cmp/run-known-revision.ncl
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.ncl
  - design/curriculum/expectations.md
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tally.py
  - design/labs/README.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-01/brief.md
  - design/plans/plan/PLAN-01/plan.ncl
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/review.md
  - design/registry-ids.ncl
  - design/registry.ncl
  - design/revision.md
  - wiki/README.md
  - wiki/devshell.ncl
  - wiki/python.md
  - wiki/python.ncl
  - wiki/registry.ncl
  - wiki/shell.md
  - wiki/shell.ncl
  - labs/lab-01/README.md
  - labs/lab-01/flake.lock
  - labs/lab-01/flake.nix
  - labs/lab-01/lab/exercises/exercise-01/README.md
  - labs/lab-01/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-01/lab/exercises/exercise-02/README.md
  - labs/lab-01/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-01/lab/exercises/exercise-03/README.md
  - labs/lab-01/lab/exercises/exercise-03/change.patch
  - labs/lab-01/lab/exercises/exercise-03/exercise.ncl
  - labs/lab-01/lab/lab.ncl
  - labs/lab-01/tally.py
  - lectures/lecture-01/session.ncl
ordinal: 78000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A working partner machine can hide individual setup failures. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Start from a fresh checkout and identify the active shell, interpreter and tally command.
- [x] #2 Compare a working tally with a changed vote and record what each student runs locally.
- [x] #3 Separate setup time and recovery from Python practice.
- [x] #4 The Week 1 plan, scheduled exercises, instructor brief and generated reviews reconcile time, decisions, tools, support, evidence and software needs with explicit unresolved gaps.
- [x] #5 Worked commands let a beginner distinguish startup errors from wrong tally output using stdout, stderr and exit status.
- [x] #6 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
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
1. Keep the 90/180 minute schedules and map guided lecture, local setup and recovery, Python tracing and repeat checks to evidence.
2. Supply a locked standalone lab, worked commands and a reversible regression with student instructions and instructor checks.
3. Rehearse in a fresh staged checkout, regenerate reviews and run design validation. Record gaps separately from observed results.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Preserved the 110/25/45 minute allocation, separating 65 minutes of setup and 45 of recovery from tracing and diagnosis. Used a local staged diff to avoid requiring publication. This is a single regression with no repair comparison. Added standard streams, exit status, dictionary and an interpret-run indicator, and reused existing shell and latest-update terms. In a staged fresh Linux clone, Bash 5.3 and pinned Python 3.13.18 returned A then B, missing.py gave only stderr and status 2, the supplied change left A with status 0, and reversal restored B with clean Git status. Lab 8f92c49 and lecture 511c270 are local commits.

The preparation report exposed gaps in current state versus history, tracing, checkout verification and staged review. Modelled these in lecture 70b202d. All 11 plans, wiki, renderer drift checks and lab README checks passed. Pytest passed 358 tests and 468 subtests initially. Five stale expectations were updated and passed on rerun, plus the new release regression test. Task diff whitespace checks pass. The unrelated pre-existing backlog/TODO.md line 153 still fails the repository-wide check. No live GitHub fork, student platform rollout or timed classroom rehearsal was performed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Lab 1 now ships a locked Python tally, startup control, reversible regression and individual practice checks. Week 1 maps the 90/180 minute schedule, tool practice, concepts and diagnostic evidence. A fresh Linux release clone reproduced the expected streams, statuses and clean reset. Instructor review, cross-platform support and timed rehearsal remain unverified. No grading change or publication.
<!-- SECTION:FINAL_SUMMARY:END -->
