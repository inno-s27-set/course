{
  quiz = "QUIZ-08",
  key = "quality",
  status = "draft",
  title = "CI passes while a changed vote counts for the wrong choice",
  notes = "../topics/testing",
  swp = "Release acceptance",
  requires = ["revision", "count"],
  level = "Evaluate",
  check = "For a passing CI run, select the strongest claim supported by the executed checks and name a concrete untested case.",
  limit = "Run and critique supplied tests. Defer building a test suite and designing CI from scratch.",
  lecture = {
    minutes = 90,
    focus = "A unit check gives quick feedback on the rule. A slower browser check also exercises integration and rendering. Compare which failures each could reveal.",
  },
} & (import "../../../../labs/lab-08/lab/plan.ncl")
