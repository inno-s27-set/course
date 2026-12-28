{
  key = "trace-behavior",
  title = "Trace system behavior",
  status = "current",
  description = "Given an input, the student can follow its effects across a relevant boundary in the system.",
  rationale = "A teammate using an architecture diagram needs to connect the responsibilities shown there to what the running system actually does.",
  indicators-order = ["predict-boundary", "match-events", "compare-trace"],
  indicators = {
    predict-boundary = {
      action = "Predict a visible state change",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Use a marked request path to explain which state should change and where to observe it.",
          evidence = "A predicted value and its observation point.",
        },
        intermediate = {
          performance = "For a changed input, choose a boundary and justify the expected state on the receiving side.",
          evidence = "An input, selected boundary and predicted downstream change tied to the operation.",
        },
        advanced = {
          performance = "When updates are asynchronous, adapt the prediction to distinguish immediate and eventual state and explain timing limits.",
          evidence = "Predictions at two observation times and any uncertain delivery bound.",
        },
      },
    },
    match-events = {
      action = "Match observations across a boundary",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Use highlighted identifiers to explain which request and write belong together.",
          evidence = "Paired observations and the shared identifier.",
        },
        intermediate = {
          performance = "For a new input, choose observations on each side and justify the match.",
          evidence = "Two records linked by input identity and relevant values.",
        },
        advanced = {
          performance = "When retries share an identifier, refine the match and explain which attempts remain ambiguous.",
          evidence = "Attempt-level observations, additional matching fields and unresolved pairings.",
        },
      },
    },
    compare-trace = {
      action = "Identify agreement or divergence in a trace",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Compare a supplied prediction with a marked observation and explain the difference.",
          evidence = "Expected and actual values at the marked boundary.",
        },
        intermediate = {
          performance = "For another execution, select comparable points and justify where behavior first departs from the prediction or continues to agree.",
          evidence = "An ordered comparison with the last agreement and any first mismatch.",
        },
        advanced = {
          performance = "When intermediate events are missing, bound the divergence and explain what the trace cannot locate.",
          evidence = "Confirmed agreements, observed mismatch and the unobserved interval.",
        },
      },
    },
  },
} | (import "../competency.ncl")
