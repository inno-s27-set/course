# Lab authoring guide

A lab is a unit of practical teaching built around independently reproducible exercises.
The lab sets a recommended order and a time budget.
Each exercise starts from a known state and asks students to demonstrate what they observed or changed.

Use the [instructor lifecycle](lifecycle.md) to check out sources, prepare a release, run a session and issue corrections.

## Ownership

| Owner          | What it maintains                                                                                                                   |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| Course         | The [syllabus](../../syllabus.md), course-wide policies and links to published labs                                                 |
| Weekly plan    | Teaching context, quiz scheduling and coordination of lectures and labs                                                             |
| Lab            | Its student README, environment, runnable software, dependencies, software tests, shared setup, exercise order and total time       |
| Exercise       | Its instructions, activities, minutes, prerequisites, checkpoint defenses, evidence requirements, fixtures, patches and reset steps    |
| Course design  | Shared [lab](lab.ncl) and [exercise](exercise.ncl) contracts, authoring conventions and instructor procedures                       |
| Course tooling | Validation, rendering, release staging and [tests of those operations](../helpers/tests/test_labs.py), including the public fixture |

Keep the [session routine](../../labs/README.md) and lab-specific TA guidance in the private labs checkout.
Write [operation prompts and checkpoint limits](#link-instructions-to-operations) beside the task.
Use the [plan authoring guide](../helpers/README.md#edit-a-teaching-plan) for scheduling and tool exposure reporting.

Students start at the root README of the published lab repository.
Explain the purpose, prerequisites, setup and verification there.
Link each exercise and show how to reset the environment, submit evidence and get help.
Link to course-wide policies where relevant.
A student must be able to complete the lab without a course checkout, a previous lab or access to instructor material.

Copy guidance between labs when useful.
Adapt each copy to the software and the support students need that week.
Compare copies with Git and [apply corrections selectively](lifecycle.md#selective-corrections).
Keep teaching notes, answers and staff verdicts in the private sources and exclude them from every student release.

## Lecture Polls sources

Students fork the published repository for each lab.
A regular course clone needs no instructor credentials.
The course pins [one private repository](../course-decisions/cdr/private-labs-repository.md) at `labs/`.
Each `lab-NN/` directory owns every file it ships.
Git skips the private checkout during a recursive clone or default submodule update.
Instructors must [initialize the pinned checkout](lifecycle.md#instructor-checkout) before working on weekly plans.

Each private lab and exercise has two pages generated from Nickel.
Open `README.md` for the student preview or `TA.md` for the private guide.
The TA overview links to both views and to each checkpoint.
Lab 01 contains the local Python tally, Lab 02 serves two poll links from a selected Git commit and Lab 07 contains the runnable application pilot.
Labs 03–06 and 08–10 contain draft prompts based on the weekly tasks.
Their software and fixtures are still in development.

## Repository names

Use the two-digit week number in the source directory and [published repository name](lifecycle.md#repository-isolation).

| Role                          | Week 7                             |
| ----------------------------- | ---------------------------------- |
| Private instructor repository | `inno-s27-set/labs`                |
| Source directory              | `lab-07/`                          |
| Published repository          | `inno-s27-set/inno-s27-set-lab-07` |
| Student fork                  | `<username>/inno-s27-set-lab-07`   |

## Exercise layout

An exercise is a unit of practice.
A task is an action within it.
Give each exercise a problem, a reproducible starting state and an evidence check.
Students can start any exercise without a solution, patch or saved data from another exercise.
Link shared setup and reset instructions wherever they are needed.
A setup exercise can ask students to verify the environment independently.
Students with a working environment can go straight to the check.
In the supervised final lab, keep the quiz first and verify the workspace immediately afterwards.
Give every exercise a directory named `lab/exercises/exercise-NN/`, where `NN` is its two-digit number within the lab.
Edit the title and instructions in `exercise.ncl` and [generate the adjacent README](lifecycle.md#generate-and-stage-student-instructions).
Link to each exercise README from the lab's root README.
Keep exercise-specific patches, fixtures and scripts beside the instructions.

An exercise can use the working application unchanged, introduce a change, or also offer repairs for comparison.
For example, a lab with all three kinds of exercise could use this layout.

```text
lab/exercises/
├── exercise-01/
│   └── README.md
├── exercise-02/
│   ├── README.md
│   └── change.patch
└── exercise-03/
    ├── README.md
    ├── change.patch
    ├── candidate-a.patch
    └── candidate-b.patch
```

The [weekly plan](../helpers/README.md#schedule-an-exercise) resolves the lab-local ID to this directory at the pinned lab revision.
In its README, identify the software version students run and explain how to reproduce each state.
Link shared code and setup where useful.
Specify any extra fixtures, patches or local replay, what to observe and how to reset and verify the starting state.
Keep lecture-only fixtures with the demonstration and grading cases with the assessment or checker.

Each exercise starts from the lab's working baseline without requiring patches from another exercise.
In its README, describe the starting data and how to reproduce it.
Provide deliberate faults and candidate repairs as patch files beside the exercise README.
Keep replacement implementations out of the instructions.
Link each patch and explain how to apply, verify and reverse it from the lab root while preserving student edits.

- `change.patch` applies to the working baseline.
  It may introduce a regression or add new functionality that contains a bug.
  State the intended behavior, including any new requirements.
- `candidate-a.patch`, `candidate-b.patch` and subsequent candidates each apply to the same changed state with identical data.
  Test each candidate separately.
  A repair must preserve all required behavior, so reverting the change only works if it also preserves any required new functionality.

### Switching candidates

Reverse the active candidate before applying another.
This leaves `change.patch` in effect.
Reversing a patch only changes files.
Explain how to restore any data the checks modify and when to rebuild or restart the application.
If a patch fails or student edits could be lost, stop and use a separate clean checkout.
Keep the original checkout and saved evidence.

### Worked example — Compare two candidates

Run each group separately from the student repository root.
Start with a clean checkout and the exercise’s starting data.
The commands use Lab 07, Exercise 4.
Substitute the directory for your exercise.

```sh
ex=lab/exercises/exercise-04
git apply "$ex/change.patch"
# Reproduce the fault.

git apply "$ex/candidate-a.patch"
# Run the checks and record the results.
git apply -R "$ex/candidate-a.patch"

# Verify the same faulty state and starting data before trying B.
git apply "$ex/candidate-b.patch"
# Repeat the checks and record the results.
git apply -R "$ex/candidate-b.patch"

git apply -R "$ex/change.patch"
git status --short
```

Check that the working tree is clean and repeat the baseline check.
Before publication, [verify every patch in the student release](lifecycle.md#prepare-and-publish-a-lab).

## Lab-owned Nickel specifications

The [public fixture](../helpers/fixtures/lab-07/lab/lab.ncl) shows how to author a lab in the course checkout.
For Labs 01–10, the `exercises` record in `lab/lab.ncl` maps local IDs to imported specs.
The recommended order follows ascending IDs regardless of field order.
The schedule sets the total time and shared routine budget.
The loader derives `LAB-NN` from the directory `lab-NN` before [qualifying exercise references](schedule.ncl).
Both the student and TA pages start with `Lab NN` and the same required `intro`.
Give students a situation and a question to investigate.
Leave the cause and repair open and let the exercise links describe the sequence.
Keep private guidance out of all shared fields.
Put shared Markdown before the exercise list in `setup` and after it in `closing`.
Use these fields for setup, deployment and recovery instructions, with links relative to the lab root.
For an optional evidence reminder next to a link, set a field such as `evidence.EX-03`.
The renderer reads exercise titles, order and timings from the schedule.
Each `exercise.ncl` owns its minutes, student instructions, teaching material and checks.
Define one [checkpoint](../helpers/README.md#worked-example--compare-two-repairs) per exercise.
Put each question under `checkpoint.checks` and list every local key once in `checkpoint.checks-order`.
Write the public question in `prompt` and keep answers, hints and assessment limits in instructor fields.
Every question is available to the TA after the final activity.
A draft may omit the checkpoint until questions are ready.
Its preview and planning review flag the omission, and promotion requires a nonempty checkpoint.
Set `autochecker-eligible = true` on an exercise only when its assessment requires an autochecker submission.
Both pages then end with a submission reminder.
Omit the field or set it to `false` for exercises with no such submission, including checkpoint-only practice.
Keep submission grading in the [assessment guide](../assessment/assessment.md).
Weekly plans link to the private quiz specifications.
Weekly plans import the schedule as `lab`.
Reports and student pages read the same schedule.

For a draft, use the [draft contract](draft.ncl) and set `draft = true`.
Drafts generate preview pages and cannot be staged for release.
When the exercise is ready, remove the draft field and complete the full contract below.

1. Import the [lab contract](lab.ncl) in `lab/lab.ncl`.
   In a pinned checkout, use `../../../design/labs/lab.ncl` from `lab/lab.ncl`.
   Exercise specs need two more `../` segments to import shared contracts and the [registry](../registry.ncl).
   Write the introduction and any shared setup instructions.
   Import each spec under its matching ID, as in `EX-01 = import "exercises/exercise-01/exercise.ncl"`.
2. Put each [exercise spec](../helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl) in `lab/exercises/exercise-NN/exercise.ncl`.
   The loader derives the exercise key and full ID from the schedule.
   Omit both fields in the standalone source.
   Use the [exercise contract](exercise.ncl).
   Put publishable instructions in `student` and private acceptance criteria in each checkpoint question’s `expected`.
3. List prior learning in the `requires` of the operation that needs it.
   Give each activity one ordered list of [expected operations](../helpers/README.md#activity-operations) with the learning needed, introduced or practised at each step.
   Use registry references to identify the levels each operation practises and each check can assess.
   The [weekly review](../helpers/README.md#detailed-lab-plans) derives learning outcomes from practice.
   Estimate minutes per activity.
   Record the learning role and expected result on each operation.
   Add [guidance and troubleshooting](#link-instructions-to-operations) where needed.
   An activity’s `requires` names earlier activity keys in the same exercise.
   Use unique record names for activities within each exercise and operations within each activity.
   The contract derives each `key` from its record name.
   The schedule qualifies both IDs, so reordering steps preserves their identities.
4. When activities are defined, their minutes must add up to the exercise budget.
   Set the session budget independently in `minutes`.
   Exercise estimates plus the [shared routine](#compare-planned-and-observed-minutes) must fill it exactly.
   Labs 02–09 include the routine by default.
   Labs 01 and 10 set `routine = false` because exercises fill the session.

> **Example — Lecture Polls.**
> The fixture runs FastAPI and PostgreSQL.
> Students need the composite key concept to predict the rows.
> They use psql for the read-only query.
> Declare psql in `operations[].tools`.
> Running PostgreSQL alone gives no practice credit.
> Refer to the prediction as `ACT@LAB-07//EX-03//predict` outside the lab.
> Another lab can have its own `EX-03`.

From the course root, validate the fixture and list its qualified IDs.
Replace `design/helpers/fixtures/lab-07` with a lab checkout that uses these contracts to validate its scheduled exercises.

```sh
uv run python -B design/helpers/labs.py design/helpers/fixtures/lab-07
uv run pytest design/helpers/tests/test_labs.py
```

### Link instructions to operations

Write each student instruction once in `student.sections`.
On the corresponding activity operation, set `student-section` to the exact section heading.
Update the link when renaming the heading.
Read the links in `activities-order`, then in each activity’s `operations-order`.
They must follow the section order and each heading can appear at most once.
Split a section when two attempts need separate help.
Leave introductory sections unlinked and omit the link on private solution steps.
Never use an operation’s `action` or `result` as fallback student text.

Use `guidance` for help before the attempt and `troubleshooting` for recovery afterwards.
Each accepts `student`, `instructor` or both.
Omit any field you do not need.
Keep private prompts under `instructor` and attach student help to a linked operation.
These fields are optional in drafts and complete exercises.

> **Example — Lecture Polls.**
> The [stored votes exercise](../helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl) links two operations in the same activity.
> The first points to the query in “Verify” and the second to the submission instructions in “Evidence”.
> These are the relevant fields inside each operation.
>
> ```nickel
> operations-order = ["run-poll-query", "record-evidence"],
> operations.run-poll-query = {
>   student-section = "Verify",
>   guidance.student = "Check which database you are connected to.",
>   guidance.instructor = "Ask for the prediction before offering help.",
>   troubleshooting.student = "If no rows appear, check the poll number.",
> },
> operations.record-evidence = {
>   student-section = "Evidence",
>   guidance.instructor = "Leave the explanation to the student.",
> },
> ```

For a checkpoint question, keep the public task in `prompt`.
Add optional private `follow-ups` as a nonempty list of questions in the order a TA might ask them.
Keep the answer in `expected`, a hint in `hint` and the limits of the evidence in `limitations`.

> **Example — Lecture Polls.**
> After a student explains the stored rows, the TA can probe how the key works across polls.
>
> ```nickel
> follow-ups = ["What if Ana voted in another poll?", "Which columns distinguish those rows?"],
> ```

## Compare planned and observed minutes

For TASK-93, save the course commit and its pinned labs revision with each trial.
At that revision, take exercise estimates from the scheduled exercises and routine estimates from `ROUTINE` in [plans.py](../helpers/plans.py) only when the lab includes it.
Keep a separate observation per attempt with the revision pair, lab, qualified exercise ID or routine name, elapsed minutes, completion, help and delays.
Match on the revision pair, lab and exact ID or name.
Flag unmatched observations for review and leave missing observations blank.
Keep repeated attempts separate and preserve the original estimates.

### Worked example

These synthetic Lab 02 observations use A and B for different revision pairs.
Only A has a saved plan here.
Elapsed minutes include waits.
Subtract planned minutes from elapsed minutes only for matched, completed attempts.

| Revision | Attempt | Item               | Planned | Elapsed | Difference | Outcome                                |
| -------- | ------- | ------------------ | ------: | ------: | ---------: | -------------------------------------- |
| A        | 1       | `EX@LAB-02//EX-01` |      10 |      13 |         +3 | Completed unaided                      |
| A        | 2       | `EX@LAB-02//EX-01` |      10 |       8 |          — | Stopped after a hint                   |
| A        | 1       | fork and setup     |      20 |      27 |         +7 | Completed with a 6-minute access delay |
| B        | 1       | `EX@LAB-02//EX-01` |       — |      12 |          — | Completed, revision unmatched          |

Keep the delayed setup in the session total and report the wait separately.
The unfinished attempt gives no completion time.
Compare revision B only after retrieving its plan.
