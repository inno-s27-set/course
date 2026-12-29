---
id: doc-21
title: What belongs in a lab specification
created_date: '2026-12-29T11:27:43Z'
labels:
  - labs
  - nickel
---
## What belongs in a lab

Keep the student introduction, session budget and ordered exercise imports in `lab/lab.ncl`. Authors can also supply lab-specific setup, evidence guidance, closing instructions and an exception to the shared routine. Preserve those instructions where students and TAs use them. This refines doc-6, doc-8 and doc-20 for Labs 01–10 and replaces the staff provisioning guidance in doc-17 and doc-18.

## Lab 03 example

The loader derives `LAB-03` from `lab-03` before the contract scopes exercise, activity, operation and checkpoint IDs. Both root pages use the heading **Lab 03**. A short intro gives students a situation and a question to investigate. The exercise links already describe the sequence.

```nickel
let Lab = import "../../../design/labs/lab.ncl" in
{
  intro = m%"
    Ada has already voted in a lecture poll when another save request times out.
    How can you tell whether her vote is still there?

    A service can respond again even when the data you expect is missing.
    What evidence would convince you that a vote will survive a container replacement?
  "%,
  minutes = 180,
  exercises = {
    EX-01 = import "exercises/exercise-01/exercise.ncl",
    EX-02 = import "exercises/exercise-02/exercise.ncl",
    EX-03 = import "exercises/exercise-03/exercise.ncl",
    EX-04 = import "exercises/exercise-04/exercise.ncl",
  },
} | Lab
```

Use the example as an authoring target. Keep each exercise independently reproducible. Avoid revealing the fault or repair in the intro. Preserve draft warnings, TA-only guidance and public release boundaries.

## Tools and software

Remove `staff-tools` and its reporting, validation and readiness checks. Staff provisioning is outside the curriculum metrics. Retain operation-level targeted and supporting tools and the distinction between practice and assessment.

Drop `stack`, `environment` and `software-requirements` from the lab contract. Compute tool use from declared operations. Missing operations in a draft leave coverage unknown. Lab 03 runs PostgreSQL even though its activity operations never ask students to use PostgreSQL directly. Keep deployment facts in application configuration, setup and exercise starting conditions. Preserve the actual pilot environment and enough context to judge whether a run applies to the current lab. Move unresolved implementation work to Backlog and keep private notes out of student pages.

## Time estimates and student trials

Keep the 180-minute session budget independent of exercise estimates. Define the shared routine once. Current estimates are 15 minutes for the quiz, 20 for fork and setup, 25 for peer review and 20 for recovery and debrief. Labs 02–09 include it by default. Labs 01 and 10 opt out with `routine = false`. Check that exercise estimates plus applicable routine time equal the budget.

Use stable exercise IDs and named routine activities to compare estimates with observed minutes for the same revision. Keep observations separate from estimates, identify incomplete attempts and record help or delays that affect interpretation. TASK-93 covers student trials. These schema changes can be verified with sample observations before trials take place.
