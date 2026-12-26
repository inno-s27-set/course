{
  id = "CMP:reproduce_discrepancy",
  key = "reproduce_discrepancy",
  title = "Reproduce a discrepancy",
  status = "current",
  expected_performance = "Given a report of unexpected behavior, the student can show when the system departs from a requirement.",
  rationale = "During a customer trial, a teammate needs a repeatable example to investigate a report and a working case to check for regressions.",
  observable_evidence = [
    "State the expected result and identify the requirement that supports it.",
    "Record the starting state, input and observed result so a colleague can reproduce the symptom.",
    "Find a nearby case that works and explain what changed between the two cases.",
  ],
} | (import "../competency.ncl")
