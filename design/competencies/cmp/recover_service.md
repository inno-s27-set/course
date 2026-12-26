<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/recover_service.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:recover_service · Recover one service without losing state

## Expected performance

Given a transient failure on a disposable instance, the student can restore the affected service while preserving an unaffected dependency and its data.

## Observable evidence

- Record the symptom, service status, database uptime and a distinctive saved vote before intervention.
- Select the affected service from the evidence and explain the scope of the recovery operation.
- Replay the request, check database continuity and retrieve the same vote by identity and value.

## Practice and individual evidence

- **Lab practice.**
  Restart a hung poll API while the database stays healthy.
- **Possible individual demonstration.**
  On a second instance with a stalled web service and a responsive API, choose the service to restart.
  Verify the page, database uptime and a fresh vote saved before the fault.
- **Passing minimum.**
  None proposed for this target.
  The exam can end with a verified patch and no operational recovery.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

Use [reachability probes](localize_reachability_failure.md) and [stored state](inspect_stored_state.md) to verify the result.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a disposable stack, service map, prepared probes, read-only lookup and restart instructions.

## Why it matters

A demo can come back online after a full reset while the customer’s original data has disappeared.
See the [containers example](../../plans/plan/PLAN-03/README.md#instructor-guide).
