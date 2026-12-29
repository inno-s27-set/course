---
id: TASK-259
title: Explain Lab 3 vote persistence across container replacement
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T21:31:53Z'
updated_date: '2026-12-29T17:43:50Z'
labels:
  - curriculum
  - labs
dependencies: []
references:
  - labs/lab-03/lab/lab.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - labs/lab-03/lab/exercises/exercise-04/exercise.ncl
documentation:
  - doc-16
  - doc-3
modified_files:
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.ncl
  - design/curriculum/progression.md
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/delivery/verify-release.md
  - design/helpers/tests/plans/lecture_slides.json
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_readiness.py
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-07/README.md
  - design/plans/review.md
  - design/registry-ids.ncl
  - design/revision.md
  - labs
  - lectures
  - wiki/CONTRIBUTING.md
  - wiki/README.md
  - wiki/containers/storage.md
  - wiki/containers/storage.ncl
  - labs/lab-03/.dockerignore
  - labs/lab-03/Dockerfile
  - labs/lab-03/README.md
  - labs/lab-03/TA.md
  - labs/lab-03/app.py
  - labs/lab-03/check.sh
  - labs/lab-03/compose.yaml
  - labs/lab-03/init.sql
  - labs/lab-03/lab/exercises/exercise-01/README.md
  - labs/lab-03/lab/exercises/exercise-01/TA.md
  - labs/lab-03/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-03/lab/exercises/exercise-02/README.md
  - labs/lab-03/lab/exercises/exercise-02/TA.md
  - labs/lab-03/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-03/lab/exercises/exercise-03/README.md
  - labs/lab-03/lab/exercises/exercise-03/TA.md
  - labs/lab-03/lab/exercises/exercise-03/exercise.ncl
  - labs/lab-03/lab/exercises/exercise-04/README.md
  - labs/lab-03/lab/exercises/exercise-04/TA.md
  - labs/lab-03/lab/exercises/exercise-04/exercise.ncl
  - labs/lab-03/lab/lab.ncl
  - labs/lab-03/poll
  - labs/lab-03/repair.patch
  - lectures/lecture-03/session.ncl
ordinal: 154000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A vote can disappear after replacement even when a restart appears safe. Students need to isolate storage lifetime before operating the full stack.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Reproduce the loss and recovery of a keyed vote with disposable storage and a named volume. Preserve evidence before reset.
- [x] #2 The plan, exercises, software brief and generated reviews reflect the existing time budget and distinguish local from staging evidence.
- [x] #3 Students use a supplied comparison procedure to relate image, container logs and mounts to the observed result.
- [x] #4 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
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
1. Supply an isolated Compose snapshot with keyed reads, timeout and failure controls, mount patches, evidence capture and reset. 2. Connect the four exercises, plan and storage wiki to the procedure within 5/10/35/50 minutes. 3. Rehearse locally, document staging separately, regenerate reviews and run checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From TASK-285, implement the missing executable keyed lookup and define exit codes, a failure control and the replacement command. Rehearse container and mount checks as a student. Record platform, revision, observations and time separately for laptop and staging.

The lab owns the reversible repair, schema and unseeded fresh database. Explicit seeding prevents initialization from faking persistence. A single mount repair is tested with two source volumes, so there is no competing patch pair. The timeout and failed read use separate controls. New practice checkpoints carry no extra assessment or minutes. The lecture and wiki now explain how the live mount covers a write path.

Local Linux x86_64, Docker 28.2.2, Compose 2.36.2, labs be253075e574ca606bd0a5cc449e7941312bf83c. Automated run with cached images took 41 seconds including reset, not a student timing. Database 0d27793f retained Ada’s A after restart. With image 4b444e65387d unchanged and records at /backup, replacement returned absent (0). Stopping PostgreSQL produced HTTP 503 and lookup exit 2. Correcting the mount left poll 31 empty. Poll 32 returned B, absent, B with records, spare, records at /data. Reset removed both volumes. An independent local clone also passed the deploy sequence.

Staging VM and student laptop hardware were not assigned. No VM observations or timings are claimed. The staging instructions specify an independent clean checkout, same release and patch, live hash and mount checks and separate evidence. The original full pytest run was interrupted after exposing misplaced weekly software requirements. Moving those to the exercises fixed the failing test. The 36 targeted tests passed, including wiki, instructor brief, readiness, lecture and teaching links.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Implemented the four Lab 03 exercises and an isolated PostgreSQL comparison with explicit seeding, keyed lookup, failure controls, repair, recovery and reset. Added the mount concept and lecture mapping, retained the 100-minute exercise budget and regenerated the course reviews. Docker rehearsal, ShellCheck, 36 focused tests, all 11 plan validations, guide and renderer drift checks passed. A live staging run, student timing and an uninterrupted full suite remain unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
