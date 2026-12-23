{
  quiz = "QUIZ-09",
  key = "telemetry",
  status = "draft",
  title = "Poll results time out on staging",
  notes = "../topics/observability",
  swp = "Customer trial support",
  requires = ["staging", "handler", "quality"],
  level = "Evaluate",
  check = "Show matching events for a fresh request, explain the deduplicated failure count and justify the performance verdict using the tested workload, timing boundary and all attempts, including failures.",
  limit = "Use staff instrumentation and seeded activity. Defer alert configuration, tracing setup and load generation.",
  lecture = {
    minutes = 90,
    focus = "A dashboard summarizes frequency but can obscure repeated events for one request. Compare the underlying logs and a trace of one attempt.",
  },
} & (import "../../../../labs/lab-09/lab/plan.ncl")
