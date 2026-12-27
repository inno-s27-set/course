{
  coverage = import "./coverage.ncl",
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
