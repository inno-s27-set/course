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
Use Exercise 1 to run and verify the lab environment. State what students should observe before continuing and include setup in the investigation budget.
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

The course [exercise record](design/exercises/README.md#adding-records) points to this directory at the pinned lab revision.
In its README, identify the software version students run and explain how to reproduce each state.
Link shared code and setup where useful. Specify any extra fixtures, patches or local replay, what to observe and how to reset and verify the starting state.
Keep lecture-only fixtures with the demonstration and grading cases with the assessment or checker.

Each exercise starts from the lab's working baseline without requiring patches from another exercise.
In its README, describe the starting data and how to reproduce it.
When an exercise uses patches, link to them and explain how to apply, verify and reset them from the lab root while preserving student edits.

- `change.patch` applies to the working baseline. It may introduce a regression or add new functionality that contains a bug.
  State the intended behavior, including any new requirements.
- `candidate-a.patch`, `candidate-b.patch` and subsequent candidates each apply to a fresh copy of the same changed state with identical data.
  Test each candidate separately. A repair must preserve all required behavior, so reverting the change only works if it also preserves any required new functionality.

## Lab-owned Nickel specifications

The [public fixture](design/helpers/fixtures/lab-07/lab/lab.ncl) shows how to author a lab in the course checkout.
For Labs 01–10, edit the weekly lab tasks, time budgets and software requirements in `labs/lab-NN/lab/plan.ncl`.
The corresponding course plan imports that record for instructor reports.
The private `lab/lab.ncl` connects those budgets to local exercise IDs.
Labs 03 and 04 keep detailed requirements for the second investigation in `lab/investigation.ncl`.
The course catalog imports these records and the three Lab 07 exercise specs to preserve existing report IDs.

For a draft, use the [draft contract](design/labs/draft.ncl) and list its ID in a schedule entry such as `{ drafts = ["EX-01", "EX-02"], minutes = 70 }`.
The [group helper](design/labs/draft_group.ncl) adds the selected task budgets once.
Drafts generate preview pages and cannot be staged for release.
When the exercise is ready, replace its draft allocation with an individual allocation and complete the full contract below.

1. Import the [lab contract](design/labs/lab.ncl) and [registry](design/registry.ncl) in `lab/lab.ncl`.
   In a pinned checkout, use `../../../design/labs/lab.ncl` and `../../../design/registry.ncl` from `lab/lab.ncl`.
   Exercise specs need two more `../` segments.
   Give the lab a stable `LAB-NN` ID, describe its environment and list its stack.
   Order investigations and their schedules as students encounter them.
   Each schedule entry is a standalone activity or an exercise ID with allocated minutes.
2. Put each [exercise spec](design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl) in `lab/exercises/exercise-NN/exercise.ncl`.
   Match its `EX-NN` ID to the directory and keep it through title or schedule changes.
   Use the [exercise contract](design/labs/exercise.ncl). Put publishable instructions in `student` and private evidence in `instructor`.
3. List prior concepts, principles and competencies in the exercise’s `requires`. Give each activity one ordered list of [expected operations](design/helpers/README.md#activity-operations) with the learning needed, introduced or practised at each step.
   Give each activity local outcome IDs and record teaching roles, support and estimated minutes.
   Standalone activities use the lab’s outcomes.
   On activities and outcomes, `requires` names earlier entries of the same kind in the same scope.
4. Add the scheduled minutes within each investigation, then add the investigation budgets and `routine_minutes` to get the lab total.
   Count each allocation once. Exercise estimates can differ from the time reserved for practice and help.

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
