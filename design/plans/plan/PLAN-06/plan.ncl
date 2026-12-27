{
  coverage = import "./coverage.ncl",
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
