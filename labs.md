# Lecture Polls labs

Students fork the published repository for each lab.
A regular course clone needs no instructor credentials.
The course pins [one private repository](design/course-decisions/cdr/CDR-010.md) at `labs/`.
Each `lab-NN/` directory owns every file it ships.
Git skips the private checkout during a recursive clone or default submodule update.

Each private lab has exercise READMEs generated from Nickel.
Lab 07 contains the runnable pilot.
Labs 01–06 and 08–10 contain draft prompts based on the weekly tasks.
Their software and fixtures are still in development.

## Repository names

Use the two-digit week number in the source directory and [published repository name](design/delivery/lab-lifecycle.md#repository-isolation).

| Role | Week 7 |
| --- | --- |
| Private instructor repository | `inno-s27-set/labs` |
| Source directory | `lab-07/` |
| Published repository | `inno-s27-set/inno-s27-set-lab-07` |
| Student fork | `<username>/inno-s27-set-lab-07` |

## Exercise layout

An exercise is a unit of practice. A task is an action within it.
Give each exercise a problem, a reproducible starting state and an evidence check.
Students can start any exercise without a solution, patch or saved data from another exercise.
Link shared setup and reset instructions wherever they are needed. A setup exercise can ask students to verify the environment independently.
Students with a working environment can go straight to the check. In the supervised final lab, keep the quiz first and verify the workspace immediately afterwards.
Give every exercise a directory named `lab/exercises/exercise-NN/`, where `NN` is its two-digit number within the lab.
Edit the title and instructions in `exercise.ncl` and [generate the adjacent README](#generate-and-stage-student-instructions).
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

The [weekly plan](design/helpers/README.md#schedule-an-exercise) resolves the lab-local ID to this directory at the pinned lab revision.
In its README, identify the software version students run and explain how to reproduce each state.
Link shared code and setup where useful. Specify any extra fixtures, patches or local replay, what to observe and how to reset and verify the starting state.
Keep lecture-only fixtures with the demonstration and grading cases with the assessment or checker.

Each exercise starts from the lab's working baseline without requiring patches from another exercise.
In its README, describe the starting data and how to reproduce it.
Provide deliberate faults and candidate repairs as patch files beside the exercise README. Keep replacement implementations out of the instructions.
Link each patch and explain how to apply, verify and reverse it from the lab root while preserving student edits.

- `change.patch` applies to the working baseline. It may introduce a regression or add new functionality that contains a bug.
  State the intended behavior, including any new requirements.
- `candidate-a.patch`, `candidate-b.patch` and subsequent candidates each apply to the same changed state with identical data.
  Test each candidate separately. A repair must preserve all required behavior, so reverting the change only works if it also preserves any required new functionality.

### Switching candidates

Reverse the active candidate before applying another. This leaves `change.patch` in effect.
Reversing a patch only changes files. Explain how to restore any data the checks modify and when to rebuild or restart the application.
If a patch fails or student edits could be lost, stop and use a separate clean checkout. Keep the original checkout and saved evidence.

### Worked example — Compare two candidates

Run each group separately from the student repository root. Start with a clean checkout and the exercise’s starting data.
The commands use Lab 07, Exercise 4. Substitute the directory for your exercise.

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
Before publication, [verify every patch in the student release](design/delivery/lab-lifecycle.md#prepare-and-publish-a-lab).

## Lab-owned Nickel specifications

The [public fixture](design/helpers/fixtures/lab-07/lab/lab.ncl) shows how to author a lab in the course checkout.
For Labs 01–10, list local IDs in recommended order in `lab/lab.ncl`, for example `exercises = ["EX-01", "EX-02"]`.
The lab owns its environment, software requirements, stack, total time and shared routine.
Each `exercise.ncl` owns its minutes, student instructions and teaching material.
Weekly plans reference the lab by `lab_id`. Reports and student pages read the same schedule.

For a draft, use the [draft contract](design/labs/draft.ncl) and set `draft = true`.
Drafts generate preview pages and cannot be staged for release.
When the exercise is ready, remove the draft field and complete the full contract below.

1. Import the [lab contract](design/labs/lab.ncl) and [registry](design/registry.ncl) in `lab/lab.ncl`.
   In a pinned checkout, use `../../../design/labs/lab.ncl` and `../../../design/registry.ncl` from `lab/lab.ncl`.
   Exercise specs need two more `../` segments.
   Give the lab a stable `LAB-NN` ID, describe its environment and list its stack.
   List each exercise ID once.
2. Put each [exercise spec](design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl) in `lab/exercises/exercise-NN/exercise.ncl`.
   Match its `EX-NN` ID to the directory and keep it through title or schedule changes.
   Use the [exercise contract](design/labs/exercise.ncl). Put publishable instructions in `student` and private evidence in `instructor`.
3. List prior concepts, principles and competencies in the exercise’s `requires`. Give each activity one ordered list of [expected operations](design/helpers/README.md#activity-operations) with the learning needed, introduced or practised at each step.
   List named outcome bindings from the [weekly plan](design/helpers/README.md#detailed-lab-plans) in each activity’s `outcomes`. The course loader resolves these references when it assembles the plan.
   Record teaching roles, support and estimated minutes. An activity’s `requires` names earlier activities in the same exercise.
4. When activities are defined, their minutes must add up to the exercise budget.
   Add all exercise budgets and `routine_minutes` to get the lab total.
   Reserve 80 minutes for the shared routine or use zero when the exercises cover the full session.

> **Example — Lecture Polls.**
> The fixture runs FastAPI and PostgreSQL. Students need the composite key concept to predict the rows.
> They use psql for the read-only query. Both `stack` and `operations[].tools` use the same tool registry.
> Refer to the prediction as `LAB-07/EX-03/predict` outside the lab. Another lab can have its own `EX-03`.

From the course root, validate the fixture and list its qualified IDs.
Replace `design/helpers/fixtures/lab-07` with a lab checkout that uses these contracts to validate its scheduled exercises.

```sh
python3 -B design/helpers/labs.py design/helpers/fixtures/lab-07
python3 -B design/helpers/test_labs.py
```

## Generate and stage student instructions

Edit `student.title` and the ordered `student.sections` in each scheduled `exercise.ncl`.
Write the prompts, commands and requests for evidence as Markdown in each section’s `text`.
Resolve links from the exercise directory.
Keep answers, grading criteria and teaching notes outside `student`.
Review the rendered text for accidental disclosures before publishing.

For all ten [lab directories](#instructor-checkout), run these commands from the course root with Nickel available.

```sh
for lab in labs/lab-??; do
  python3 -B design/helpers/render_lab_readmes.py "$lab" || break
  python3 -B design/helpers/render_lab_readmes.py "$lab" --check || break
done
```

For one lab, set `lab` to its checkout or the public fixture.
Generate and commit the READMEs alongside the specs in that repository.
Run the second command before publication to detect missing or changed output without rewriting it.

```sh
lab=design/helpers/fixtures/lab-07
python3 -B design/helpers/render_lab_readmes.py "$lab"
python3 -B design/helpers/render_lab_readmes.py "$lab" --check
```

To prepare a [student release](design/delivery/lab-lifecycle.md#prepare-and-publish-a-lab), choose a new directory outside the private checkout.
The renderer checks the READMEs and copies them with their original paths.
Repeat `--include` for each reviewed file students need, including the root README, application, scripts, patches and fixtures.
Directories, symlinks and Nickel sources are rejected.
Review every included file for staff material.

### Worked example — Trace a changed choice

Stage the fixture and run the first exercise from the student directory.

```sh
release="$(mktemp -d)/lab-07"
python3 -B design/helpers/render_lab_readmes.py "$lab" --release "$release" \
  --include lab/exercises/exercise-01/events.csv
(cd "$release/lab/exercises/exercise-01" && cat README.md && cat events.csv)
```

Students need only the published files and the tools listed in their lab instructions.
The fixture illustrates publication and assumes a separate seeded PostgreSQL database for the second exercise.

## Instructor checkout

With read access to [the private labs repository](https://github.com/inno-s27-set/labs), run these commands from the course root after cloning or changing course revisions.

```sh
git submodule update --init --checkout -- labs
git submodule status -- labs
```

The explicit `--checkout` overrides `update = none` and checks out the recorded commit with a detached HEAD.
A leading space confirms the pin. A `+` means the checkout differs from the course revision.
Create a branch in `labs/` before editing.
Push the private commit before staging the new course pin with `git add labs`.
Keep extra checkouts and published clones under the course’s ignored `.scratch/` directory.

When switching from the old ten-submodule layout, use a fresh course clone.
Keep the old checkout until you have accounted for local branches, edits and untracked files.

## Selective corrections

Each lab owns its copy.
Review the correction in the source directory and decide which other labs need it.
From the private repository root, set `source_lab` and `target_lab` to the two directory names, `record` to the lab-relative file and `old` and `new` to the source revisions.

```sh
git status --short
patch=$(mktemp)
git diff "$old" "$new" -- "$source_lab/$record" > "$patch"
cat "$patch"
git apply --check -p2 --directory="$target_lab" "$patch"
```

For a clean target and a relevant correction, run `git apply -p2 --directory="$target_lab" "$patch"`.
Review the result with `git diff -- "$target_lab/$record"`.
Preserve deliberate differences and test each affected lab before publication.
