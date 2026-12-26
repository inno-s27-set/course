{
  id = "CMP:judge_compliance",
  key = "judge_compliance",
  title = "Judge compliance with supplied quality criteria",
  status = "proposed",
  expected_performance = "Given a scenario, starting state, metric and acceptance threshold, the student can decide whether the observed system meets the criterion under the stated conditions.",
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
  lab_practice = m%"
    Check vote counts and latency separately.
    Decide when to leave a compliant build unchanged.
  "%,
  exam = {
    coverage = "Required",
    summary = "Verdicts against supplied criteria",
    area = "Evaluation",
    individual_evidence = m%"
      Report the conditions, expected and measured values and verdict for each mandatory criterion.
      Explain what the measurements leave open.
    "%,
    minimum = m%"
      Support acceptance of the selected repair against every mandatory criterion.
      An unknown mandatory result leaves acceptance unresolved.
      A repair case need not test the decision to leave a system unchanged.
    "%,
  },
  dependencies = m%"
    None within SET.
    Students can evaluate ordinary behavior without first finding a fault.
  "%,
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply reset instructions, a working check and a syntax reference.
    The student independently selects the observations and explains how they support each verdict.
  "%,
  rationale = "A reviewer can accept a change for a specified workload while leaving performance at higher loads open.",
} | (import "../competency.ncl")
