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

Draft exercise.
No implementation available.

**Starting conditions**

Save edits and evidence before resetting the disposable local Compose project.
Restore the recovery fixture with PostgreSQL running and Ada’s A in poll 31.

- ACT@LAB-03//EX-01//baseline · 5 min — Start the project and verify Ada’s A in poll 31.

### EX@LAB-03//EX-02

2. Recover a stalled save · 10 min

Draft exercise.
No implementation available.

- ACT@LAB-03//EX-02//recover · 10 min — Record both IDs, uptimes and Ada’s vote before reproducing the timeout.
  Identify the project and service with `docker compose ps` and inspect recent service logs.
  Stop and start only the application normally.
  Retry the supplied curl save and verify the original record and database uptime.

### EX@LAB-03//EX-03

3. Compare restart and replacement · 35 min

Draft exercise.
No implementation available.

**Starting situation**

A vote in a disposable database survives a restart but disappears when the database container is replaced.
A named volume is attached.
The database may be writing elsewhere.

**Goal**

Explain the lost vote.

**Decisions**

Which observations distinguish a restart from a replacement and a missing vote from a failed lookup?
Which storage location receives the write?
Predict what each intervention will preserve.

**Observable result**

Show the same key and value before and after restart, then a successful lookup with no matching vote after replacement.
Use container IDs and mount destinations to show that the original data directory lay in the discarded writable layer.

**Practise**

Inspect the container to distinguish its [writable layer](../../../../wiki/containers/storage.md#container-writable-layer) from a [named volume](../../../../wiki/containers/storage.md#named-volume).
Predict what [restart preserves](../../../../wiki/containers/storage.md#restart-preserves-writable-layer) and when [replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data).

- ACT@LAB-03//EX-03//compare · 35 min — Predict what survives each test.
  Restart the database, then replace it.
  Compare IDs and look up the same vote after each step.
  Inspect the mounts and trace the write to `/data` outside the mount at `/backup`.
  Compare the successful empty result with the supplied failed lookup.

### EX@LAB-03//EX-04

4. Verify the storage repair · 50 min

Draft exercise.
No implementation available.

**Starting conditions**

Start staging separately with the patched revision, a healthy application and an empty project-local `records` volume mounted at `/data`.
Verify the serving revision on each host and preserve both volumes throughout the comparisons.

**Goal**

Verify a mount repair locally and on staging.

**Decisions**

Which storage location receives the write?
Predict what each intervention will preserve.
Decide how to test the repair when the original vote is already gone.

**Observable result**

In each environment, save a fresh vote after the patch.
Show that the database container ID changes on replacement while the volume source and vote stay the same.
Explain why correcting the mount cannot recover the original vote.

**Assume**

Students can apply a supplied patch and deploy a revision.
Review the purpose of a named volume before starting.

**Constraints**

Rehearse on [student laptops](../../../constraints/con/personal-laptops.md) and a [two-CPU, 4 GB staging VM](../../../constraints/con/staging-vm-resources.md) on the [university network](../../../constraints/con/deployment-access.md).
Use a familiar record whose expected value students can predict [without learning another workflow](../../../constraints/con/system-complexity.md).
Keep the lookup and mount change small enough to perform [without AI](../../../constraints/con/feasibility-without-ai.md) within the [exercise budget](../../../constraints/con/investigation-time.md).

**Changed case**

Attach a fresh empty volume at the corrected destination while retaining the original volume.
Predict the lookup result and use the volume source to explain why an absent vote here need not mean the write was lost.

- ACT@LAB-03//EX-04//repair · 50 min — Apply the supplied patch mounting `records` at `/data` and check the Git diff.
  Recreate only PostgreSQL, verify the mount and confirm the old vote is still absent.
  Save a fresh vote locally, replace only the database and verify the same record and volume.
  Predict the result with an empty volume, change the source and reattach the first one.
  Use `./lab deploy`, verify the patched staging revision and repeat both tests with a fresh staging vote.
  Explain what automatic cleanup retains.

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

- EX@LAB-03//EX-01 lacks a lab implementation.
- EX@LAB-03//EX-02 lacks a lab implementation.
- EX@LAB-03//EX-03 lacks a lab implementation.
- EX@LAB-03//EX-04 lacks a lab implementation.
- Software behavior remains unverified in this brief.
  Check behavior on the pinned build.
