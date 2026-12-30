{
  key = "evaluate-check",
  title = "Judge whether a check can detect a violation",
  status = "proposed",
  description = "Given a requirement and a passing check, the student can show which violations the check would catch and which could escape.",
  rationale = "A team relying on a passing suite needs to know which regressions could still reach users.",
  indicators-order = ["read-check", "find-escape", "strengthen-check"],
  indicators = {
    read-check = {
      action = "Identify what a check observes",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a marked assertion, explain which input it exercises and which values it compares.",
          evidence = "The input and both operands of the comparison.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed test, trace the input to the assertion and justify which output differences affect it.",
          evidence = "A mapping from exercised inputs to compared values and ignored fields.",
        },
        advanced = {
          tools = [],
          performance = "When a helper transforms the output, follow the transformation and explain which distinctions disappear.",
          evidence = "Raw outputs, transformed operands and a difference invisible to the check.",
        },
      },
    },
    find-escape = {
      action = "Show how a violation can pass",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a wrong distribution with the right total, explain why the supplied check passes.",
          evidence = "A violated clause and the equal totals compared by the assertion.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed rule, construct a violating result and justify the prediction that the check accepts it.",
          evidence = "A counterexample, the violated requirement and the passing comparison.",
        },
        advanced = {
          tools = [],
          performance = "When several assertions interact, adjust the counterexample to satisfy all of them and state the limits of the demonstration.",
          evidence = "A violating output traced through every assertion and the class of errors it exposes.",
        },
      },
    },
    strengthen-check = {
      action = "Revise and verify a check",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Using a supplied exact comparison, adapt the example and explain its results on correct and incorrect outputs.",
          evidence = "The edited assertion, a rejection, an acceptance and one untested case.",
        },
        intermediate = {
          tools = [],
          performance = "When [both repairs pass an example](../README.md#when-both-repairs-pass-the-example), choose a distinguishing input and expected values, revise the check, run it on both repairs and explain the results.",
          evidence = "A justified edit, predicted values, runs accepting the compliant result and rejecting the violation, and a remaining gap.",
        },
        advanced = {
          tools = [],
          performance = "When several outputs are valid, adapt the check to admit alternatives without losing sensitivity to the fault and explain its limits.",
          evidence = "The revised assertion, results for distinct permitted outputs and a rejected violation, plus an untested boundary.",
        },
      },
    },
  },
} | (import "../competency.ncl")
