{
  id = "CMP:explain_transformation",
  key = "explain_transformation",
  title = "Explain how code transforms an input",
  status = "proposed",
  expected_performance = "Given a short function and a changed input, the student can predict the result and explain which operations produce it.",
  rationale = "A reviewer can explain the effect of changing an assignment even when the current program behaves correctly.",
  observable_evidence = [
    "Identify the branch or update that determines the result.",
    "Predict the relevant value immediately before and after that operation.",
    "Check the prediction against execution and explain any difference using the source.",
  ],
} | (import "../competency.ncl")
