{
  key = "explain-transformation",
  title = "Explain how code transforms an input",
  status = "proposed",
  description = "Given a short function and a changed input, the student can predict the result and explain which operations produce it.",
  rationale = "A reviewer can explain the effect of changing an assignment even when the current program behaves correctly.",
  indicators-order = ["find-operation", "predict-values", "check-execution"],
  indicators = {
    find-operation = {
      action = "Identify the operation that determines the result",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use a marked loop to explain which update sets the final count.",
          evidence = "A source line and the iteration that makes it decisive.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed input, select the controlling branch or update and explain why it runs.",
          evidence = "A branch condition, its value and the operation reached.",
        },
        advanced = {
          tools = [],
          performance = "When several updates overwrite each other, trace which one survives and explain when another would prevail.",
          evidence = "Ordered writes, the surviving value and a condition that changes the decisive write.",
        },
      },
    },
    predict-values = {
      action = "Predict values around an operation",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Complete a supplied trace row and explain the change.",
          evidence = "The value immediately before and after the marked operation and the arithmetic or rule used.",
        },
        intermediate = {
          tools = [],
          performance = "For a different input, choose the relevant iteration and justify the before and after values.",
          evidence = "An identified iteration and a pair of predicted values derived from the source.",
        },
        advanced = {
          tools = [],
          performance = "When two names refer to the same collection, adapt the trace and explain which predictions depend on sharing.",
          evidence = "Predicted values through both names before and after mutation and the effect of separate copies.",
        },
      },
    },
    check-execution = {
      action = "Explain prediction differences using execution",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Run the supplied example and explain how the marked line accounts for the observed value.",
          evidence = "Predicted and actual values linked to a source expression.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed case, choose where to inspect execution and explain agreement or the first mismatch.",
          evidence = "A matched observation, prediction and source-based explanation.",
        },
        advanced = {
          tools = [],
          performance = "When the final result hides an earlier mismatch, compare intermediate steps and explain where the trace ceases to establish agreement.",
          evidence = "The earliest divergent step, its source operation and the limits of the final output.",
        },
      },
    },
  },
} | (import "../competency.ncl")
