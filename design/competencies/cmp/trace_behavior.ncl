{
  id = "CMP:trace_behavior",
  key = "trace_behavior",
  title = "Trace system behavior",
  status = "current",
  expected_performance = "Given an input, the student can follow its effects across a relevant boundary in the system.",
  observable_evidence = [
    "Predict which state will change and where the change should be visible.",
    "Match observations on both sides of the boundary to the same input, such as a request and its database write.",
    "Explain where observed behavior agrees with or departs from the prediction.",
  ],
  lab_practice = "Predict the dictionary entry after a second vote, then follow a request into storage.",
  exam = {
    coverage = "Required",
    summary = "Matched observations across one boundary",
    area = "Investigation",
    individual_evidence = m%"
      Choose a relevant boundary and report values on both sides tied to the same input.
      Explain whether they match the prediction.
    "%,
    minimum = m%"
      The matched observations must help test the explanation.
      A request trace may leave the student’s ability to follow a loop unobserved.
    "%,
  },
  dependencies = m%"
    None within SET.
    Students can practise tracing an ordinary action before investigating a fault.
  "%,
  permitted_support = "See the [shared conditions for independent work](../README.md#conditions-for-independent-work).",
  rationale = "A teammate using an architecture diagram needs to connect the responsibilities shown there to what the running system actually does.",
} | (import "../competency.ncl")
