{
  id = "CMP:reconcile_metric",
  key = "reconcile_metric",
  title = "Reconcile a metric with its source records",
  status = "proposed",
  expected_performance = "The student can check whether an aggregate counts the events or entities named in a claim.",
  observable_evidence = [
    "Match the environment, time interval and filters to the claim.",
    "Identify the counting unit and group the underlying records by the relevant identifier.",
    "Recompute the value, explain any discrepancy and state what missing records would leave uncertain.",
  ],
  lab_practice = "Compare two error events for one failed vote request with a dashboard labelled failed requests.",
  exam = {
    coverage = "Not required",
    summary = "Checking what a dashboard counts",
    individual_evidence = m%"
      Inspect three error events for two failed requests by one voter.
      Show why the event, request and voter counts differ.
      Explain how an incomplete time window limits the result.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam can supply measurements directly.
    "%,
  },
  dependencies = "[Tracing behavior](trace_behavior.md) helps match events to their requests.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a dashboard snapshot, a small event list, field definitions and a time window.
  "%,
  rationale = m%"
    A team can apply a threshold correctly and still overstate customer impact by counting several messages for one failure.
    See the [observability example](../../plans/observability.md#proposed-lab-and-individual-evidence).
  "%,
} | (import "../competency.ncl")
