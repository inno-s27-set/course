let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.inspect-workflow, claims.distinguish-tallies],
  },
  outcomes.expected = {
    knowledge = [
      { item = r.concepts.test-oracle, actions = ["apply"] },
    ],
    scope = m%"
      Show which incorrect tally passes and bound the claim supported by the CI run.
      Run and critique supplied tests.
      Defer building a test suite and designing CI from scratch.
    "%,
  },
  quiz = "QUIZ-08",
  key = "quality",
  status = "draft",
  requires = ["revision", "count"],
  lecture = import "../../../../lectures/lecture-08/session.ncl",
  lab = import "../../../../labs/lab-08/lab/lab.ncl",
}
