{
  key = "reconcile-metric",
  title = "Reconcile a metric with its source records",
  status = "proposed",
  description = "The student can check whether an aggregate counts the events or entities named in a claim.",
  rationale = m%"
    A team can apply a threshold correctly and still overstate customer impact by counting several messages for one failure.
    See the [observability example](../../delivery/evaluate-evidence.md#guidance-in-week-9).
  "%,
  indicators-order = ["match-population", "group-records", "recompute-metric"],
  indicators = {
    match-population = {
      action = "Match source records to the claim",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use marked dashboard filters to explain which records belong in the count.",
          evidence = "Environment, time window and filters with an included and excluded record.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed claim, select the matching records and justify the boundaries.",
          evidence = "A reproducible filter and reasons for including or excluding boundary records.",
        },
        advanced = {
          tools = [],
          performance = "When time zones or interval endpoints differ, normalize the window and explain any uncertain membership.",
          evidence = "Converted boundaries and records whose inclusion depends on the convention.",
        },
      },
    },
    group-records = {
      action = "Group records by the claimed counting unit",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Using a supplied identifier, explain why repeated events may count once.",
          evidence = "A grouping showing events and distinct entities.",
        },
        intermediate = {
          tools = [],
          performance = "For a different metric, choose the grouping key and justify how it represents the claimed unit.",
          evidence = "A counting unit, key and grouped source records.",
        },
        advanced = {
          tools = [],
          performance = "When identifiers repeat across environments, refine the key and explain which records still lack a reliable identity.",
          evidence = "Revised groups, a resolved collision and any ambiguous records.",
        },
      },
    },
    recompute-metric = {
      action = "Recompute and explain the reported value",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow a supplied calculation and explain how a marked duplicate affects the dashboard comparison.",
          evidence = "A recomputed count and the duplicate’s contribution to the difference.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed snapshot, choose a calculation and account for the difference or agreement with the claim.",
          evidence = "A reproducible calculation, reported value and record-level explanation of the comparison.",
        },
        advanced = {
          tools = [],
          performance = "When records may be missing, bound the count where possible and explain which discrepancy remains unexplained.",
          evidence = "A verified subtotal, a bound on missing records or a reason no bound is possible, and the resulting limits on the comparison.",
        },
      },
    },
  },
} | (import "../competency.ncl")
