---
id: TASK-131
title: Pilot Lab 07 as the source of truth for Week 7 exercises
status: To Do
assignee: []
created_date: '2026-12-22T15:52:53Z'
updated_date: '2026-12-22T16:31:59Z'
labels: []
dependencies:
  - TASK-133
references:
  - labs/lab-07/README.md
  - design/plans/plan/PLAN-007/plan.toml
  - design/exercises/README.md
  - labs/README.md
documentation:
  - doc-5
ordinal: 92000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Exercise instructions depend on the lab revision, fixtures and environment. EX-012 describes sequential repairs from a fresh seed, while Lab 07 asks students to distinguish two candidates with independent inputs. Pilot ownership in Week 7 before changing the wider catalog.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Lab 07 calls each unit of practice an exercise and reserves task for an action within it.
- [ ] #2 Each of the three lab exercises owns its instructions, starting state, environment references, checks and expected evidence without duplicating procedures in course records.
- [ ] #3 Exercise references and generated plans validate in a course clone without the private lab checkout, and links resolve with the pinned lab present.
- [ ] #4 The pilot documents how to handle proposed exercises and existing EX identifiers, including EX-006, EX-007 and EX-012, before any wider migration.
- [ ] #5 PLAN-007 schedules EX records with time budgets. Each links one Lab 07 directory and owns the local activities, outcomes, operations, evidence and required capabilities. Each directory identifies its reproducible software version.
- [ ] #6 Week 7 no longer depends on SV-007 or CAP IDs. Account for lecture and grading scenarios separately. Reconcile the sequential repair scenario with the actual replays, recording any missing practice and updating TASK-116 rehearsal expectations without claiming a rehearsal.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
