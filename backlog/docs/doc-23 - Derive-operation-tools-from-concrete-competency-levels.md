---
id: doc-23
title: Derive operation tools from concrete competency levels
created_date: '2026-12-29T22:27:49Z'
updated_date: '2026-12-30T07:35:28Z'
labels:
  - design
  - curriculum
---
## The rule for authors

Describe what a person does and what would show that they can do it. Put the tools for that performance on its exact indicator level. On an operation, name the performances that the person needs, learns or demonstrates. A report can then follow each reference to the tools involved.

This is the agreed destination after TASK-292 (course revision `9e303c3`). It supersedes the tool selection model in doc-22 and the parts of doc-11, doc-17 and doc-19 that allow tool lists or whole competency targets on operations. The checked-in contracts remain authoritative during migration. See `design/operations.md` for the current syntax.

## One concrete performance per level

The `tools` list names each tool the student must know how to operate or whose output they must know how to interpret to demonstrate this level. Ask whether a student could demonstrate the performance as written without knowing anything about that tool. If so, omit it. If the answer depends on the exercise, make the performance more specific.

Every Basic, Intermediate and Advanced level declares `tools`. Each entry is a direct reference to a course tool in the wiki. All entries apply together. Write `[]` when the performance involves no tool. Omitting the field is an error. Each level stands on its own, even when three lists are identical.

An example level inside `design/competencies/cmp/run-known-revision.ncl`, with `let topics = (import "../../../wiki/registry.ncl").topics in` at the start of the file, would read

```nickel
basic = {
  tools = [topics.shell.tools.terminal-and-shell, topics.devshell.tools.nix],
  performance = "Run nix develop in a fresh terminal and explain the change in command lookup.",
  evidence = "Show the project directory, activation result and executable paths before and after activation.",
},
```

The wiki owns identity and definitions. Source records use locators such as `topics."containers/storage".tools.docker-compose`. Exports retain canonical IDs. Importing the wiki directly avoids depending on the course registry that imports the competencies.

There is no indicator default, inheritance, `intrinsic`, `examples`, required/optional split, list of alternatives or local tool override. If two tools have distinct procedures, teach and review them separately. Use separate indicators under a shared competency when the engineering purpose is the same. Separate competencies are fine when the work warrants them, even if their wording overlaps. Keep the progression about the same action across levels. Never grant credit for another interface by analogy.

## What an operation says

In `requires`, `introduces`, `practises` and `assesses`, keep concepts and principles and use exact indicator levels for competency claims. Whole competencies remain useful in high-level planning. A bare competency or indicator on an operation cannot say which performance was involved. Keep the existing rules for actors, guidance, knowledge, empty relationships and checks. An operation may have no competency target.

For example, with the course registry bound to `r`, a student already able to activate the shell might practise identifying the running interpreter.

```nickel
requires.levels = [
  r.competencies.run-known-revision.indicators.activate-shell.levels.basic,
],
practises.levels = [
  r.competencies.run-known-revision.indicators.verify-runtime.levels.basic,
],
```

Remove the entire operation `tools` field. A report follows each exact level in each relationship and emits its tools with the operation, actor, relationship, level and supporting evidence. A summary can list a tool once while retaining both a Basic prerequisite and Intermediate practice. Preserve scope, help, timing, sources and check sampling. Planned opportunities alone cannot establish individual proficiency.

## Cases that distinguish the performances

### Lab 1 · Run a command and interpret its result

In `labs/lab-01/lab/exercises/exercise-01/README.md`, students run `docker version` if Docker is installed. Executing supplied text in the intended shell is a shell performance. Recognizing that the shell cannot find the executable is also shell work. Looking for Client and Server information and distinguishing an unreachable Docker server is Docker work. Diagnosing the cause would require further evidence.

Name both performances when the student does both. Use the instructions and expected result to decide which is assumed and which is practised. Preserve the condition on this step. It gives no basis for requiring every student to install Docker or claiming every student performed the check. A command name alone establishes no proficiency.

### Lab 3 · Operate a service and explain a change

For `recover-service/change-container`, describe what the student does in Docker Compose and what evidence distinguishes restart from replacement. A student comparing supplied instance IDs and start times can demonstrate interpretation without operating Compose. Review live mount inspection and interpretation of recorded mount data the same way.

### Week 7 · Query and compare rows

The same `compare-rows/basic` reference currently covers a pgAdmin demonstration in `lectures/lecture-07/session.ncl`, psql practice and a saved-row check in `labs/lab-07/lab/exercises/exercise-02/exercise.ncl`. Its current wording calls for a live lookup. Split execution from comparison so the evidence matches the level.

| Situation | Performance to record | Consequence |
| --- | --- | --- |
| Staff rerun a lookup in pgAdmin | Introduce the pgAdmin procedure | No preparation credit for operating psql |
| Students query in psql and compare rows | Record the psql procedure and the comparison under the relationships each warrants | Query execution and reasoning can progress separately |
| Students compare supplied rows | Assess the comparison using the saved evidence | The comparison level can declare `tools = []` |

## Delivery and migration

Tool coverage answers what people do. A server image may need PostgreSQL even when nobody operates it. Keep genuine setup, conditional availability and staff provisioning in the relevant delivery or exercise material, outside operation learning targets. Do not recreate an operation tool list elsewhere. A reviewed tool-free performance differs from an unscheduled activity or missing evidence.

Compare the live sources and `design/curriculum/tools.md` with the derived results by operation, role, relationship and level. Explain additions, losses and unresolved evidence. Never assign Basic merely to replace a broad reference. Retain justified knowledge-only work and record gaps where the source cannot establish a performance. Preserve private assessment boundaries, time budgets, check eligibility and grading policy.

Retire `design/curriculum/tool-indicators.md` after transferring its remaining decisions and evidence. The 60 historical pairs include 15 without a justified level. Four procedures were deferred and seven indicators had pending expectations. Preserve the rationale and the untested practice proposals with their status. The historical comparison can live in Backlog or at its pinned Git revision. TASK-192 owns preparation across weeks and TASK-221 owns expectations and individual evidence. Keep both reviews pointed at accessible sources. The earlier `tool-procedures.md` pilot was already retired in TASK-292.

## Tracked work

| Task | Outcome | Depends on |
| --- | --- | --- |
| TASK-293 | Declare wiki tools on every competency level | — |
| TASK-294 | Separate tool use from interpreting evidence in Weeks 1, 3 and 7 | TASK-293 |
| TASK-295 | Migrate remaining lecture and lab operations to exact performances | TASK-294 |
| TASK-296 | Align private quiz operations with exact competency levels | TASK-293 |
| TASK-297 | Remove operation tools and derive reports from exact levels | TASK-295, TASK-296 |
| TASK-298 | Retire tool-indicators.md and preserve outstanding review evidence | TASK-297 |

The private quiz review can proceed alongside the teaching migration once the level contract is available. Enforce the final operation contract after both sets of sources are ready.
