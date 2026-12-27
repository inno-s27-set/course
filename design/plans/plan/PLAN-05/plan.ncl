let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.trace-access],
  },
  outcomes.expected = {
    knowledge = [
      { item = r.concepts.authorization, actions = ["apply"] },
    ],
    tools = [r.tools.browser-devtools],
    scope = "Distinguish missing authentication from denied access on a changed request.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").access,
  practice-evidence = [
    {
      item = { unresolved = "Match response ID to application event" },
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "guided",
      anchor = "Week 5 boundary",
      timing = "week-end",
      source = "design/curriculum/weeks.md#L78",
      scope = "Match the response to its event",
      support = "Planned browser and documented API comparison with the same identity.",
    },
  ],
  quiz = "QUIZ-05",
  key = "access",
  status = "draft",
  title = "A teacher cannot close their own poll",
  swp = "Customer access",
  requires = ["staging"],
  level = "Analyze",
  limit = "Inspect the browser and API with disposable accounts. Defer frontend development and implementing authentication.",
  lecture = import "../../../../lectures/lecture-05/session.ncl",
  lab = import "../../../../labs/lab-05/lab/lab.ncl",
}
