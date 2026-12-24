{
  quiz = "QUIZ-09",
  key = "telemetry",
  status = "draft",
  title = "Poll results time out on staging",
  notes = "../plans/observability",
  swp = "Customer trial support",
  requires = ["staging", "handler", "quality"],
  level = "Evaluate",
  check = "Show matching events for a fresh request, explain the deduplicated failure count and justify the performance verdict using the tested workload, timing boundary and all attempts, including failures.",
  limit = "Use staff instrumentation and seeded activity. Defer alert configuration, tracing setup and load generation.",
  lecture = import "../../../../lectures/lecture-09/session.ncl",
  lab = import "../../../../labs/lab-09/lab/lab.ncl",
}
