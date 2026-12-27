# SET design glossary

Use this page for the meanings of terms in the course design.
The [course design model](model.md) explains how the concepts fit together.
Add a term here whenever readers need a shared meaning, even if it has no place in the diagram.

- [Activity](#activity)
- [Capability](#capability)
- [Check](#check)
- [Competency](#competency)
- [Concept](#concept)
- [Constraint](#constraint)
- [Criterion](#criterion)
- [Evidence](#evidence)
- [Exercise](#exercise)
- [Guided practice](#guided-practice)
- [Independent work](#independent-work)
- [Learning outcome](#learning-outcome)
- [Operation](#operation)
- [Pain point](#pain-point)
- [Prerequisite](#prerequisite)
- [Principle](#principle)
- [Problem](#problem)
- [Risk](#risk)
- [SWP](#swp)
- [Teaching coverage](#teaching-coverage)
- [Threshold of success](#threshold-of-success)
- [Tool](#tool)
- [Topic](#topic)
- [Weekly plan](#weekly-plan)

## Activity

A unit of work that addresses one or more [learning outcomes](#learning-outcome) when scheduled.
Each lab activity belongs to an [exercise](#exercise).
Its ordered [operations](#operation) describe one way the actor could complete the work.
The exercise records estimated minutes, prompts, support and student choices for its activities.
The lecture session records these for lecture activities.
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

A question, demonstration or test used to gather [evidence](#evidence) about an action, explanation or result.
See [what a check can establish](model.md#how-teaching-and-assessment-connect).

## Competency

An ability to choose what to do in a changed case, carry it out and explain the decision independently under the stated conditions.
See [what students practise](model.md#what-students-practise).

## Concept

Something students need to recognize or distinguish.
See the [concept records](../wiki/README.md#concepts).

> **Example.**
> Students distinguish a named volume from a container’s writable layer.

## Constraint

A [course requirement or limit](constraints/README.md) that affects how authors design an exercise or implement its [required capabilities](#capability).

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

A [student task for one lab](helpers/README.md#schedule-an-exercise) with a starting situation, goal, decisions, observable result and variations.
The exercise describes the choices the task poses and which ones the instructor supplies.
Each exercise owns its time budget and can be started without completing another exercise.
Students may need several [activities](#activity) to complete it.

> **Example.**
> Students can [diagnose a lost vote](plans/plan/PLAN-03/brief.md#exlab-03ex-03) or [verify a mount repair](plans/plan/PLAN-03/brief.md#exlab-03ex-04) from a supplied snapshot.

## Guided practice

Practice in which instructions or another person supply some of the decisions the student is learning to make.
See the [worked example](model.md#worked-example).

## Independent work

Work in which the student chooses what to inspect, predicts the result and explains the evidence using the [permitted support](delivery/independent-work.md).

## Learning outcome

A statement of what a student should be able to do in a particular learning context and how well they should do it.
The weekly view groups scheduled practice by indicator level.
See [how teaching and assessment connect](model.md#how-teaching-and-assessment-connect).

## Operation

An action within one activity, with an expected observable result.
Its [learning requirements](helpers/README.md#activity-operations) depend on the choices and help supplied.
Its position describes the instructor’s expectation.
Students may act differently.

> **Example — Lecture Polls.**
> Adapt the supplied lookup to show Ana’s choice in poll 17 before and after her switch.

## Pain point

A [pain point](pain-points/README.md) (`PP:<key>`) records a difficulty experienced during a course iteration and its consequences.
A [problem](#problem) gives students an engineering situation to investigate.

## Prerequisite

Knowledge or a skill students need before starting an exercise.
Distinguish items the exercise assumes from those students [develop through practice](model.md#reading-teaching-coverage).

## Principle

A relationship students use to explain or predict what happens under stated conditions.
See the [wiki principles](../wiki/README.md#principles).

## Problem

An engineering situation that gives students a reason to investigate or change something.
A [problem record](helpers/README.md#define-a-problem) describes the symptoms, expected behavior and consequences.
Describe it where it motivates a lecture activity, [exercise](#exercise) or [weekly plan](#weekly-plan).

## Risk

A [risk](risks/README.md) (`RISK:<key>`) is an uncertain event that could disrupt delivery, breach a constraint or prevent a goal from being met.
An [assumption](assumptions/README.md) is a premise to verify.
A [course decision](course-decisions/README.md) records a choice that may reduce exposure.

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
Each `TOS:<key>` pairs one failure condition with a specific, measurable, achievable, relevant and time-bound (SMART) goal.
A [learning outcome](#learning-outcome) describes an individual's performance.
A goal can concern performance across a cohort or the delivery of the course itself.

## Tool

A program or interface students use to perform an [operation](#operation).
See [what students practise](model.md#what-students-practise).

> **Example.**
> Students use Docker Compose to inspect a database container in the lab environment.

## Topic

A subject students study.
A [wiki article](../wiki/README.md#topics) groups the concepts and principles it defines or explicitly includes.
The [weekly plan](#weekly-plan) records when and how students use them.

> **Example.**
> Databases and observability are two topics.

## Weekly plan

The teaching record for one week, including time, tasks and expected performance.
The number in the [plan ID](plans/README.md) gives the teaching week.
Prerequisites and competency targets refer to the plan by its key.
