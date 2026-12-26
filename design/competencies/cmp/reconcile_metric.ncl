{
  id = "CMP:reconcile_metric",
  key = "reconcile_metric",
  title = "Reconcile a metric with its source records",
  status = "proposed",
  expected_performance = "The student can check whether an aggregate counts the events or entities named in a claim.",
  rationale = m%"
    A team can apply a threshold correctly and still overstate customer impact by counting several messages for one failure.
    See the [observability example](../../plans/observability.md#proposed-lab-and-individual-evidence).
  "%,
  observable_evidence = [
    "Match the environment, time interval and filters to the claim.",
    "Identify the counting unit and group the underlying records by the relevant identifier.",
    "Recompute the value, explain any discrepancy and state what missing records would leave uncertain.",
  ],
} | (import "../competency.ncl")
