---
id: doc-5
title: How course plans, exercises and lab implementations fit together
created_date: '2026-12-22T16:31:52Z'
labels:
  - curriculum
---
## Why the exercise is the unit of design

This is the target model for TASK-131 through TASK-135. The current files still follow the weekly software model described in doc-3.

In Lab 07, tracing a changed vote requires a running application and access to stored choices. Comparing two tally repairs needs only controlled inputs and a way to run both candidates. A weekly list of software features obscures which exercise actually needs the database. It can also suggest that a working application proves the repair exercise is ready.

## Where to make a change

| If you change… | Edit… |
| --- | --- |
| Which exercises run, in what order and for how long | The weekly plan, which schedules EX references and owns lecture and standalone activities |
| What a learner must decide, practise or demonstrate | The course EX record, which groups activities with local IDs, prerequisites, estimated durations, support and expected evidence |
| What the software must let the learner do or observe | The required capabilities in that EX, expressed as checkable statements |
| How to reproduce the scenario | The linked exercise directory in the pinned lab, including instructions, software version, setup, fixtures, patches, checks and reset |
| What earns credit | The assessment criteria, referencing the relevant exercise and local activity where useful |

An EX belongs to one lab. Keep its identity stable through a rename. A draft may describe an intended exercise before a build exists. Mark that gap explicitly. Once implemented, the EX points to its actual directory. Another lab may practise the same operation or competency through its own EX. Keep those shared concepts and the underlying problem reusable.

An exercise owns its software version. Two exercises may share a baseline and setup instructions. A baseline plus a patch or a local replay can identify the version without a separate repository or weekly SV record. One exercise can expose several states, such as a fault and two candidate repairs.

## Worked example from Lab 07

For “Compare two repairs”, both candidates give 1/1 when Ana changes her vote. One candidate always splits a pair evenly.

- **EX capability** — The learner can run either candidate on the same chosen pair of current votes and observe both counts independently.
- **Local activities** — Predict the result, choose a case that distinguishes the candidates, then defend a verdict for each using observed counts.
- **Evidence** — For example, two A votes require 2/0. A candidate returning 1/1 fails the rule despite passing the original case. Let the learner choose the case when assessing that decision.
- **Lab implementation** — The current third exercise supplies isolated inputs and runnable examples. A live database, deployment and request logs are unnecessary for this comparison.

Repeat a capability in another EX when it matters there. Local wording can specify different guarantees or intentionally faulty behavior. Consider extracting a shared definition only if several exercises need the same guarantee and a concrete maintenance or review problem justifies the coupling.

## What the pilot must resolve

EX-012 describes successive repairs to filtering and counting. The current third exercise compares two tally candidates. A shared 1/1 result does not establish that learners practised deployment, request correlation or diagnosis of a missing filter. Map EX-006, EX-007 and EX-012 by decisions and evidence before assigning IDs. Record gaps and decide which belong in the lab and which remain proposals. Use doc-4 when judging what visible repairs allow students to demonstrate.

Keep lecture fixtures with demonstrations and grading scenarios with assessment or checker materials. Preserve useful observations, reset checks and unresolved timing questions from SV-007. Distinguish a stated requirement, an available implementation and a successful rehearsal against a particular revision. A course-only clone can check the plan structure while reporting private links as unchecked.

## Migration order

1. TASK-132 defines the interface and authoring example.
2. TASK-133 lets existing and migrated plans coexist while checking generated reports.
3. TASK-131 tests the model against Lab 07 and updates the rehearsal scope for TASK-116.
4. TASK-134 carries the lessons into the other weeks, proposals and author guidance.
5. TASK-135 removes the old catalogs and readers after checking that evidence and references survived.
