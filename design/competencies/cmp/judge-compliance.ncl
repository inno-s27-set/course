{
  key = "judge-compliance",
  title = "Judge compliance with supplied quality criteria",
  status = "proposed",
  description = "Given a scenario, starting state, metric and acceptance threshold, the student can decide whether the observed system meets the criterion under the stated conditions.",
  rationale = "A reviewer can accept a change for a specified workload while leaving performance at higher loads open.",
  indicators-order = ["plan-measurement", "judge-observations", "bound-decision"],
  indicators = {
    plan-measurement = {
      action = "Choose a measurement and predict acceptance",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use a marked threshold to explain what to measure and predict an acceptable reading before the run.",
          evidence = "A metric, unit and acceptable range recorded in advance.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed scenario, select the observation for each supplied criterion and justify its expected value before execution.",
          evidence = "A measurement plan linking conditions and metrics to predicted limits.",
        },
        advanced = {
          tools = [],
          performance = "When timing boundaries are ambiguous, compare interpretations and explain which predictions depend on clarification.",
          evidence = "Alternative start and stop points, predicted ranges and the unresolved definition.",
        },
      },
    },
    judge-observations = {
      action = "Judge each criterion from a run",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Complete a supplied results table and explain the verdict against each threshold.",
          evidence = "Conditions, expected and actual values and a verdict per row.",
        },
        intermediate = {
          tools = [],
          performance = "For a different run, select relevant observations and justify each verdict, including any unresolved criterion.",
          evidence = "A per-criterion comparison tied to the starting state with missing measurements flagged.",
        },
        advanced = {
          tools = [],
          performance = "When repeated observations conflict, apply the supplied aggregation rule and explain which judgments it cannot settle.",
          evidence = "Individual readings, aggregation and qualified verdicts with remaining gaps.",
        },
      },
    },
    bound-decision = {
      action = "Decide whether to leave the system unchanged",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a passing run, explain why it supports keeping the system under those conditions.",
          evidence = "A recommendation tied to the tested fixture and criteria.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed case, justify keeping, changing or deferring a decision using the criterion verdicts.",
          evidence = "A recommendation, decisive observations and the range of conditions examined.",
        },
        advanced = {
          tools = [],
          performance = "When results vary by workload, separate supported decisions and explain where further evidence is needed.",
          evidence = "Workload-specific recommendations and an explicit untested range.",
        },
      },
    },
  },
} | (import "../competency.ncl")
