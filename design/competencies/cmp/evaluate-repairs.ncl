{
  key = "evaluate-repairs",
  title = "Evaluate competing repairs",
  status = "current",
  description = "The student can compare supplied changes against mandatory requirements and explain tradeoffs using the priorities staff provide.",
  rationale = "A reviewer must be able to spot a change that passes existing tests while violating a requirement on an uncovered case.",
  indicators-order = [
    "predict-patches",
    "compare-runs",
    "judge-criteria",
    "screen-candidates",
    "weigh-tradeoffs",
    "verify-selection",
  ],
  indicators = {
    predict-patches = {
      action = "Predict each patch’s behavior",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given highlighted edits, explain what each patch will return for the reported case.",
          evidence = "One predicted result per patch tied to the changed operation.",
        },
        intermediate = {
          tools = [],
          performance = "When patches fix the same example, choose a changed input and justify separate predictions.",
          evidence = "Input and predicted outputs traced to each patch’s logic.",
        },
        advanced = {
          tools = [],
          performance = "When two patches agree on ordinary cases, vary a boundary assumption and explain where predictions remain conditional.",
          evidence = "Boundary predictions for each patch and the assumptions behind them.",
        },
      },
    },
    compare-runs = {
      action = "Test competing patches under comparable conditions",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Reset before testing each patch on the supplied case and explain why each needs its own run.",
          evidence = "Separate results with the same recorded initial state and input.",
        },
        intermediate = {
          tools = [],
          performance = "Choose a case exposing a plausible mistake, test each candidate separately from the same state and justify the comparison.",
          evidence = "A distinguishing case, mistake it targets, reset evidence and per-patch observations.",
        },
        advanced = {
          tools = [],
          performance = "When earlier runs influence later ones, adapt the comparison to isolate shared state and explain any remaining bias.",
          evidence = "Baseline checks, repeated comparisons and a limit on attributing differences to patches.",
        },
      },
    },
    judge-criteria = {
      action = "Justify each patch’s result against mandatory criteria",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the supplied criteria table to judge each patch and explain which observations justify the verdicts even for an exact reversal.",
          evidence = "An observation and verdict for each required row, including the reversal.",
        },
        intermediate = {
          tools = [],
          performance = "For a [changed comparison](../README.md#when-both-repairs-pass-the-example), select evidence for each mandatory criterion and defend each verdict.",
          evidence = "Patch-by-criterion results tied to requirements, with unsupported cells marked unknown.",
        },
        advanced = {
          tools = [],
          performance = "When measurements straddle a threshold, apply the supplied decision rule and explain which verdicts remain uncertain.",
          evidence = "Measurements, applicable rule and justified verdicts or unresolved cells for each candidate.",
        },
      },
    },
    screen-candidates = {
      action = "Determine which patches qualify",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a failed mandatory check, explain why the affected patch cannot qualify.",
          evidence = "The excluded candidate and decisive failure.",
        },
        intermediate = {
          tools = [],
          performance = "For a new set of verdicts, justify exclusions, reject all if each fails and flag missing evidence that blocks selection.",
          evidence = "A decision for every patch and the failed or unanswered criterion behind each exclusion or deferral.",
        },
        advanced = {
          tools = [],
          performance = "When evidence is incomplete across several patches, distinguish decisive failures from open cases and explain what could change the shortlist.",
          evidence = "Definite exclusions, eligible patches and observations still needed for undecided candidates.",
        },
      },
    },
    weigh-tradeoffs = {
      action = "Weigh tradeoffs among qualifying patches",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given two eligible patches and a stated priority, explain the cost of the preferred option.",
          evidence = "The gain and sacrifice linked to the priority.",
        },
        intermediate = {
          tools = [],
          performance = "For changed measurements, choose among qualifying repairs and justify the choice using staff priorities.",
          evidence = "A comparison of benefits and costs with a reason for the preference.",
        },
        advanced = {
          tools = [],
          performance = "When the preferred repair depends on workload, compare regimes and explain where supplied priorities leave a tie.",
          evidence = "Conditional preferences, supporting measurements and a limit on ranking.",
        },
      },
    },
    verify-selection = {
      action = "Apply and verify the selected repair",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow the supplied application steps and explain both replay results.",
          evidence = "Applied patch identity and expected and actual results for the failure and working case.",
        },
        intermediate = {
          tools = [],
          performance = "Apply the selected patch, replay the failure and working case, and explain whether the results support keeping the patch.",
          evidence = "The resulting change and independent verdicts on the original failure and working comparison.",
        },
        advanced = {
          tools = [],
          performance = "When the working case changes after application, isolate setup effects and explain whether the selection still holds.",
          evidence = "Clean replays of both cases, any regression and the remaining uncertainty about the selected patch.",
        },
      },
    },
  },
} | (import "../competency.ncl")
