<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/reconcile-metric.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:reconcile-metric · Reconcile a metric with its source records

## Description

The student can check whether an aggregate counts the events or entities named in a claim.

## Why it matters

A team can apply a threshold correctly and still overstate customer impact by counting several messages for one failure.
See the [observability example](../../delivery/evaluate-evidence.md#guidance-in-week-9).

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Match source records to the claim (`match-population`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use marked dashboard filters to explain which records belong in the count.
  **Evidence.**
  Environment, time window and filters with an included and excluded record.
  **Tools.** None
- **Intermediate.**
  For a changed claim, select the matching records and justify the boundaries.
  **Evidence.**
  A reproducible filter and reasons for including or excluding boundary records.
  **Tools.** None
- **Advanced.**
  When time zones or interval endpoints differ, normalize the window and explain any uncertain membership.
  **Evidence.**
  Converted boundaries and records whose inclusion depends on the convention.
  **Tools.** None

### Group records by the claimed counting unit (`group-records`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Using a supplied identifier, explain why repeated events may count once.
  **Evidence.**
  A grouping showing events and distinct entities.
  **Tools.** None
- **Intermediate.**
  For a different metric, choose the grouping key and justify how it represents the claimed unit.
  **Evidence.**
  A counting unit, key and grouped source records.
  **Tools.** None
- **Advanced.**
  When identifiers repeat across environments, refine the key and explain which records still lack a reliable identity.
  **Evidence.**
  Revised groups, a resolved collision and any ambiguous records.
  **Tools.** None

### Recompute and explain the reported value (`recompute-metric`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow a supplied calculation and explain how a marked duplicate affects the dashboard comparison.
  **Evidence.**
  A recomputed count and the duplicate’s contribution to the difference.
  **Tools.** None
- **Intermediate.**
  For a changed snapshot, choose a calculation and account for the difference or agreement with the claim.
  **Evidence.**
  A reproducible calculation, reported value and record-level explanation of the comparison.
  **Tools.** None
- **Advanced.**
  When records may be missing, bound the count where possible and explain which discrepancy remains unexplained.
  **Evidence.**
  A verified subtotal, a bound on missing records or a reason no bound is possible, and the resulting limits on the comparison.
  **Tools.** None
