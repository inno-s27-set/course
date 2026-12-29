<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-03/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 3 · PLAN-03

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-03//EX-01

1. Start the recovery environment · 5 min

Directory in the pinned lab · `lab-03/lab/exercises/exercise-01`

- ACT@LAB-03//EX-01//baseline · 5 min — Restore the recovery fixture with PostgreSQL running.
  Seed Ada’s A in poll 31 once and verify it through a separate lookup.
  Supply the faulty snapshot, reversible mount patch and isolated rehearsal in `lab-03/check.sh`.

### EX@LAB-03//EX-02

2. Recover a stalled save · 10 min

Directory in the pinned lab · `lab-03/lab/exercises/exercise-02`

- ACT@LAB-03//EX-02//recover · 10 min — Record both IDs, uptimes and Ada’s vote before reproducing the timeout.
  Identify the project and service with `docker compose ps` and inspect recent service logs.
  Stop and start only the application normally.
  Retry the supplied curl save and verify the original record and database uptime.

### EX@LAB-03//EX-03

3. Compare restart and replacement · 35 min

Directory in the pinned lab · `lab-03/lab/exercises/exercise-03`

- ACT@LAB-03//EX-03//compare · 35 min — Predict what survives each test.
  Preserve logs, IDs, uptime and lookup output before replacement or reset.
  Restart the database, then replace it.
  Compare image IDs, container IDs and startup logs and look up the same vote after each step.
  Inspect the mounts and trace the write to `/data` outside the mount at `/backup`.
  Compare the [named volume](../../../../wiki/containers/storage.md#named-volume) and [mount](../../../../wiki/containers/storage.md#container-mount) with the write path.
  Predict what [restart preserves](../../../../wiki/containers/storage.md#restart-preserves-writable-layer) and when [replacement reuses data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data).
  Require exit 0 for a choice or `absent` and exit 2 for failed access.

### EX@LAB-03//EX-04

4. Verify the storage repair · 50 min

Directory in the pinned lab · `lab-03/lab/exercises/exercise-04`

- ACT@LAB-03//EX-04//repair · 50 min — Apply the supplied patch mounting `records` at `/data` and check the Git diff.
  Recreate only PostgreSQL, verify the mount and confirm the old vote is still absent.
  Save a fresh vote locally, replace only the database and verify the same record and volume.
  Predict the result with an empty volume, change the source and reattach the first one.
  Use `./poll deploy LAPTOP_SHA`, verify the patched staging revision and repeat both tests with a fresh staging vote.
  Explain the scope of deployment and explicit reset.
  Start staging independently with an empty project-local `records` volume at `/data`.
  Record platform, revision, observations and elapsed time separately for laptop and staging.
  Rehearse on the university network with two CPUs and 4 GB on the VM.

## Other requirements

- Lecture · isolate — Project the supplied timeline.
- Lecture · layers — Use annotated diagrams of two containers and a named volume.
- Lecture · predict-storage — Use paper diagrams and lookup transcripts.
- Lecture · predict-source — Use printed mount sources and lookup results.
- Check · CHECK@QUIZ-03//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-03//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-03//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-03//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-03//q5 — Use the printed alternatives.

## Gaps and verification

- Software behavior remains unverified in this brief.
  Check behavior on the pinned build.
