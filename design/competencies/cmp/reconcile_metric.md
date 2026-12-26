<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/reconcile_metric.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:reconcile_metric · Reconcile a metric with its source records

## Expected performance

The student can check whether an aggregate counts the events or entities named in a claim.

## Observable evidence

- Match the environment, time interval and filters to the claim.
- Identify the counting unit and group the underlying records by the relevant identifier.
- Recompute the value, explain any discrepancy and state what missing records would leave uncertain.

## Practice and individual evidence

- **Lab practice.**
  Compare two error events for one failed vote request with a dashboard labelled failed requests.
- **Possible individual demonstration.**
  Inspect three error events for two failed requests by one voter.
  Show why the event, request and voter counts differ.
  Explain how an incomplete time window limits the result.
- **Passing minimum.**
  None proposed for this target.
  The exam can supply measurements directly.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

[Tracing behavior](trace_behavior.md) helps match events to their requests.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a dashboard snapshot, a small event list, field definitions and a time window.

## Why it matters

A team can apply a threshold correctly and still overstate customer impact by counting several messages for one failure.
See the [observability example](../../plans/observability.md#proposed-lab-and-individual-evidence).
