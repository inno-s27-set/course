{
  key = "communicate-evidence",
  title = "Communicate evidence for a decision",
  status = "proposed",
  description = "The student can select and explain enough evidence for a teammate to repeat a check and judge the scope of the conclusion.",
  rationale = "A teammate deciding whether to release a change needs to distinguish what was measured from what was assumed.",
  indicators-order = ["specify-replay", "support-recommendation", "state-uncertainty"],
  indicators = {
    specify-replay = {
      action = "Specify how to repeat the check",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the report template to explain how to repeat a supplied run.",
          evidence = "Revision, fixture, input and ordered steps for that run.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed scenario, choose the setup details a teammate needs and explain why each matters.",
          evidence = "Replay instructions identifying the revision, reset, input and steps that affect the outcome.",
        },
        advanced = {
          tools = [],
          performance = "When two runs disagree, adapt the instructions to isolate an environment difference and flag any conditions a teammate cannot recreate.",
          evidence = "Two replay paths, their differing condition and a stated limit on repeatability.",
        },
      },
    },
    support-recommendation = {
      action = "Support a recommendation with observations",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a rule and prediction, explain how a marked result supports the suggested action.",
          evidence = "A sentence connecting the rule, prediction, observed value and action.",
        },
        intermediate = {
          tools = [],
          performance = "From several new runs, select the evidence relevant to a decision and justify a recommendation.",
          evidence = "A cited requirement, prediction, run reference, actual value and reason for acting.",
        },
        advanced = {
          tools = [],
          performance = "When runs conflict, qualify the recommendation and explain which evidence prevents a broader claim.",
          evidence = "The requirement and prediction, contrasting results linked to their conditions and a recommendation bounded by those results.",
        },
      },
    },
    state-uncertainty = {
      action = "Explain what evidence is still needed",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a missing observation, explain which question it would answer.",
          evidence = "An open question and the result that would resolve it.",
        },
        intermediate = {
          tools = [],
          performance = "For a new report, identify an unsupported inference and justify a follow-up observation.",
          evidence = "A gap in the conclusion and a proposed observation with an interpretation.",
        },
        advanced = {
          tools = [],
          performance = "When one follow-up could fit several explanations, refine it and explain what would remain open.",
          evidence = "Alternative outcomes, the questions each settles and residual uncertainty.",
        },
      },
    },
  },
} | (import "../competency.ncl")
