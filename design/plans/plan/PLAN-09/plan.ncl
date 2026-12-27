{
  coverage = import "./coverage.ncl",
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").telemetry,
  quiz = "QUIZ-09",
  key = "telemetry",
  status = "draft",
  title = "Poll results time out on staging",
  swp = "Customer trial support",
  requires = ["staging", "handler", "quality"],
  level = "Evaluate",
  limit = "Use staff instrumentation and seeded activity. Defer alert configuration, tracing setup and load generation.",
  lecture = import "../../../../lectures/lecture-09/session.ncl",
  lab = import "../../../../labs/lab-09/lab/lab.ncl",
}
