{
  id = "CMP:determine_requirement",
  key = "determine_requirement",
  title = "Determine which requirement applies",
  status = "proposed",
  expected_performance = "Given versioned rules and a concrete case, the student can identify the applicable expectation or explain why the rules cannot yield a unique answer.",
  rationale = m%"
    A reviewer can run a precise test against an obsolete rule or approve a change by silently choosing between incompatible requirements.
    See the [quality example](../../plans/quality.md#instructor-example--a-requirement-changes).
  "%,
  observable_evidence = [
    "Match the release, actor and starting state to the scope of each rule.",
    "Derive the expected result under each applicable clause.",
    m%"
      Distinguish a superseded rule from a live conflict.
      Give a case that exposes the conflict and state what needs clarification.
    "%,
  ],
} | (import "../competency.ncl")
