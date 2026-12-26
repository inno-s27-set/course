<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-03/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 3 · Votes disappear when a container is replaced

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-03//EX-01

1. Start the recovery environment · 5 min

Draft exercise.
No implementation available.

- ACT@LAB-03//EX-01//baseline · 5 min — Start the project and verify Ada’s A in poll 31.

**Required capabilities**

- CAP@LAB-03//EX-01//seed — Supply a healthy Compose project with Ada’s A in poll 31 and a keyed lookup.

### EX@LAB-03//EX-02

2. Recover a stalled save · 10 min

Draft exercise.
No implementation available.

- ACT@LAB-03//EX-02//recover · 10 min — Record both IDs, uptimes and Ada’s vote before reproducing the timeout.
  Identify the project and service with `docker compose ps` and inspect recent service logs.
  Stop and start only the application normally.
  Retry the supplied curl save and verify the original record and database uptime.

**Required capabilities**

- CAP@LAB-03//EX-02//baseline — In a disposable local Compose project start with empty records at /backup and no mount covering /data.
  Seed poll 31 with Ada’s A.
  Capture IDs, uptimes and a successful lookup.
  Inject a one-shot application hang on Bo’s B save.
  Log the timeout.
  Normal application stop and start resets its uptime.
  Retry must save B while PostgreSQL keeps its ID, uninterrupted uptime and Ada’s A.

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

**Required capabilities**

- CAP@LAB-03//EX-03//lookup — Save a distinctive vote and read the latest choice by poll and voter after each intervention.
  Distinguish successful absence from an access error with no value.
  Supply probes without exposing SQL, schema or accounts.
- CAP@LAB-03//EX-03//replace — Replace only PostgreSQL with the same configuration and a fresh writable layer.
  Only its ID changes and its uptime resets.
  After readiness (31, Ada) is absent.
  A separate unavailable-storage probe for the same key fails without changing the project.
- CAP@LAB-03//EX-03//restart — From the healthy seed, restart only PostgreSQL.
  Its uptime resets with the same ID.
  After readiness (31, Ada) still returns A.
  Application ID and uptime continue.

### EX@LAB-03//EX-04

4. Verify the storage repair · 50 min

Draft exercise.
No implementation available.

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

**Required capabilities**

- CAP@LAB-03//EX-04//lookup — Save a distinctive vote and read the latest choice by poll and voter after each intervention.
  Distinguish successful absence from an access error with no value.
  Supply probes without exposing SQL, schema or accounts.
- CAP@LAB-03//EX-04//path — Expose effective PostgreSQL writes at /data, initially uncovered even by implicit volumes.
  Inspect the project’s records source at /backup.
  Patch it to /data and recreate PostgreSQL.
  The discarded vote stays absent locally.
- CAP@LAB-03//EX-04//retain — Save B for Ada in poll 32 locally, then repeat the full repaired comparison on independent staging.
  After database replacement with records at /data, verify B and the same source.
  With empty spare at /data verify absence, then reattach records and retrieve B.
  Each replacement changes the database ID and resets its uptime while application ID and uptime continue.

## Other requirements

- Save evidence and edits before resetting.
  Restore the local recovery fixture.
  Start staging separately with the patched revision, healthy application and empty project-local records at /data.
  Verify serving revisions and preserve both volumes during comparisons.
- The pilot lacks an executable keyed lookup.
  Choose exit codes, the failure control and the replacement command.
  Rehearse all container and mount checks as a student.
  Record platform, revision, observations and time separately for laptop and staging.
- Lecture · isolate — Project the supplied timeline.
- Lecture · layers — Use annotated diagrams of two containers and a named volume.
- Lecture · predict-storage — Use paper diagrams and lookup transcripts.
- Lecture · predict-source — Use printed mount sources and lookup results.
- Check · CHECK@LAB-03//EX-02//recovery-demo — In a disposable local Compose project start with empty records at /backup and no mount covering /data.
  Seed poll 31 with Ada’s A.
  Capture IDs, uptimes and a successful lookup.
  Inject a one-shot application hang on Bo’s B save.
  Log the timeout.
  Normal application stop and start resets its uptime.
  Retry must save B while PostgreSQL keeps its ID, uninterrupted uptime and Ada’s A.
- Check · CHECK@LAB-03//EX-04//mount-demo — Save B for Ada in poll 32 locally, then repeat the full repaired comparison on independent staging.
  After database replacement with records at /data, verify B and the same source.
  With empty spare at /data verify absence, then reattach records and retrieve B.
  Each replacement changes the database ID and resets its uptime while application ID and uptime continue.

## Gaps and verification

- EX@LAB-03//EX-01 lacks a lab implementation.
- EX@LAB-03//EX-02 lacks a lab implementation.
- EX@LAB-03//EX-03 lacks a lab implementation.
- EX@LAB-03//EX-04 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
