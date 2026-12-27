let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.trace-handler, claims.compare-repairs],
  },
  outcomes.expected = {
    competencies = [r.competencies.evaluate-repairs.indicators.verify-selection.levels.intermediate],
    scope = "Justify the repair choice and verify the original failure and the working comparison independently.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").workshop,
  quiz = "QUIZ-10",
  key = "workshop",
  status = "draft",
  title = "Investigate a fault and justify a repair",
  notes = "../assessment/exam",
  swp = "Reproducible bug reports",
  requires = ["handler", "count", "quality"],
  level = "Evaluate",
  limit = "Work individually under supervision with working source, fault changes, both repairs, supplied references and conventional tools. No AI assistance, peer help or sharing exam work.",
  lecture = import "../../../../lectures/lecture-10/session.ncl",
  lab = import "../../../../labs/lab-10/lab/lab.ncl",
}
