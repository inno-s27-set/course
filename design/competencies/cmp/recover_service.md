<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/recover_service.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:recover_service · Recover one service without losing state

## Expected performance

Given a transient failure on a disposable instance, the student can restore the affected service while preserving an unaffected dependency and its data.

## Why it matters

A demo can come back online after a full reset while the customer’s original data has disappeared.
See the [containers example](../../plans/plan/PLAN-03/README.md#instructor-guide).

## Observable evidence

- Record the symptom, service status, database uptime and a distinctive saved vote before intervention.
- Select the affected service from the evidence and explain the scope of the recovery operation.
- Replay the request, check database continuity and retrieve the same vote by identity and value.
