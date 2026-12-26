{
  id = "CMP:reproduce_discrepancy",
  key = "reproduce_discrepancy",
  title = "Reproduce a discrepancy",
  status = "current",
  expected_performance = "Given a report of unexpected behavior, the student can show when the system departs from a requirement.",
  observable_evidence = [
    "State the expected result and identify the requirement that supports it.",
    "Record the starting state, input and observed result so a colleague can reproduce the symptom.",
    "Find a nearby case that works and explain what changed between the two cases.",
  ],
  lab_practice = "Replay a vote switch and a vote without a switch on a known build.",
  exam = {
    coverage = "Required",
    summary = "Failure and working comparison",
    area = "Investigation",
    individual_evidence = "Record the initial state, inputs and expected and observed counts for the failure and working comparison in the report.",
    minimum = m%"
      A reproducible pair of cases anchors the diagnosis.
      The report alone cannot show who set up the environment.
    "%,
  },
  dependencies = "None within SET.",
  permitted_support = "See the [shared conditions for independent work](../README.md#conditions-for-independent-work).",
  rationale = "During a customer trial, a teammate needs a repeatable example to investigate a report and a working case to check for regressions.",
} | (import "../competency.ncl")
