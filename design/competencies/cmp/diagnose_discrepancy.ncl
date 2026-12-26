{
  id = "CMP:diagnose_discrepancy",
  key = "diagnose_discrepancy",
  title = "Diagnose the cause of a discrepancy",
  status = "current",
  expected_performance = "The student can explain how a fault causes the observed symptom and why the evidence favors that explanation.",
  observable_evidence = [
    "Give two explanations that fit the symptom alone, even if the cause is already known.",
    "Choose an observation that distinguishes them and predict the result under each explanation.",
    "Match observations for the same input across a boundary and explain how the fault produces the symptom and why the comparison case works.",
    "State what result would undermine the preferred explanation.",
  ],
  lab_practice = m%"
    Contrast a lost write with a counting error.
    Predict the stored choice in each case.
  "%,
  exam = {
    coverage = "Required",
    summary = "Competing predictions and causal explanation",
    area = "Investigation",
    individual_evidence = m%"
      Report two causes, their distinct predictions and the observation that favors one.
      Explain the faulty operation and why the comparison works.
    "%,
    minimum = m%"
      The mechanism must account for both cases.
      Students may cite the patch that revealed the cause.
      Assess how the evidence distinguishes the explanations without requiring original hypotheses or a particular order of discovery.
    "%,
  },
  dependencies = "[Reproduction](reproduce_discrepancy.md) and [tracing](trace_behavior.md).",
  permitted_support = "See the [shared conditions for independent work](../README.md#conditions-for-independent-work).",
  rationale = m%"
    During maintenance, the same symptom can originate in different components.
    A diagnosis helps the team decide where a change belongs.
  "%,
} | (import "../competency.ncl")
