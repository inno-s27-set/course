---
id: doc-8
title: Sources of truth for Nickel outcomes, plans, lectures and labs
created_date: '2026-12-24T20:38:44Z'
labels:
  - curriculum
  - nickel
---
## Scope

TASK-179 builds on doc-6 and TASK-161. An instructor changing a success criterion should be able to edit it once and see every exercise that uses the same wording update. This document describes the intended reuse. The current registry supplies qualified outcome IDs, and some exercises still copy the text.

## Where to edit each fact

| Source of truth | What it owns |
| --- | --- |
| `design/plans/plan/PLAN-NN/outcomes.ncl` | Outcome key, local ID, action, criterion, level, rationale, prerequisites, items, targets and limits |
| `lectures/lecture-NN/session.ncl` and its materials | Lecture focus, timing, demonstrations, activity sequence and prompts |
| `labs/lab-NN/lab/lab.ncl` | Environment, stack, shared software requirements, total and routine minutes, exercise order |
| Each `exercise.ncl` | Exercise budget, prerequisites, tasks, supplied resources, support, expected results, capabilities and exercise-specific evidence |
| `plan.ncl` | Weekly narrative, sequencing across weeks, links to sessions, assessment choices and limits on what a check establishes |

Instructors work with the private labs checkout pinned by the course. Weekly plans may import private definitions directly. Students can read generated materials independently. Keep instructor evidence and notes out of student releases.

## How references work

Today each detailed plan imports its outcome definitions as an array. The generated registry maps a stable name such as `r.outcomes.plan_07.trace_vote` to `PLAN-07/OUT-01`. The local ID in the outcome record is `OUT-01`.

Give plans, lectures and exercises access to full outcome records by key. Use the record when a consumer needs text and the qualified ID when exporting a link. Keep the definitions independent of the assembled plan so an exercise can read them without importing the plan that schedules it.

## First reuse cases

| Exercise | Field | Shared outcome content |
| --- | --- | --- |
| 4.2 | Instructor Goal | `locate_failed_hop` action followed by criterion |
| 4.3 | Instructor Goal | `verify_publication` action followed by criterion |
| 7.2 | Instructor evidence | `trace_vote` criterion |
| 7.3 | Instructor evidence, in order | `explain_count` and `distinguish_faults` criteria |
| 7.4 | Instructor evidence, in order | `evaluate_candidates` and `vary_case` criteria |

These seven matches can preserve the current wording. Exercise 7.1 uses a shorter prompt. Keep it separately authored if the shorter wording serves the instructor.

## What weekly plans can reuse

Weeks 1–10 already import the lab schedule and lecture session. The lab schedule lists exercise IDs. `design/helpers/plans.py` resolves the exercise records and assembles the weekly view. Week 11 has its own defense schedule.

Review Plans 03, 04 and 07 for repeated facts. Use the environment, stack and supplied resources for materials, activity support for help, and exercise capabilities for matching software needs. Keep weekly instructions that coordinate multiple activities. A shared fact should change everywhere it is used. A distinct assessment judgment should survive a change to the exercise.

> **Example — Week 7.** The filter demonstration checks a student’s use of psql. Its checkpoint is the later page activity, which uses a browser and VS Code. Keep the assessed tool explicit. The checkpoint tells the instructor when to ask for evidence.

## How to verify reuse

Change one criterion in a test fixture and confirm that every linked goal or evidence entry changes while its qualified ID remains stable. Check that unknown keys and references to the wrong plan fail validation. Compare rendered wording for all seven matches, validate all 11 plans with the pinned labs checkout and run drift checks for affected reports and student pages.
