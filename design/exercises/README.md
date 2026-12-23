# Exercises

One exercise (EX) describes what students practise in one lab.
Follow the [worked example](#worked-example--compare-two-repairs) to trace a decision from the schedule to the software and evidence.
The [weekly briefs](../plans/README.md) collect scheduled requirements. The [full pilot assessment](../delivery/full-pilot.md) records earlier implementation gaps.

<!-- Exercises -->

- [EX-001 · Diagnose a lost vote and verify the repair](ex/EX-001.md)
- [EX-002 · Diagnose an unreachable staging endpoint](ex/EX-002.md)
- [EX-003 · Correlate a changed vote with a handler event](ex/EX-003.md)
- [EX-004 · Compare a passing run with a running build](ex/EX-004.md)
- [EX-005 · Locate a wrong choice in the voting rule](ex/EX-005.md)
- [EX-006 · Explain both counts from stored choices](ex/EX-006.md)
- [EX-007 · Compare the vote exchange with the results page](ex/EX-007.md)
- [EX-008 · Verify who can close a poll](ex/EX-008.md)
- [EX-009 · Compare two checks for an ignored change](ex/EX-009.md)
- [EX-010 · Locate the first wrong result on a request path](ex/EX-010.md)
- [EX-011 · Judge a results latency claim](ex/EX-011.md)
- [EX-012 · Separate a poll filter fault from a tally fault](ex/EX-012.md)
- [EX-013 · Explain two wrong results](ex/EX-013.md)
- [EX-014 · Compare two repairs](ex/EX-014.md)
- [EX-015 · Run and verify the application](ex/EX-015.md)

<!-- End exercises -->

See the [Week 7 pilot decisions](week-7.md) for retained IDs, proposals and missing practice.

## Unscheduled proposals

These links identify possible teaching goals. Only scheduled activities contribute coverage.
Follow each EX for its operations, constraints and acceptance checks.

| EX | Problem or plan context | Disposition and possible competency |
| --- | --- | --- |
| [EX-003](ex/EX-003.md) | [Changed tally](../problems/prob/PROB-003.md) | Retain for [request tracing](../competencies/cmp/CMP-002.md) when overlapping requests have distinct IDs and independent commit evidence. |
| [EX-004](ex/EX-004.md) | [Week 2 deployment](../plans/plan/PLAN-002/README.md) | Retain for [CI interpretation](../competencies/cmp/CMP-016.md) and [runtime verification](../competencies/cmp/CMP-009.md). A merge alone leaves both the executed test and running revision unknown. |
| [EX-005](ex/EX-005.md) | [Changed tally](../problems/prob/PROB-003.md) | Retain the wrong-choice [branch diagnosis](../competencies/cmp/CMP-008.md) separately from Week 6’s status decision. |
| [EX-007](ex/EX-007.md) | [Changed tally](../problems/prob/PROB-003.md) | [EX-006/page](ex/EX-006.md) absorbs the [browser trace](../competencies/cmp/CMP-002.md). Do not budget twice. |
| [EX-008](ex/EX-008.md) | [Week 5 ownership](../plans/plan/PLAN-005/README.md) | Retain for [access verification](../competencies/cmp/CMP-014.md). Two signed-in teachers leave the missing-session case open. |
| [EX-009](ex/EX-009.md) | [Changed tally](../problems/prob/PROB-003.md) | Retain the four-run [assertion comparison](../competencies/cmp/CMP-006.md) for Week 8 review. It leaves workflow and browser coverage open. |
| [EX-010](ex/EX-010.md) | [Changed tally](../problems/prob/PROB-003.md) | Retain the [boundary trace](../competencies/cmp/CMP-002.md) for a response mapping defect. The Lab 07 tally replay ends before encoding. |
| [EX-011](ex/EX-011.md) | [Week 9 latency](../plans/plan/PLAN-009/README.md) | Retain for [quality evaluation](../competencies/cmp/CMP-005.md). Use report interpretation only until the workload is rehearsed. |
| [EX-012](ex/EX-012.md) | [Changed tally](../problems/prob/PROB-003.md) | Retain the [sequential diagnosis](../competencies/cmp/CMP-003.md) pending separate patch, deployment and reset evidence. |

## Adding records

Create `ex/EX-NNN.ncl` with the next unused number and list the exercise in the relevant [problems](../problems/README.md).
Set `title` without the ID and write the introduction in `description`.
Follow the [scheduling guide](../helpers/README.md#schedule-an-exercise) for outcomes and activities.
The [Nickel contract](exercise.ncl) defines two forms of exercise.

- A [proposal](ex/EX-003.ncl) keeps Markdown in an ordered `sections` array of records with `heading` and `text`. Optionally describe proposed learning in `teaching`.
- A [lab exercise](ex/EX-014.ncl) declares `lab`, `implementation`, `capabilities` and an ordered `activities` array. Assign teaching roles per activity. Each local outcome lists its competency IDs in `targets`.

Map concept, principle and competency IDs to `assume` for prerequisites, `introduce` for exposure, or `guided`, `independent` or `practise` for practice.
Use `practise` when the amount of guidance is unknown.
Outcome membership alone says nothing about the teaching role.

From the repository root with Nickel on PATH, run `python3 -B design/helpers/exercises.py` to validate all sources and print JSON keyed by EX ID.
The command checks catalogue references and adds the competencies targeted by each activity’s local outcomes.
It lists references to outcomes defined elsewhere in `external_outcomes` and leaves those competency links for the weekly plan to resolve.
To check one record’s structure, run `nickel export --apply-contract design/exercises/exercise.ncl design/exercises/ex/EX-003.ncl`.

Run `python3 -B design/helpers/render_exercises.py` from the repository root to refresh the pages and the list above.
Use `--check` to detect stale output. Commit the Nickel source and generated Markdown together.

Record the owning lab.
Keep the ID through title, tool, fixture and schedule changes.
Never recycle it.
For another lab, create a separate EX even when both address the same problem.

| Field | What to record |
| --- | --- |
| Implementation | Use `draft` and omit the directory until the exercise exists. For `implemented`, give the actual [exercise directory](../../labs.md#exercise-layout) relative to the pinned lab root. |
| Situation and goal | What students encounter, what they must resolve and how a changed case tests the same reasoning. |
| Prerequisites | What students must already know or be able to do. Link applicable [constraints](../constraints/README.md). |
| Required capabilities | List only the actions or observations this exercise requires. State the conditions and expected behavior, including any intended fault. Repeat a requirement where needed without assigning a CAP ID. |
| Activities | Give each a stable local ID, earlier prerequisites, estimated minutes, prompt, supplied choices, support, decisions left to students and expected evidence. |

Give each activity one ordered list of [expected operations](../helpers/README.md#activity-operations). Specify learning roles and [tools](../tools/README.md) for each action.
Connect scheduled activities to outcomes and through them to [competencies](../competencies/README.md).
Split activities when the decision, support, working state or expected evidence changes.
Keep steps together when they serve one decision under the same conditions.

## Scheduling and review

In the private lab’s `lab/plan.ncl`, place the EX reference in order and budget the sum of its activity estimates.
Count each activity once even when it addresses several outcomes.
Keep lecture work in the course plan and standalone lab work in the private lab plan.
Use the exercise ID together with the local ID when referring to a step outside its EX. For a gap, follow the affected activities to their outcomes and checks.
Unscheduled proposals add no coverage.

Check each requirement against the pinned implementation and environment.
Instructors need the [private checkout](../../labs.md#instructor-checkout) to regenerate the catalog and weekly reviews.
A directory alone proves no behavior.
Record the revision, observations, timing and help during rehearsal.

### Worked example — Compare two repairs

This illustration uses Lab 07’s third exercise.
The placeholder illustrates a possible split. [EX-014](ex/EX-014.md) gives the scheduled timing and activities.
The proposed timings have not been rehearsed.

- **EX-NNN, Lab 07.**
  Before a build exists, record `draft`.
  The implemented version points to `lab/exercises/exercise-04/` in the [pinned lab](../../labs.md#instructor-checkout).
- **Situation and goal.**
  Ana switches to B while Ben keeps A.
  Both candidate functions return one vote per choice.
  Decide whether each counts the current votes correctly.
- **Prerequisites.**
  Students can tally by hand and run Python with the [interpreter](../tools/tool/TOOL-024.md).
- **Required capability.**
  Students can run each candidate on a fresh copy of the same chosen pair of current votes for one poll and read the two counts separately for each candidate.

| Local ID | Estimate | Prompt and support | Decision and evidence |
| --- | ---: | --- | --- |
| `predict` | 5 min | Show both functions and the original 1/1 result. Ask for a changed input before running it. | Choose a pair that separates the candidates and write the required counts and both predictions. |
| `compare` | 10 min | After `predict`, supply the runner and ask for a verdict on each function. | Compare observed counts with the rule. Explain how a wrong split can preserve the total. |

The plan would schedule EX-NNN for 15 minutes.
An outcome on [evaluating repairs](../competencies/cmp/CMP-004.md) could use the verdict from `EX-NNN/compare`.
Two A votes require 2/0.
Returning 1/1 preserves the total and fails the rule.
The exercise README already shows a two-B case.
To check independent selection, ask for a fresh case and record any hint that supplied the choice.

The lab runs the baseline tally and a local alternative that splits every pair evenly.
Rerun the example with fresh inputs to reset it.
Neither a database nor a deployment is needed.
A separate exercise on stored choices would need its own lookup requirement.

### Review a persistence gap

In [EX-001](ex/EX-001.md), students need to retrieve the same record before and after each intervention.
Check that the lab lets them replace the container while keeping the original storage available.

Suppose students can restart the database but cannot replace its container.
In the [instructor guide](../plans/plan/PLAN-003/README.md#instructor-guide), find the activities that address W3-02.
A restart can preserve the record even with a broken mount, so repeating it after the patch cannot verify the repair.

To keep W3-02, provide an environment where students can replace the container.
Otherwise revise the outcome and its [assessment](../plans/plan/PLAN-003/README.md#assessment-coverage) to reflect what students can demonstrate.
