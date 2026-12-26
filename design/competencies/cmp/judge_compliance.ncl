{
  id = "CMP:judge_compliance",
  key = "judge_compliance",
  title = "Judge compliance with supplied quality criteria",
  status = "proposed",
  expected_performance = "Given a scenario, starting state, metric and acceptance threshold, the student can decide whether the observed system meets the criterion under the stated conditions.",
  rationale = "A reviewer can accept a change for a specified workload while leaving performance at higher loads open.",
  observable_evidence = [
    "Choose what to measure and predict the acceptable result before running the scenario.",
    m%"
      Record the conditions, expected and observed values and a verdict for each criterion.
      Identify any criterion the observations leave unresolved.
    "%,
    m%"
      Explain when the evidence warrants leaving the system unchanged.
      Limit the conclusion to the conditions examined.
    "%,
  ],
} | (import "../competency.ncl")
