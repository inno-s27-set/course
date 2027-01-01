# Lab lifecycle

Start with the [ownership rules and authoring conventions](README.md#ownership).
A lab can have several releases.
Each release identifies the exact files published for students.
Several groups can use the same release in separate teaching sessions.

## Instructor checkout

Weekly plan validation and report generation require the pinned labs checkout.
With read access to [the private labs repository](https://github.com/inno-s27-set/labs), run these commands from the course root after cloning or changing course revisions.

```sh
git submodule update --init --checkout -- labs
git submodule status -- labs
```

The explicit `--checkout` overrides `update = none` and checks out the recorded commit with a detached HEAD.
A leading space confirms the pin.
A `+` means the checkout differs from the course revision.
Create a branch in `labs/` before editing.
Push the private commit before staging the new course pin with `git add labs`.
Keep extra checkouts and published clones under the course’s ignored `.scratch/` directory.

When switching from the old ten-submodule layout, use a fresh course clone.
Keep the old checkout until you have accounted for local branches, edits and untracked files.

## Repository isolation

The private source directory `lab-NN` supplies the lab ID `LAB-NN`, where `NN` is the two-digit [week number](../constraints/con/course-workload.md).
When publishing a lab, use a separate repository named `inno-s27-set/inno-s27-set-lab-NN` so student forks retain the course and semester.
Each student forks that lab's repository and works in their own fork.
Each lab ships a runnable version of the code needed for that investigation.
Record each [exercise ID](../helpers/README.md#schedule-an-exercise) and directory alongside the release revisions.
Identify the baseline and any patches needed to reproduce each exercise in that directory.
Include only the layers the investigation needs.
Start from a tested baseline and allow fixes between lab releases.
Record any deliberate fault and its expected symptom separately from baseline behavior.
Previous forks retain student work and review history.
A student can start any lab without completing the preceding one.

Separate published repositories let instructors fix a published lab while preparing a later one.
The tradeoff is repeated setup for students and potential drift across copies for instructors.
A shared student repository with branches would require students to select the correct starting branch and manage earlier changes on a protected main branch.

## Design and implement exercises

Use the relevant indicator descriptors and task conditions to choose the evidence students should produce.
Define the [exercise layout](README.md#exercise-layout) and [Nickel specifications](README.md#lab-owned-nickel-specifications).
Preview drafts while developing the software.
Before release, complete each exercise and verify its starting state independently.
Follow the [environment guidance](../delivery/lab-lifecycle.md) for setup and staging.

## Generate and stage student instructions

Write the shared `intro` and any `setup`, `evidence` and `closing` instructions in [the lab specification](README.md#lab-owned-nickel-specifications).
The directory name supplies the lab number for both pages.
Edit `student.title` and the ordered `student.sections` in each scheduled `exercise.ncl`.
Write the prompts, commands and requests for evidence as Markdown in each section’s `text`.
Resolve links from the exercise directory.
The renderer appends each question’s `prompt` in checkpoint order after the last section.
Keep answers, grading criteria and teaching notes out of all public fields, including student guidance and troubleshooting.
Use the [operation links](README.md#link-instructions-to-operations) to place guidance before a step and troubleshooting after it.
Private steps without a link appear in the TA guide before the next linked step or just before the checkpoint.
Review the rendered text for accidental disclosures before publishing.

For all ten [lab directories](#instructor-checkout), run these commands from the course root with Nickel available.

```sh
for lab in labs/lab-??; do
  uv run python -B design/helpers/render/render_lab_readmes.py "$lab" || break
  uv run python -B design/helpers/render/render_lab_readmes.py "$lab" --check || break
done
```

For one lab, set `lab` to its checkout or the public fixture.
Generate and commit both `README.md` and `TA.md` at the lab root and beside each exercise spec.
Run the second command before publication to detect missing or changed output without rewriting it.

```sh
lab=design/helpers/fixtures/lab-07
uv run python -B design/helpers/render/render_lab_readmes.py "$lab"
uv run python -B design/helpers/render/render_lab_readmes.py "$lab" --check
```

To prepare a [student release](#prepare-and-publish-a-lab), choose a new directory outside the private checkout.
The renderer checks both views and stages only the READMEs at their original paths without the header that names the private Nickel source.
Repeat `--include` for each reviewed file students need, including the application, scripts, patches and fixtures.
Directories, symlinks, Nickel sources and `TA.md` files at any depth are rejected.
Review every included file for staff material.

### Worked example — Trace a changed choice

Stage the fixture and run the first exercise from the student directory.

```sh
release="$(mktemp -d)/lab-07"
uv run python -B design/helpers/render/render_lab_readmes.py "$lab" --release "$release" \
  --include lab/exercises/exercise-01/events.csv
(cd "$release/lab/exercises/exercise-01" && cat README.md && cat events.csv)
```

Students need only the published files and the tools listed in their lab instructions.
The fixture illustrates publication and assumes a separate seeded PostgreSQL database for the second exercise.

## Prepare and publish a lab

Follow the decisions on [self-contained lab directories](../course-decisions/cdr/keep-labs-self-contained.md) and [practice forks](../course-decisions/cdr/use-practice-forks.md).
Use the [instructor checkout](#instructor-checkout) to prepare each lab.

1. Keep every file the investigation needs inside its lab directory.
   Follow the [exercise layout](README.md#exercise-layout) for exercise instructions and optional patches.
2. Prepare the files in that directory and verify working behavior before introducing faults.
3. If a correction also applies elsewhere, [copy it selectively](#selective-corrections) into each affected lab.
   Recheck each affected exercise against its own requirements and expected symptoms.
4. Verify that the private directory and published destination follow the [repository naming convention](#repository-isolation) for the same week.
   When publishing, export only student materials into a standalone repository with one initial commit.
   For labs with Nickel specs, [stage the generated instructions and reviewed files](#generate-and-stage-student-instructions) in a fresh directory.
   For exercises that require Git history, construct the commits students need to inspect.
   Include the working source, deliberate fault changes and every candidate repair together.
   Students may inspect all diffs from the start, including during supervised work.
   Exclude private development history, staff verdicts and marking notes from every published revision.
   Before publishing, run the [patch sequence](README.md#switching-candidates) from the staged student repository root for each exercise that supplies patches.
   Verify that the change applies to the working baseline and reproduces the intended fault.
   Apply each candidate separately and confirm that reversing it restores the exact changed files.
   Finally, reverse the change and verify that the original files and baseline behavior are restored.
5. Keep a private release record with the lab ID, course revision, private repository, directory and exact commit, destination repository and published commit.
   Preserve the source revisions so another instructor can reproduce the export.
   Release tags are optional.
   If used, name them `lab-NN/v1`, `lab-NN/v2` and so on.
   Publish corrections as new commits and record each new source and published revision, preserving the original starting point for existing forks.

## Proposed instructor procedure

- Give each lab its own starting revision, patches, checks, configuration examples, seed data and setup instructions.
  Publish the [complete checks and scoring rules](../assessment/assessment.md#checker-transparency) and verify that the official run uses the same version.
  Pin images and dependencies for each lab.
  A shared mutable image tag could otherwise change several labs at once.
- Check the complete baseline against the supplied regression suite.
  For a deliberately broken lab, confirm the intended symptom, check unaffected journeys and verify that the supplied repair restores expected behavior.
  Start each candidate from the same faulty code, configuration and seed data.
  Reuse the checkout only if you can verify that all three have been restored.
  Otherwise use a fresh copy with a fresh seed.
  Verify the active faults, initial records and target before replaying identical inputs.
  Record actual results against each requirement, even for a patch that simply undoes a change.
  Test reset with a modified student checkout.
  Restore only disposable scenario data and use a fresh copy if switching code could overwrite edits.
  Confirm the original edits and saved evidence survive.
- Test each release from a fresh fork and on a VM previously used for another lab.
  Confirm that the checker selects the intended lab and can distinguish a stale deployment.
- For a correction, identify the affected lab and starting revision.
  Test the correction against both a fresh checkout and an existing student branch.
  Publish instructions for existing forks, which do not receive updates automatically.
  Apply corrections to other labs only after checking their relevance separately.

## Release rehearsals

Release owners verify the published instructions, services and starting data from a fresh fork.
For Lab 01, ship the platform guide, release commit, generated pages, `flake.nix`, `flake.lock`, `tally.py` and `lab/exercises/exercise-03/change.patch`.
Check the A-to-B switch in the pinned shell and test Docker separately.
Time setup and recovery separately on each platform, including downloads and concurrent support demand.

For Lab 02, commit the generated pages, `polls.py`, `check.py`, `lab.py`, `.github/workflows/tally.yml` and `lab/exercises/exercise-02/change.patch` as the working baseline on `main`.
Run `git apply --index lab/exercises/exercise-02/change.patch` and commit the regression separately.
Publish both commits with the fault at the tip and provide its full SHA.
Verify that reversing the patch is the only correction.
Prepare a merged fallback fork with approval and push logs.
Rehearse with two accounts and an SSH-accessible teaching VM with HTTPS routed to loopback port 8002.
Verify branch rules, runner delays, the fallback fork, SSH access, staging URL, proxy routing and reset time.

For Lab 07, time setup, resets, waiting and help as part of TASK-116.
Treat allocations as estimates until verified.

## Conduct and review a session

Follow the [private session routine](../../labs/README.md) and the lab’s generated TA guide.
The [assessment policy](../assessment/assessment.md) governs student evidence.
VM operators follow the [VM lifecycle](../delivery/lab-lifecycle.md#vm-lifecycle) for cleanup.
Release owners review recurring difficulties against the published revision when deciding on corrections.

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
