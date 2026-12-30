<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/recover-service.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:recover-service · Recover one service without losing state

## Description

Given a transient failure on a disposable instance, the student can restore the affected service while preserving an unaffected dependency and its data.

## Why it matters

A demo can come back online after a full reset while the customer’s original data has disappeared.
See the [containers example](../../plans/plan/PLAN-03/activities.md#activity-schedule).

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Establish a recovery baseline (`capture-baseline`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the supplied probes to explain what must be preserved before intervention.
  **Evidence.**
  The symptom, service status, database uptime and a saved vote’s identity and value.
  **Tools.** None
- **Intermediate.**
  For a different failure, choose a distinctive vote and justify the baseline observations needed to detect disruption.
  **Evidence.**
  Pre-recovery request result, service status, uptime and a uniquely identified vote with its value.
  **Tools.** None
- **Advanced.**
  When status probes disagree, align observations in time and explain which continuity claims the baseline can support.
  **Evidence.**
  Timed symptoms, status readings, database uptime, a vote reference and any baseline gaps.
  **Tools.** None

### Limit recovery to the affected service (`isolate-restart`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a marked service map to explain and perform the supplied single-service restart.
  **Evidence.**
  The chosen service, restart operation and unaffected dependency.
  **Tools.** None
- **Intermediate.**
  For a changed symptom, use status evidence to select and restart only the affected service and justify the scope.
  **Evidence.**
  Probe results, the targeted operation and a reason to leave the database running.
  **Tools.** None
- **Advanced.**
  When multiple services appear unhealthy, separate dependent symptoms and explain when to defer a restart.
  **Evidence.**
  A bounded intervention or deferral supported by dependency evidence and unresolved risks.
  **Tools.** None

### Verify recovery and state continuity (`verify-recovery`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the replay checklist and explain how each observation compares with the baseline.
  **Evidence.**
  Request result, database uptime comparison and the same vote by identity and value.
  **Tools.** None
- **Intermediate.**
  After a different restart, choose and justify checks for restored behavior, uninterrupted database service and retained data.
  **Evidence.**
  A successful or failed replay, elapsed time versus uptime and a matched vote lookup.
  **Tools.** None
- **Advanced.**
  When the request succeeds despite a reset uptime, reconcile the checks and explain what survived and what cannot be claimed.
  **Evidence.**
  Separate verdicts for availability, database continuity and vote preservation with evidence for each.
  **Tools.** None

### Control a single service with Docker Compose (`change-container`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Run the supplied Docker Compose restart or stop and start sequence for one service.
  **Evidence.**
  Show the targeted command and the service status or readiness result.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`
- **Intermediate.**
  Choose and execute a Docker Compose restart or recreation for a changed setting.
  **Evidence.**
  Show the selected command and verify the effective setting in the running service.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`
- **Advanced.**
  Adapt Docker Compose recreation to avoid restarting dependencies.
  **Evidence.**
  Show the dependency selection, revised command and resulting service events.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`

### Collect live Docker mount readings (`inspect-mount`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Run the supplied inspection helper and locate the live database container and its Docker mount fields.
  **Evidence.**
  Show the current container ID and the source and destination of each reported mount.
  **Tools.** `TOOL@TOPIC:containers/storage//docker`
- **Intermediate.**
  Select the current Docker container after a replacement and extract its mounts with docker inspect.
  **Evidence.**
  Show the resolved instance, inspection command and mount entries for that instance.
  **Tools.** `TOOL@TOPIC:containers/storage//docker`
- **Advanced.**
  Investigate inconsistent live Docker inspections during repeated replacements.
  **Evidence.**
  Capture timestamped inspections tied to distinct IDs and rule out stale readings by resolving the active ID again.
  **Tools.** `TOOL@TOPIC:containers/storage//docker`

### Distinguish restart from replacement in recorded service data (`compare-instances`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Compare the marked container IDs and start times across two observations.
  **Evidence.**
  Identify an unchanged instance, a later start on the same ID or a replacement ID for each service.
  **Tools.** None
- **Intermediate.**
  Select records that show which service changed during a new intervention.
  **Evidence.**
  Align before and after IDs and start times with the intervention and account for the other service.
  **Tools.** None
- **Advanced.**
  Reconstruct a sequence of changes from incomplete instance records.
  **Evidence.**
  Show ordered ID transitions and time bounds, identifying possible intervening restarts the samples cannot exclude.
  **Tools.** None

### Determine which storage receives a write from recorded paths (`map-write`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Match a supplied write directory to the recorded mount destinations.
  **Evidence.**
  Name the covering source or identify a write to the container layer when no mount covers the path.
  **Tools.** None
- **Intermediate.**
  Compare write paths across replacements that use different sources at one destination.
  **Evidence.**
  Trace each write to its source and explain which earlier data would be hidden.
  **Tools.** None
- **Advanced.**
  Resolve overlapping mount destinations in an incomplete storage history.
  **Evidence.**
  Map writes to the most specific covering paths and identify which source identities still need verification.
  **Tools.** None

### Verify a retried save by key (`retry-save`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Repeat the supplied save and read back the changed and control records.
  **Evidence.**
  Show the retry result and both keys with their resulting values.
  **Tools.** None
- **Intermediate.**
  Choose distinguishing readbacks after retrying a different timed-out save.
  **Evidence.**
  Justify the changed key and control with their values before and after retry.
  **Tools.** None
- **Advanced.**
  Investigate ambiguous retry results with concurrent updates.
  **Evidence.**
  Align attempt IDs and readbacks and state which write cannot be attributed to one attempt.
  **Tools.** None
