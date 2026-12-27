let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.inspect-caller],
  },
  outcomes.expected = {
    tools = [r.tools.python-debugger],
    scope = "Pause a second request and explain the result from the caller and the value at the decision.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").handler,
  quiz = "QUIZ-06",
  key = "handler",
  status = "draft",
  title = "A valid vote change gets the wrong status",
  swp = "Maintenance and architecture",
  requires = ["access"],
  level = "Apply",
  limit = "Navigate supplied code and make a small change. Defer designing a new architecture and writing ADRs.",
  lecture = import "../../../../lectures/lecture-06/session.ncl",
  lab = import "../../../../labs/lab-06/lab/lab.ncl",
}
