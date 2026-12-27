---
id: TASK-237
title: Enforce one end-of-exercise checkpoint and derive exercise check IDs in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T21:05:06Z'
updated_date: '2026-12-26T21:24:18Z'
labels: []
dependencies: []
references:
  - design/contracts.ncl
  - design/labs/exercise.ncl
  - design/assessment/assessment.md
  - design/helpers/plans.py
modified_files:
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.ncl
  - design/curriculum/coverage.ncl
  - design/curriculum/prerequisites.md
  - design/curriculum/reviews/PLAN-03.ncl
  - design/curriculum/reviews/PLAN-04.ncl
  - design/curriculum/reviews/PLAN-07.ncl
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/check-levels.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_lab_readmes.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/review.template.html
  - design/helpers/simulate_workload.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_prerequisites.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tools.py
  - design/helpers/tests/test_workload.py
  - design/labs/README.md
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/labs/lifecycle.md
  - design/model.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/brief.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-06/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/brief.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/review.md
  - design/studies/ta-workload/README.md
  - labs
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-236 changed the assessment policy. The current contracts still allow an exercise to omit checks and let each check point to a different activity. Reports can therefore disagree about when a student is ready for a TA visit. Make exercise ownership and ordering authoritative. Keep the two required visits and the existing grading rules.

## Implementation plan

1. Inventory the authored records and fixtures. At planning time 8 of 38 exercise files define checks. The other 30 are drafts. Trace one example through standalone Nickel export, scheduled lab loading, weekly plan expansion and the rendered student and instructor views. Review TASK-228 for ordering conventions and TASK-235 for indicator links.

2. Define a reusable checkpoint contract in design/contracts.ncl and apply it in design/labs/exercise.ncl and draft.ncl. Use a single checkpoint record with check-order and check-by-id, reusing the ordered definitions helper to export nonempty checks. Require a student-facing prompt and preserve outcomes, evidence, limits, assesses, guidance, items, tested tools and software requirements where applicable. Reject legacy exercise-level checks, per-check activity pointers, eligibility flags and authored qualified IDs. Keep shared fields reusable by lab submissions and weekly quizzes without giving them checkpoints.

3. Derive identity from the scheduled lab, exercise and local kebab-case key. For example, recovery-demo in LAB-03 EX-02 becomes CHECK@LAB-03//EX-02//recovery-demo. Keep the key local in standalone sources. Resolve it once when the owner is known, following the existing exercise and activity ID helpers. Use the exercise reference for the checkpoint itself. Update design/helpers/labs.py and plans.py, including validation, aggregation and diagnostics. Remove the plan-wide test for any one checkpoint. Preserve exercise order, then check order, followed by submission checks and quiz prompts.

4. Migrate labs and test fixtures together. Review Lab 07 baseline-check, replay-demo and claim, which currently lack activity pointers. Make each retained question available to TAs. Move purely procedural guidance into activities. Preserve meaningful evidence and avoid exposing instructor answers. For unfinished drafts that lack questions, explicitly report an incomplete checkpoint and block promotion until complete. Never generate a placeholder question or count a missing check as coverage. Update lab pins through the repository workflow where required.

5. Migrate references in design/curriculum/competencies.ncl, reviews and other consumers to avoid collisions across exercises. Update course_coverage.py, prerequisites, tools, competency and scope renderers, student README generation and simulate_workload.py. Evaluate preparation after the exercise’s final operation, before the next exercise. Group all questions at one point in time. More questions must not create more visits, scheduled minutes or automatic evidence of attainment.

6. Update design/model.md, authoring guidance and examples. Test standalone and scheduled validation, the Lab 07 multi-question case, reorder stability, duplicate keys across owners, missing and malformed records, draft promotion, timing, visibility and unaffected submission and quiz checks. Run the lab validators, uv run pytest, affected renderers and their --check modes, including student README drift checks. Review generated diffs and record results.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each complete exercise requires exactly one end checkpoint with one or more ordered questions. Unfinished drafts with missing questions are visibly incomplete and cannot pass as complete.
- [x] #2 Contracts reject empty checkpoints, invalid or inconsistent keys and order, legacy activity pointers and eligibility flags. Every published question can be asked by a TA.
- [x] #3 Scheduled check IDs follow CHECK@LAB-NN//EX-NN//<key>, survive reordering and distinguish identical local keys in different exercises. No independent checkpoint ID is required.
- [x] #4 Existing exercise checks, fixtures, coverage mappings and references resolve under the new contract. Submission checks and weekly quizzes retain their scope and behavior.
- [x] #5 Student and instructor outputs show the same ordered prompts once at exercise end. Instructor-only evidence and hints stay private.
- [x] #6 Reports and workload calculations use the exercise boundary, preserve prior-practice timing and count a multi-question checkpoint as one opportunity. Required visit counts stay unchanged.
- [x] #7 Positive and negative contract tests, plan and lab tests and generated-output checks pass. Authoring documentation describes the new format and draft handling.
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
Use the existing six-step plan. Derive ordered questions in Nickel, index them by scheduled owner and share exercise-end timing across reports. Verify all 38 student pages and update the private labs pin.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated nine questions in eight exercises. Lab 07 keeps baseline, replay and claim as askable prompts and preserves the evidence classifications. The other 30 drafts show incomplete checkpoints without generating coverage. Nickel supplies scheduled IDs, and the plan adds the owner for timing. The local labs commit 6e793d3 is staged as the course pin. All 11 plans validated. Fixed a stale replay anchor found by the HTML link test and updated release and readiness expectations.

The placement rule in the assessment guide also calls for a Check your understanding heading and suggested TA hints. Added those in labs 030b7dc, which supersedes the initial pin. Verified all 38 pages against the scheduled prompts and guides. No private hints, evidence or limits appeared on student pages. Workload first and last opportunities for Week 7 are minutes 45 and 135, including the two-question final checkpoint. All 242 tests, 11 weekly plans, ten lab validators and the fixture, student README checks, design renderer checks, quiz and wiki checks passed. No required checks skipped. The simulator reports exclusions for weeks without a shared routine or timed checkpoints.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Nickel now requires one ordered checkpoint for each complete exercise and derives question IDs from the schedule. Reports use exercise completion for timing while submissions, quizzes and the two required visits retain their rules. All 242 tests and drift checks passed. Thirty drafts still need authored questions. Publish the private labs commits through 030b7dc before sharing the course pin.
<!-- SECTION:FINAL_SUMMARY:END -->
