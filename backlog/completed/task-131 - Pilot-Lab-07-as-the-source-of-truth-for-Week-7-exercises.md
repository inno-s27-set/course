---
id: TASK-131
title: Pilot Lab 07 as the source of truth for Week 7 exercises
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T15:52:53Z'
updated_date: '2026-12-22T16:53:14Z'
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
modified_files:
  - >-
    backlog/tasks/task-116 -
    Rehearse-the-Week-7-brief-against-a-pinned-private-build.md
  - design/assessment/assessment.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.toml
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/curriculum/weeks.md
  - design/delivery/lab-lifecycle.md
  - design/exercises/README.md
  - design/exercises/ex/EX-006.md
  - design/exercises/ex/EX-007.md
  - design/exercises/ex/EX-012.md
  - design/exercises/ex/EX-013.md
  - design/exercises/ex/EX-014.md
  - design/exercises/week-7.md
  - design/helpers/README.md
  - design/helpers/review.template.html
  - design/helpers/test_briefs.py
  - design/helpers/test_competencies.py
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/model.md
  - design/operations/op/OP-004.md
  - design/plans/README.md
  - design/plans/plan/PLAN-007/README.md
  - design/plans/plan/PLAN-007/brief.md
  - design/plans/plan/PLAN-007/plan.toml
  - design/plans/review.md
  - design/problems/prob/PROB-003.md
  - design/software-variants/README.md
  - design/software-variants/briefs/SV-007.md
  - design/tools/tool/TOOL-028.md
  - design/topics/database.md
  - design/topics/testing.md
  - labs/README.md
  - labs/lab-07
ordinal: 92000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Exercise instructions depend on the lab revision, fixtures and environment. EX-012 describes sequential repairs from a fresh seed, while Lab 07 asks students to distinguish two candidates with independent inputs. Pilot ownership in Week 7 before changing the wider catalog.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab 07 calls each unit of practice an exercise and reserves task for an action within it.
- [x] #2 Each of the three lab exercises owns its instructions, starting state, environment references, checks and expected evidence without duplicating procedures in course records.
- [x] #3 Exercise references and generated plans validate in a course clone without the private lab checkout, and links resolve with the pinned lab present.
- [x] #4 The pilot documents how to handle proposed exercises and existing EX identifiers, including EX-006, EX-007 and EX-012, before any wider migration.
- [x] #5 PLAN-007 schedules EX records with time budgets. Each links one Lab 07 directory and owns the local activities, outcomes, operations, evidence and required capabilities. Each directory identifies its reproducible software version.
- [x] #6 Week 7 no longer depends on SV-007 or CAP IDs. Account for lecture and grading scenarios separately. Reconcile the sequential repair scenario with the actual replays, recording any missing practice and updating TASK-116 rehearsal expectations without claiming a rehearsal.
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
1. Give each Lab 07 exercise its own directory with version, setup, reset and evidence. Check links and local replays.
2. Map exercise IDs by decisions and evidence, schedule the pilot and preserve missing practice, lecture and grading scenarios separately. Revise TASK-116.
3. Regenerate reviews and test with and without a private checkout. Record limitations and handoff.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Lab 07 pin 82daadd owns the working trace and both local replays. Retained EX-006 and absorbed EX-007 into its page check. Kept sequential deployment EX-012 unscheduled. EX-013 and EX-014 distinguish replay evidence from a deployed change. Preserved the 45 + 55 minute investigations and checkpoint times, with no debugger or deployment coverage. TASK-116 remains open for measured timing, reset and support.

All 74 tests and five renderer checks passed with the pin and in a course-only checkout. All three directories verified at the pin and reported unchecked without private files. Local link and whitespace checks passed. Both replay scripts compiled and the isolated candidate comparison ran. No live database walkthrough, grading run or timed rehearsal was performed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Scheduled three lab-owned exercises and aligned the instructor brief, assessment guidance and reviews with their actual evidence. Regression and drift checks pass with and without the private checkout. Lecture and grading requirements remain separate. A timed rehearsal and the submitted build and checker remain outstanding.
<!-- SECTION:FINAL_SUMMARY:END -->
