{
  id = "CMP:explain_transformation",
  key = "explain_transformation",
  title = "Explain how code transforms an input",
  status = "proposed",
  expected_performance = "Given a short function and a changed input, the student can predict the result and explain which operations produce it.",
  observable_evidence = [
    "Identify the branch or update that determines the result.",
    "Predict the relevant value immediately before and after that operation.",
    "Check the prediction against execution and explain any difference using the source.",
  ],
  lab_practice = "Follow Ana’s first vote and her switch through the loop that counts votes.",
  exam = {
    coverage = "Not required",
    summary = "Predicting a value through code",
    individual_evidence = "For a different vote sequence, identify the executed assignment and explain its effect on the voter entry and final counts.",
    minimum = m%"
      None proposed for this target.
      A trace across components can satisfy [CMP:trace_behavior](trace_behavior.md) without showing how the student reads a loop.
    "%,
  },
  dependencies = "None within SET.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a short Python function, a runnable example and a reference for loops and dictionaries.
  "%,
  rationale = "A reviewer can explain the effect of changing an assignment even when the current program behaves correctly.",
} | (import "../competency.ncl")
