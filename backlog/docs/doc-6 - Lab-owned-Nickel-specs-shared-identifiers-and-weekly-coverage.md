---
id: doc-6
title: Lab-owned Nickel specs, shared identifiers and weekly coverage
created_date: '2026-12-22T21:49:38Z'
updated_date: '2026-12-24T14:23:48Z'
labels:
  - curriculum
  - nickel
---
## Why change the model in doc-5?

Today a change to the third exercise in Lab 07 can touch the course record EX-014, the schedule in PLAN-007 and instructions in a separate Git repository. A reader of the pinned lab cannot tell which exercise requirements accompanied the software. Keep the specification, fixtures and generated student instructions together at the same revision. This is the target for migration. Existing files still follow doc-5.

## Where authors make changes

| Question | Authoritative source |
| --- | --- |
| What should students achieve this week and how will we check it? | Weekly plan with prerequisites, outcome alignment, checks and references to the lecture and lab |
| What does the lecture introduce or ask students to do? | Lecture Nickel material with its own sequence, timing, prompts and slide coverage |
| What runs in the lab and in what order? | Lab repository lab/lab.ncl with environment, budget, investigations, standalone activities and local exercise references |
| What must students know, do and show? | Each exercise.ncl beside its fixtures and scripts, with requirements, activities, support, timing estimates, capabilities and evidence |
| What do students read? | Generated exercise README.md committed beside the exercise. Publish only student fields and keep instructor material private. |
| What do shared terms mean? | Course catalogs and their generated Nickel registry |

Keep the distinction between an exercise estimate and the time a lab allocates. Preserve local outcome definitions and connect them to weekly checks without copying them. A weekly report should show the resolved schedule and where each claim came from.

## Identity and checkout

Use EX-03 inside LAB-07 and LAB-07/EX-03 elsewhere. A second lab can have its own EX-03. Keep IDs stable through title and schedule changes. A local activity can be addressed as LAB-07/EX-03/predict. Preserve proposal history separately from scheduled coverage.

Course concepts use wiki IDs. For example, r.concepts.composite_key resolves to CONCEPT/database/composite_key. A title edit should leave both references intact. Instructors evaluate Nickel in the course checkout with private labs at their pinned paths. Relative imports give lectures and labs access to the same registry and contracts. Reproducing a build requires the course revision and its lab pin. Students need neither the course checkout nor Nickel to read the instructions or run the application.

## One TOOL catalog for the application and the learner

Give stack components and student tools stable TOOL IDs in the same registry. The kind describes the technology. Its use in a particular lab comes from the reference.

- The lab’s `stack` lists FastAPI (framework) and PostgreSQL (DBMS).
- An exercise’s `requires` identifies knowledge students need, such as recognizing an HTTP route.
- An activity’s `operation_tools` links executing a read-only query to psql (CLI).

Stack membership alone establishes neither student tool use nor teaching coverage. If students later operate a stack component directly, reference the same TOOL ID in the activity. Revise the current direct-use criterion in design/tools/README.md accordingly.

## Worked example from LAB-07/EX-01

The student must match a vote request to its server event and handler. The backend registers POST /polls/{poll_id}/vote. Recognizing the method and route may be necessary to locate that function. FastAPI also manages application lifespan, which the prompt does not ask students to trace.

Review the actual decision students make. If distinguishing a route pattern from a concrete URL matters across cases, look for an existing concept or apply the catalog criteria before adding one. Record any required distinction on the exercise. Look for an earlier explanation or practice in Week 6 and cite its source if found. A planned Week 6 focus alone leaves coverage unverified.

## Reading the report

Compare required items with explicit teaching roles in scheduled lecture and lab activities, then show what each check actually samples. Preserve guidance, ordering and source IDs. Assuming a concept creates a prerequisite. It earns no teaching credit. Flag a first introduction after use separately from an incomplete mapping. An unavailable private lab leaves its coverage unknown.

## Pilot choices still open

Use Week 7 to decide how much derived information a course-only clone needs. A generated snapshot is one option if reports must work offline.
