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

### Restart or recreate the selected container and verify its lifecycle (`change-container`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Run the supplied Docker Compose operation for one service and explain whether it restarted or replaced the container.
  **Evidence.**
  Show the command and compare both services’ IDs and start times before and after. Distinguish a new start time on the same ID from a new ID.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`
- **Intermediate.**
  Choose and run a Docker Compose restart or recreation for a changed setting.
  **Evidence.**
  Justify it with the effective setting, identity transition and unaffected service’s start time.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`
- **Advanced.**
  Adapt the Docker Compose command to limit unexpected dependency restarts and verify its effect.
  **Evidence.**
  Show the revised command. Reconstruct affected instances from timestamps, events and IDs and identify gaps in continuity evidence.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`

### Identify the live storage backing a service’s write path (`inspect-mount`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Run the supplied inspection, match the service in docker compose ps to the live docker inspect readings and explain whether its mount covers the write path.
  **Evidence.**
  Show the service-to-ID lookup and the live mount source and destination alongside the write directory.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`, `TOOL@TOPIC:containers/storage//docker`
- **Intermediate.**
  After a source change, resolve the current container in Docker Compose and use docker inspect to identify which mount receives writes.
  **Evidence.**
  Justify the active store with resolved paths, the live source and a keyed readback.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`, `TOOL@TOPIC:containers/storage//docker`
- **Advanced.**
  Reconcile the effective Docker Compose configuration with docker inspect readings across replacements.
  **Evidence.**
  Align source history with instance IDs and readbacks and explain which missing data may still exist elsewhere.
  **Tools.** `TOOL@TOPIC:containers/storage//docker-compose`, `TOOL@TOPIC:containers/storage//docker`
