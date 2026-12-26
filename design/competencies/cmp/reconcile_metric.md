<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/reconcile_metric.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:reconcile_metric · Reconcile a metric with its source records

## Expected performance

The student can check whether an aggregate counts the events or entities named in a claim.

## Why it matters

A team can apply a threshold correctly and still overstate customer impact by counting several messages for one failure.
See the [observability example](../../plans/observability.md#proposed-lab-and-individual-evidence).

## Observable evidence

- Match the environment, time interval and filters to the claim.
- Identify the counting unit and group the underlying records by the relevant identifier.
- Recompute the value, explain any discrepancy and state what missing records would leave uncertain.
