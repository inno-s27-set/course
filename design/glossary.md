# SET design glossary

Use this page for the meanings of terms in the course design.
The [course design model](model.md) explains how the concepts fit together.
Add a term here whenever readers need a shared meaning, even if it has no place in the diagram.

## Activity

A unit of work that addresses one or more [learning outcomes](#learning-outcome) when scheduled.
An activity can cover one step of an [exercise](#exercise) or stand alone.
The exercise records estimated minutes, prompts, support and student choices for its activities.
The plan records these for lecture and standalone work.
Start a new activity when the decision, level of help, working state or evidence expected from students changes.
See [teaching coverage](model.md#reading-teaching-coverage).
See [how teaching and assessment connect](model.md#how-teaching-and-assessment-connect).

> **Example.**
> An instructor models a command in a stand-alone activity.

## Capability

Something the application or lab environment must let students do or observe.
An [operation](#operation) describes the student's action.
Each exercise states its own requirements so reviewers can check them against its implementation.

> **Example — Lecture Polls.**
> A vote records a voter’s choice for a poll.
> Students must be able to look up that same record after a restart.

## Check

A question, demonstration or test used to gather [evidence](#evidence) about an outcome.
See [what a check can establish](model.md#how-teaching-and-assessment-connect).

## Competency

An ability to choose what to do in a changed case, carry it out and explain the decision independently under the stated conditions.
See [what students practise](model.md#what-students-practise).

## Concept

Something students need to recognize or distinguish.
See the [concept records](concepts/README.md).

> **Example.**
> Students distinguish a named volume from a container’s writable layer.

## Constraint

A [course requirement or limit](constraints/README.md) that affects how authors design an exercise or scope a [software variant](#software-variant).

> **Example.**
> The memory available on the staging server limits which services can run together.

## Criterion

A standard for judging an observation or result.
See [how teaching and assessment connect](model.md#how-teaching-and-assessment-connect).

> **Example — Lecture Polls.**
> The tally must count only the latest vote from each voter.

## Evidence

An observation, result or explanation that helps someone judge a specific claim about the system or a student's performance.
See the [worked example](model.md#worked-example).

## Exercise

A [student task for one lab](exercises/README.md#adding-records) with a starting situation, goal, decisions, observable result and variations.
The exercise describes the choices the task poses and which ones the instructor supplies.
The plan schedules it with a time budget.
Students may need several [activities](#activity) to complete it.

> **Example.**
> Diagnosing why a saved record disappears after container replacement and verifying the repair form [one persistence exercise](exercises/README.md#review-a-persistence-gap).

## Guided practice

Practice in which instructions or another person supply some of the decisions the student is learning to make.
See the [worked example](model.md#worked-example).

## Independent work

Work in which the student chooses what to inspect, predicts the result and explains the evidence using the [permitted support](delivery/independent-work.md).

## Learning outcome

A statement of what a student should be able to do in a particular learning context and how well they should do it.
See [how teaching and assessment connect](model.md#how-teaching-and-assessment-connect).

## Pain point

A [pain point](pain-points/README.md) (`PP-NNN`) records a difficulty experienced during a course iteration and its consequences.
A [problem](#problem) gives students an engineering situation to investigate.

## Operation

A reusable action with a result the student can show.
See [what students practise](model.md#what-students-practise).

> **Example.**
> Run a query and display the rows it returns.

## Prerequisite

Knowledge or a skill students need before starting an exercise.
Distinguish items the exercise assumes from those students [develop through practice](model.md#reading-teaching-coverage).

## Principle

A relationship students use to explain or predict what happens under stated conditions.
See the [principle records](principles/README.md).

## Problem

An engineering situation that gives students a reason to investigate or change something.
A [problem record](problems/README.md) describes the symptoms, expected behavior and consequences.
It can motivate several [exercises](#exercise) and anchor several [plans](#problem-plan).

## Problem plan

The teaching record for a [problem](#problem), including time, tasks and expected performance.
The number in the [plan ID](plans/README.md) gives the teaching week.
Prerequisites and competency targets refer to the plan by its key.

## Risk

A [risk](risks/README.md) (`RISK-NNN`) is an uncertain event that could disrupt delivery, breach a constraint or prevent a goal from being met.
An [assumption](assumptions/README.md) is a premise to verify.
A [course decision](course-decisions/README.md) records a choice that may reduce exposure.

## Software variant

An earlier way to scope the application and lab environment for one [weekly plan](#problem-plan).
Its scope specifies the behavior students encounter, the knowledge it assumes and the details it hides.
A build identifies a particular realization of that scope.
Check [capabilities](#capability) against the build used for the activity.

## SWP

Software Project, the course in which students can apply their SET skills.
See [examples from Software Project](curriculum/swp-evidence.md).

## Teaching coverage

What a plan explicitly introduces, asks students to practise or checks for a particular item.
An assumption records prior knowledge.
A reading link and topic membership alone establish no coverage.
See [how to interpret the roles](model.md#reading-teaching-coverage).

## Threshold of success

The [threshold of success](threshold-of-success/README.md) is the minimal set of mandatory goals for one iteration.
Each `TOS-NNN` pairs one failure condition with a specific, measurable, achievable, relevant and time-bound (SMART) goal.
A [learning outcome](#learning-outcome) describes an individual's performance.
A goal can concern performance across a cohort or the delivery of the course itself.

## Tool

A program or interface students use to perform an [operation](#operation).
See [what students practise](model.md#what-students-practise).

> **Example.**
> Students use Docker Compose to inspect a database container in the lab environment.

## Topic

A subject students study.
Give it a [guide](topics/README.md#what-belongs-in-a-topic-guide) when it needs its own scope and worked example.
Membership groups reusable concepts, principles and operations.
The [problem plan](#problem-plan) records when and how students use them.

> **Example.**
> Databases and observability are two topics.
