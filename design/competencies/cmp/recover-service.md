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
See the [containers example](../../plans/plan/PLAN-03/README.md#activity-schedule).

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Establish a recovery baseline (`capture-baseline`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the supplied probes to explain what must be preserved before intervention.
  **Evidence.**
  The symptom, service status, database uptime and a saved vote’s identity and value.
- **Intermediate.**
  For a different failure, choose a distinctive vote and justify the baseline observations needed to detect disruption.
  **Evidence.**
  Pre-recovery request result, service status, uptime and a uniquely identified vote with its value.
- **Advanced.**
  When status probes disagree, align observations in time and explain which continuity claims the baseline can support.
  **Evidence.**
  Timed symptoms, status readings, database uptime, a vote reference and any baseline gaps.

### Limit recovery to the affected service (`isolate-restart`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a marked service map to explain and perform the supplied single-service restart.
  **Evidence.**
  The chosen service, restart operation and unaffected dependency.
- **Intermediate.**
  For a changed symptom, use status evidence to select and restart only the affected service and justify the scope.
  **Evidence.**
  Probe results, the targeted operation and a reason to leave the database running.
- **Advanced.**
  When multiple services appear unhealthy, separate dependent symptoms and explain when to defer a restart.
  **Evidence.**
  A bounded intervention or deferral supported by dependency evidence and unresolved risks.

### Verify recovery and state continuity (`verify-recovery`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the replay checklist and explain how each observation compares with the baseline.
  **Evidence.**
  Request result, database uptime comparison and the same vote by identity and value.
- **Intermediate.**
  After a different restart, choose and justify checks for restored behavior, uninterrupted database service and retained data.
  **Evidence.**
  A successful or failed replay, elapsed time versus uptime and a matched vote lookup.
- **Advanced.**
  When the request succeeds despite a reset uptime, reconcile the checks and explain what survived and what cannot be claimed.
  **Evidence.**
  Separate verdicts for availability, database continuity and vote preservation with evidence for each.

### Restart or recreate the selected container and verify its lifecycle (`change-container`)

**Example interfaces** TOOL@TOPIC:containers/storage//docker-compose

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the specified operation and explain whether it replaced the instance.
  **Evidence.**
  Show both services’ IDs and start times before and after.
- **Intermediate.**
  Choose an operation for a changed configuration.
  **Evidence.**
  Justify it with the effective setting, identity transition and unaffected service’s start time.
- **Advanced.**
  Investigate unexpected dependency restarts.
  **Evidence.**
  Reconstruct affected instances from timestamps, events and IDs and identify gaps in continuity evidence.

### Identify the live storage backing a service’s write path (`inspect-mount`)

**Example interfaces** TOOL@TOPIC:containers/storage//docker-compose

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Inspect the supplied instance and explain whether its mount covers the write path.
  **Evidence.**
  Show instance ID, source, destination and write directory.
- **Intermediate.**
  Choose among mounts after a source change.
  **Evidence.**
  Justify the active store with resolved paths, the live source and a keyed readback.
- **Advanced.**
  Reconcile conflicting declarations and live mounts across replacements.
  **Evidence.**
  Align source history with instance IDs and readbacks and explain which missing data may still exist elsewhere.
