let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.inspect-caller],
  },
  outcomes.expected = {
    tools = [r.tools.python-debugger],
    scope = m%"
      Pause a second request and explain the result from the caller and the value at the decision.
      Navigate supplied code and make a small change.
      Defer designing a new architecture and writing ADRs.
    "%,
  },
  quiz = "QUIZ-06",
  key = "handler",
  status = "draft",
  requires = ["access"],
  lecture = import "../../../../lectures/lecture-06/session.ncl",
  lab = import "../../../../labs/lab-06/lab/lab.ncl",
}
