{
  key = "reproduce-discrepancy",
  title = "Reproduce a discrepancy",
  status = "current",
  description = "Given a report of unexpected behavior, the student can show when the system departs from a requirement.",
  rationale = "During a customer trial, a teammate needs a repeatable example to investigate a report and a working case to check for regressions.",
  indicators-order = ["predict-result", "replay-symptom", "find-control"],
  indicators = {
    predict-result = {
      action = "Justify the expected result",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the supplied clause to explain the expected counts after a vote changes.",
          evidence = "A cited rule and the expected counts derived from it.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed report, select the governing requirement and justify the result before replay.",
          evidence = "The relevant clause, case details and a predicted result.",
        },
        advanced = {
          tools = [],
          performance = "When the report omits prior state, derive expectations for plausible histories and explain what must be known to claim failure.",
          evidence = "Conditional predictions linked to the requirement and the missing starting fact.",
        },
      },
    },
    replay-symptom = {
      action = "Reproduce and record the symptom",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow the reset and input sequence and explain where the observed result differs.",
          evidence = "Starting fixture, ordered inputs, expected and actual results.",
        },
        intermediate = {
          tools = [],
          performance = "For another report, select the state and inputs needed to repeat the discrepancy and justify their relevance.",
          evidence = "A repeatable sequence with the initial state and observed mismatch on replay.",
        },
        advanced = {
          tools = [],
          performance = "When the symptom is intermittent, vary one suspected condition across resets and explain the limits of repeatability.",
          evidence = "Trial records with starting states, inputs, outcomes and conditions under which reproduction remains unreliable.",
        },
      },
    },
    find-control = {
      action = "Find a nearby working case",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Run a supplied comparison and explain what changed from the failing case.",
          evidence = "Paired outcomes and the changed input or starting condition.",
        },
        intermediate = {
          tools = [],
          performance = "For a new failure, construct a nearby passing case and justify what the contrast isolates.",
          evidence = "Two reproducible cases, their expected and observed results and the controlled difference.",
        },
        advanced = {
          tools = [],
          performance = "When changing one input also changes state, refine the comparison and explain any remaining confounder.",
          evidence = "Matched replays, the isolated difference and any factor still varying.",
        },
      },
    },
  },
} | (import "../competency.ncl")
