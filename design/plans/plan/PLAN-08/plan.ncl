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
    scope = "Show which incorrect tally passes and bound the claim supported by the CI run.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").quality,
  quiz = "QUIZ-08",
  key = "quality",
  status = "draft",
  title = "CI passes while a changed vote counts for the wrong choice",
  swp = "Release acceptance",
  requires = ["revision", "count"],
  level = "Evaluate",
  limit = "Run and critique supplied tests. Defer building a test suite and designing CI from scratch.",
  lecture = import "../../../../lectures/lecture-08/session.ncl",
  lab = import "../../../../labs/lab-08/lab/lab.ncl",
}
