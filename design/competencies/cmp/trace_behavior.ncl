{
  id = "CMP:trace_behavior",
  key = "trace_behavior",
  title = "Trace system behavior",
  status = "current",
  expected_performance = "Given an input, the student can follow its effects across a relevant boundary in the system.",
  rationale = "A teammate using an architecture diagram needs to connect the responsibilities shown there to what the running system actually does.",
  observable_evidence = [
    "Predict which state will change and where the change should be visible.",
    "Match observations on both sides of the boundary to the same input, such as a request and its database write.",
    "Explain where observed behavior agrees with or departs from the prediction.",
  ],
} | (import "../competency.ncl")
